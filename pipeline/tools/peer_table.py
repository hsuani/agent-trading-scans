#!/usr/bin/env python3
"""Same-unit comparison table for one peer group, straight from the repo cache (zero LLM).
Ratios and percentages only, so no currency / 億-vs-B slip can enter a peer comparison.

    peer_table.py SECTOR [DATE]    writes daily/DATE/SECTOR/peer_table.md and prints it
"""
import csv
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import universe as u  # noqa: E402


def num(v):
    return v if isinstance(v, (int, float)) and v == v else None


def row(t, day):
    f, c = u.ROOT / "prices" / "yf" / f"{t}.json", u.ROOT / "prices" / f"{t}.csv"
    y = json.loads(f.read_text(encoding="utf-8")) if f.is_file() else {}
    i = y.get("info") or {}
    px = []
    if c.is_file():
        px = [float(r["close"]) for r in csv.DictReader(c.open(encoding="utf-8")) if r["date"][:10] <= day and r["close"] not in ("", "nan")]
    ret = lambda n: 100 * (px[-1] / px[-1 - n] - 1) if len(px) > n else None  # noqa: E731
    pc = lambda k: None if num(i.get(k)) is None else 100 * i[k]  # noqa: E731
    pt, cur = num(i.get("targetMeanPrice")), px[-1] if px else None
    fcf, rev = num(i.get("freeCashflow")), num(i.get("totalRevenue"))
    eds = y.get("earnings_dates") or []
    eds = eds if isinstance(eds, list) else []
    past = [e for e in eds if num(e.get("Surprise(%)")) is not None and str(e.get("Earnings Date"))[:10] <= day]
    nxt = sorted(str(e.get("Earnings Date"))[:10] for e in eds if str(e.get("Earnings Date"))[:10] > day)
    fmt = lambda v, s="{:+.0f}%": "n/a" if v is None else s.format(v)  # noqa: E731
    return [t, fmt(pc("revenueGrowth")), fmt(pc("grossMargins"), "{:.0f}%"), fmt(pc("operatingMargins"), "{:.0f}%"),
            fmt(100 * fcf / rev if fcf is not None and rev else None), fmt(num(i.get("forwardPE")), "{:.1f}"),
            fmt(100 * (pt / cur - 1) if pt and cur else None), fmt(ret(21)), fmt(ret(63)),
            fmt(past[0]["Surprise(%)"] if past else None), nxt[0] if nxt else "n/a"]


def table(sector, day):
    head = ["Ticker", "營收 YoY(最近季)", "毛利率", "營益率", "FCF/營收", "Forward P/E", "分析師目標價空間", "1 月報酬", "3 月報酬", "上季 EPS surprise", "下次財報"]
    rows = [row(t, day) for t in u.resolve(sector)]
    return (f"# 同業比較表 — {sector} as of {day}\n\n程式直接從快取產生;n/a = 來源沒有,不要自行補值。"
            "歷史回測中這些欄位單獨都不能預測同業超額報酬,只作為論證的共同事實。\n\n"
            + "\n".join("| " + " | ".join(r) + " |" for r in [head, ["---"] * len(head)] + rows) + "\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    day = sys.argv[2] if len(sys.argv) > 2 else (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=8)).date().isoformat()
    out = table(sys.argv[1], day)
    d = u.ROOT / "daily" / day / sys.argv[1]
    d.mkdir(parents=True, exist_ok=True)
    (d / "peer_table.md").write_text(out, encoding="utf-8")
    print(out)
