#!/usr/bin/env python3
"""Scan tiers: who is scanned, how deep, and WHY that changed. Zero LLM.

  held     pipeline/tools/held_tickers.txt      every week, always full Phase 2-4
  core     default                              every week, full if peer-screen eligible + budget
  watch    demoted                              every 2 weeks, same screen
  tool     hedge ETFs                           every week, Phase 1 only (instruments, no debate)
  removed  not scanned; still a price comparable for its peers

Automatic rules (28-day cooldown per ticker, held/tool never touched):
  D1 core->watch     last 8 scans never passed the screen
  D2 core->watch     last 2 full runs both SHORT_OR_AVOID
  U1 watch->core     last 2 scans since the demotion both passed the screen
  R1 watch->removed  26 weeks in watch without a single pass
  R2 any->removed    no price bar for 15+ days while its market traded; restored when bars return
Every change (auto, manual, or a ticker added to / dropped from universe.py) appends one
line to pipeline/tier_log.jsonl. GitHub Actions is the only automatic writer.

    tiers.py plan SECTOR [DATE]      what to run now (JSON; the skill's Phase 0)
    tiers.py picks SECTOR [DATE]     after the peer screen: who gets Phase 2-4
    tiers.py update [DATE] [--dry]   apply the rules
    tiers.py set TICKER TIER REASON  manual override (reason mandatory)
    tiers.py list | log [N]
"""
import datetime as dt
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import universe as u  # noqa: E402

ROOT = u.ROOT
STATE, LOG = ROOT / "pipeline" / "tiers.json", ROOT / "pipeline" / "tier_log.jsonl"
TIERS = ("core", "watch", "removed")          # held / tool are derived, never stored
DAILY_FULL_CAP = 18                           # non-held full runs per Taipei day, nightly + backfill together
D1_SCANS, D2_FULLS, U1_SCANS = 8, 2, 2
COOLDOWN, R1_DAYS, R2_DAYS, WATCH_GAP = 28, 182, 15, 11   # 11: a mid-week backfill must not cost a cycle
_STANCE = re.compile(r"\b(LONG|NEUTRAL|SHORT_OR_AVOID)\b")


def _days(a, b):
    return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days


def names(path):
    if not path.is_file():
        return set()
    return {s for s in (l.split("#", 1)[0].strip() for l in path.read_text(encoding="utf-8").splitlines()) if s}


def held():
    return names(ROOT / "pipeline" / "tools" / "held_tickers.txt")


def load():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.is_file() else {"tickers": {}, "universe": []}


def tier_of(t, state, held_=None):
    if t in (held() if held_ is None else held_):
        return "held"
    if t in u.PEER_GROUPS["hedge"]:
        return "tool"
    return state["tickers"].get(t, {}).get("tier", "core")


def stance_of(tdir):
    """research-manager stance: the first enum word after the 'Directional stance' heading."""
    f = tdir / "investment_plan.md"
    if not f.is_file():
        return None
    body = f.read_text(encoding="utf-8", errors="ignore")
    i = body.lower().find("directional stance")
    m = _STANCE.search(body, i if i >= 0 else 0)
    return m.group(1) if m else None


def history():
    """ticker -> [{date, full, passed, stance}] oldest first. `passed` = the peer screen's
    `eligible` when there is one (v3), else 'got a full run' (pre-v3 had no other record)."""
    screens = {}
    for f in (ROOT / "daily").glob("*/*/peer_screen.json"):
        try:
            rows = json.loads(f.read_text(encoding="utf-8"))["rows"]
            for t, r in rows.items():
                screens[f.parts[-3], t] = bool(r.get("eligible"))
        except (ValueError, KeyError, AttributeError):
            continue                          # malformed screen = no evidence either way
    out = {}
    for f in sorted((ROOT / "daily").glob("*/*/final_decision.md")):
        d, t = f.parts[-3], f.parent.name
        full = (f.parent / "trade_proposal.md").is_file()
        out.setdefault(t, []).append({"date": d, "full": full, "passed": screens.get((d, t), full),
                                      "stance": stance_of(f.parent) if full else None})
    return out


def last_bars():
    out = {}
    for f in (ROOT / "prices").glob("*.csv"):
        lines = f.read_text(encoding="utf-8").strip().splitlines()
        if len(lines) > 1:
            out[f.stem] = lines[-1].split(",", 1)[0][:10]
    return out


