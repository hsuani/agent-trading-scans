#!/usr/bin/env python3
"""Primary KPI: did a verdict beat the stock's OWN peers over the next 20 trading days?

excess = ticker return - equal-weight mean return of its peer group (>= 2 peers), from the
first close AFTER the scan date. Overlapping windows are thinned to one card per ticker per
28 days in each row; CI95 bootstraps whole tickers. Zero LLM, reads only prices/ in the repo.

    peer_excess.py            write PEER_REPORT.md
    peer_excess.py --test     self-check
"""
import bisect
import csv
import json
import random
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline" / "tools"))
import build_dashboard as bd  # noqa: E402
import tiers  # noqa: E402
import universe as u  # noqa: E402

H = 20
MIN_N, MIN_WEEKS = 60, 8      # pre-registered: no v3 verdict before this much matured evidence


def closes(t):
    f = ROOT / "prices" / f"{t}.csv"
    if not f.is_file():
        return [], []
    rows = [(r["date"][:10], float(r["close"])) for r in csv.DictReader(f.open(encoding="utf-8"))
            if r["close"] not in ("", "nan", "NaN")]
    return [r[0] for r in rows], [r[1] for r in rows]


def excess(t, scan, group, px):
    d, c = px(t)
    i = bisect.bisect_right(d, scan)
    if not d or i + H >= len(d) or d[0] > scan:
        return None
    a, b = d[i], d[i + H]
    peers = []
    for p in group:
        pd_, pc = px(p)
        j, k = bisect.bisect_right(pd_, a) - 1, bisect.bisect_right(pd_, b) - 1
        if p != t and 0 <= j < k:
            peers.append(pc[k] / pc[j] - 1)
    return 100 * (c[i + H] / c[i] - 1 - sum(peers) / len(peers)) if len(peers) >= 2 else None


def thin(cards):
    last, out = {}, []
    for c in sorted(cards, key=lambda c: c["date"]):
        if c["t"] not in last or (date.fromisoformat(c["date"]) - date.fromisoformat(last[c["t"]])).days >= 28:
            last[c["t"]] = c["date"]
            out.append(c)
    return out


def stats(cards):
    cs = thin(cards)
    by = {}
    for c in cs:
        by.setdefault(c["t"], []).append(c["x"])
    n = len(cs)
    if not n:
        return None
    x, r, ks, boot = sorted(c["x"] for c in cs), random.Random(0), list(by), []
    for _ in range(1000):
        s = [v for k in r.choices(ks, k=len(ks)) for v in by[k]]
        boot.append(sum(s) / len(s))
    boot.sort()
    return {"n": n, "tickers": len(ks), "mean": sum(x) / n, "median": x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2,
            "lo": boot[25], "hi": boot[974], "beat": 100 * sum(v > 0 for v in x) / n}


def collect(px):
    for f in sorted((ROOT / "daily").glob("*/*/final_decision.md")):
        t, d = f.parent.name, f.parts[-3]
        g = u.primary_group(t)
        if not g or g == "hedge":
            continue
        x = excess(t, d, u.PEER_GROUPS[g], px)
        if x is None:
            continue
        gj = f.parent / "gate.json"
        gate = json.loads(gj.read_text(encoding="utf-8")) if gj.is_file() else {}
        v = (bd.parse_final_decision(f.read_text(encoding="utf-8", errors="ignore"))["verdict"] or "?").upper()
        full = (f.parent / "trade_proposal.md").is_file()
        yield {"t": t, "date": d, "x": x, "full": full, "ver": gate.get("pipeline", "v2"),
               "final": gate.get("final_verdict", v), "raw": gate.get("raw_verdict", v),
               "stance": tiers.stance_of(f.parent) if full else None}