def decide(tier, since, scans, today, bar_gap=0, rule=None):
    """Pure rule table -> (new_tier, rule, reason) or None. `since` = date of the last change."""
    if bar_gap >= R2_DAYS:
        return ("removed", "R2", f"已 {bar_gap} 天沒有新日線,同市場仍有交易(停牌/下市/改代號)") if tier != "removed" else None
    if tier == "removed":
        return ("core", "R2-restore", "日線恢復") if rule == "R2" else None
    if since and _days(since, today) < COOLDOWN:
        return None
    seen = [s for s in scans if not since or s["date"] > since]
    if tier == "core":
        last = seen[-D1_SCANS:]
        if len(last) == D1_SCANS and not any(s["passed"] for s in last):
            return "watch", "D1", f"最近 {D1_SCANS} 次掃描({last[0]['date']}~{last[-1]['date']})都沒通過篩選"
        fulls = [s for s in seen if s["stance"]][-D2_FULLS:]
        if len(fulls) == D2_FULLS and all(s["stance"] == "SHORT_OR_AVOID" for s in fulls):
            return "watch", "D2", "最近兩次完整分析都是 SHORT_OR_AVOID(" + "、".join(s["date"] for s in fulls) + ")"
    if tier == "watch":
        last = seen[-U1_SCANS:]
        if len(last) == U1_SCANS and all(s["passed"] for s in last):
            return "core", "U1", "連續兩次通過篩選(" + "、".join(s["date"] for s in last) + ")"
        if since and seen and _days(since, today) >= R1_DAYS and not any(s["passed"] for s in seen):
            return "removed", "R1", f"觀察 {_days(since, today)} 天、{len(seen)} 次掃描都沒通過"
    return None


def record(state, today, t, old, new, rule, reason, by):
    if new in TIERS:
        state["tickers"][t] = {"tier": new, "since": today, "rule": rule, "reason": reason}
    return {"date": today, "ticker": t, "from": old, "to": new, "rule": rule, "reason": reason, "by": by}


def save(state, entries):
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    with LOG.open("a", encoding="utf-8") as fh:
        for e in entries:
            fh.write(json.dumps(e, ensure_ascii=False) + "\n")


def update(today, dry=False):
    state, held_, hist, bars = load(), held(), history(), last_bars()
    newest = {}                               # per market, so a TW holiday is not a delisting
    for t, d in bars.items():
        k = t.rsplit(".", 1)[-1] if "." in t else "US"
        k = "TW" if k == "TWO" else k
        newest[k] = max(newest.get(k, ""), d)
    entries = []
    now, before = sorted(u.static_universe()), state.get("universe") or []
    if before:
        entries += [record(state, today, t, None, "core", "ADD", "新增到 universe.py(原因見該次 commit)", "universe.py")
                    for t in now if t not in before]
        for t in set(before) - set(now):
            old = state["tickers"].pop(t, {}).get("tier", "core")
            entries.append(record(state, today, t, old, None, "DROP", "從 universe.py 刪除(原因見該次 commit)", "universe.py"))
    state["universe"] = now
    for t in now:
        tier = tier_of(t, state, held_)
        if tier in ("held", "tool"):
            continue
        cur = state["tickers"].get(t, {})
        mk = t.rsplit(".", 1)[-1] if "." in t else "US"
        gap = _days(bars[t], newest["TW" if mk == "TWO" else mk]) if t in bars else 0
        hit = decide(tier, cur.get("since"), hist.get(t, []), today, gap, cur.get("rule"))
        if hit:
            entries.append(record(state, today, t, tier, *hit, "auto"))
    if not dry:
        save(state, entries)
    return entries


def full_runs(today, held_):
    return sum(1 for f in (ROOT / "daily" / today).glob("*/trade_proposal.md") if f.parent.name not in held_)


def due(t, tier, scans, today):
    """Watch tier is scanned every other week; a ticker already done today is never repeated."""
    prev = [s["date"] for s in scans if s["date"] < today]
    return tier != "watch" or not prev or _days(prev[-1], today) >= WATCH_GAP


def plan(sector, today):
    state, held_, hist = load(), held(), history()
    force = names(ROOT / "serenity" / "force_full.txt") if sector == "serenity" else set()

    def split(key):
        out = {"must_full": [], "screen": [], "phase1_only": [], "skip": {}}
        for t in u.resolve(key):
            tier = tier_of(t, state, held_)
            if tier == "removed":
                out["skip"][t] = f"已剔除:{state['tickers'][t]['reason']}"
            elif not due(t, tier, hist.get(t, []), today):
                out["skip"][t] = "觀察名單,隔週才掃"
            else:
                out["must_full" if tier == "held" or t in force else "phase1_only" if tier == "tool" else "screen"].append(t)
        if not (out["must_full"] or out["screen"] or out["phase1_only"]):
            # a group of only off-week watch names would never write a sector_report and look stale
            out["screen"] = [t for t in out["skip"] if tier_of(t, state, held_) == "watch"]
            out["skip"] = {t: r for t, r in out["skip"].items() if t not in out["screen"]}
        return out

    me = split(sector)
    left = max(0, DAILY_FULL_CAP - full_runs(today, held_))
    # share what is left with today's other unfinished sectors, so the first one cannot take it all
    others = [k for k in u.SCHEDULE[dt.date.fromisoformat(today).isoweekday()]
              if k != sector and not (ROOT / "daily" / today / k / "sector_report.md").is_file()]
    waiting = sum(len(split(k)["screen"]) for k in others)
    n = len(me["screen"])
    cap = min(n, math.ceil(left * n / (n + waiting))) if n else 0
    return {"sector": sector, "date": today, "phase1": me["must_full"] + me["screen"] + me["phase1_only"],
            **me, "max_full_from_screen": cap, "day_full_left": left,
            "peers": [t for t in u.resolve(sector)] if sector in u.PEER_GROUPS else []}


def picks(sector, today):
    """must_full + the best-ranked eligible names up to the cap. Unreadable screen -> must_full only."""
    p = plan(sector, today)
    try:
        rows = json.loads((ROOT / "daily" / today / sector / "peer_screen.json").read_text(encoding="utf-8"))["rows"]
        ok = [t for t in p["screen"] if (rows.get(t) or {}).get("eligible") is True]
        ok.sort(key=lambda t: rows[t].get("rank") or 999)
    except (OSError, ValueError, KeyError, AttributeError, TypeError) as e:
        print(f"peer_screen.json 無法讀取({e!r}),只跑持倉", file=sys.stderr)
        ok = []
    chosen = p["must_full"] + ok[:p["max_full_from_screen"]]
    return {"full": chosen, "stub": [t for t in p["phase1"] if t not in chosen],
            "eligible_over_cap": ok[p["max_full_from_screen"]:]}


def main(a):
    today = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=8)).date().isoformat()
    cmd = a[0] if a else "list"
    dates = [x for x in a[1:] if re.fullmatch(r"\d{4}-\d\d-\d\d", x)]
    today = dates[0] if dates else today
    if cmd == "plan":
        print(json.dumps(plan(a[1], today), ensure_ascii=False, indent=1))
    elif cmd == "picks":
        print(json.dumps(picks(a[1], today), ensure_ascii=False, indent=1))
    elif cmd == "update":
        es = update(today, "--dry" in a)
        for e in es:
            print(f"{e['ticker']:10s} {e['from']} -> {e['to']} [{e['rule']}] {e['reason']}")
        print(f"{len(es)} change(s)" + (" (dry run)" if "--dry" in a else ""))
    elif cmd == "set":
        t, new, reason = a[1].upper(), a[2], " ".join(a[3:]).strip()
        state = load()
        if new not in TIERS or not reason or t not in u.static_universe():
            sys.exit(f"usage: tiers.py set TICKER {'|'.join(TIERS)} REASON  (ticker must be in universe.py)")
        save(state, [record(state, today, t, tier_of(t, state), new, "MANUAL", reason, "manual")])
    elif cmd == "log":
        rows = LOG.read_text(encoding="utf-8").splitlines() if LOG.is_file() else []
        for e in map(json.loads, rows[-int(a[1] if len(a) > 1 else 50):]):
            print(f"{e['date']} {e['ticker']:10s} {e['from']} -> {e['to']} [{e['rule']}/{e['by']}] {e['reason']}")
    elif cmd == "list":
        state, held_ = load(), held()
        by = {}
        for t in sorted(u.static_universe() | held_):
            by.setdefault(tier_of(t, state, held_), []).append(t)
        for k in ("held", "core", "watch", "tool", "removed"):
            print(f"{k} ({len(by.get(k, []))}): {' '.join(by.get(k, []))}")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