def decision(v3):
    s = stats(v3)
    weeks = len({date.fromisoformat(c["date"]).isocalendar()[:2] for c in v3})
    if not s or s["n"] < MIN_N or weeks < MIN_WEEKS:
        return f"樣本不足,不下結論({s['n'] if s else 0}/{MIN_N} 張獨立 BUY、{weeks}/{MIN_WEEKS} 週)"
    if s["lo"] > 0:
        return "通過:v3 BUY 的 CI95 下限 > 0,贏過同業"
    if s["mean"] <= 0:
        return "失敗:v3 BUY 平均沒有贏過同業 → BUY 視為無選股能力,停用 BUY 排名並檢討流程"
    return "未定:平均為正但 CI95 含 0,繼續累積"


def report(cards):
    L = ["# 同業超額報酬(主要 KPI)", "",
         f"掃描後第一個收盤起 {H} 個交易日,個股報酬減同業等權平均(%)。每檔每 28 天最多取一張,CI95 以個股為單位重抽。",
         "贏同業約 50% = 沒有選股能力。同業清單用現在的 universe,有存活偏差。", "",
         "**v3 判定:** " + decision([c for c in cards if c["ver"] != "v2" and c["full"] and c["final"] == "BUY"]), "",
         "| 版本 | 分組 | 張數 | 檔數 | 平均 | 中位數 | CI95 | 贏同業 |", "|---|---|---|---|---|---|---|---|"]
    for ver in sorted({c["ver"] for c in cards}):
        cs = [c for c in cards if c["ver"] == ver]
        rows = [(f"最終 {v}", [c for c in cs if c["full"] and c["final"] == v]) for v in ("BUY", "HOLD", "SELL")]
        rows += [(f"立場 {s}", [c for c in cs if c["stance"] == s]) for s in ("LONG", "NEUTRAL", "SHORT_OR_AVOID")]
        rows += [("只跑 Phase 1", [c for c in cs if not c["full"]])]
        if ver != "v2":
            rows += [("被 gate 擋下的 BUY", [c for c in cs if c["full"] and c["raw"] == "BUY" != c["final"]])]
        for name, sub in rows:
            s = stats(sub)
            if s:
                L.append(f"| {ver} | {name} | {s['n']} | {s['tickers']} | {s['mean']:+.2f} | {s['median']:+.2f} "
                         f"| {s['lo']:+.1f} ~ {s['hi']:+.1f} | {s['beat']:.0f}% |")
    return "\n".join(L) + "\n"


def test():
    days = [f"2026-{m:02d}-{d:02d}" for m in (1, 2) for d in range(1, 29)]
    book = {"A": (days, [100 + i for i in range(56)]), "B": (days, [100.0] * 56), "C": (days, [50.0] * 56), "D": ([], [])}
    px = lambda t: book[t]  # noqa: E731
    # entry = first close after the scan (index 5 -> 105), exit 20 bars later (125); flat peers
    assert abs(excess("A", "2026-01-05", ["A", "B", "C", "D"], px) - 100 * (125 / 105 - 1)) < 1e-9
    assert excess("A", "2026-01-05", ["A", "B"], px) is None, "one peer is not a peer group"
    assert excess("A", "2026-02-20", ["A", "B", "C"], px) is None, "window not matured"
    same = [{"t": "A", "date": d, "x": 1.0} for d in ("2026-01-01", "2026-01-08", "2026-01-29")]
    assert [c["date"] for c in thin(same)] == ["2026-01-01", "2026-01-29"]
    assert "樣本不足" in decision([])
    mk = lambda x: [{"t": f"T{i}", "date": f"2026-{1 + i % 9:02d}-05", "x": x + (i % 2)} for i in range(70)]  # noqa: E731
    assert decision(mk(1)).startswith("通過") and decision(mk(-5)).startswith("失敗")
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        test()
    else:
        cache = {}
        out = report(list(collect(lambda t: cache.setdefault(t, closes(t)) if t not in cache else cache[t])))
        (ROOT / "pipeline" / "outcomes" / "PEER_REPORT.md").write_text(out, encoding="utf-8")
        print(out)
