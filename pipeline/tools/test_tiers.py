#!/usr/bin/env python3
"""Tier rules + BUY gate. Run: python3 pipeline/tools/test_tiers.py"""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate as g  # noqa: E402
import tiers as t  # noqa: E402

TODAY = "2026-12-25"
scan = lambda d, p=False, s=None: {"date": d, "full": s is not None, "passed": p, "stance": s}  # noqa: E731
miss = [scan(f"2026-12-{i:02d}") for i in range(1, 9)]

assert t.decide("core", None, miss, TODAY)[:2] == ("watch", "D1")
assert t.decide("core", None, miss[1:], TODAY) is None, "7 scans are not enough"
assert t.decide("core", None, miss[:-1] + [scan("2026-12-20", True)], TODAY) is None
assert t.decide("core", "2026-12-10", miss, TODAY) is None, "cooldown"
bad = [scan("2026-11-01", True, "SHORT_OR_AVOID"), scan("2026-11-20"), scan("2026-12-20", True, "SHORT_OR_AVOID")]
assert t.decide("core", None, bad, TODAY)[:2] == ("watch", "D2")
assert t.decide("core", None, bad + [scan("2026-12-21", True, "NEUTRAL")], TODAY) is None
assert t.decide("watch", "2026-11-01", [scan("2026-10-01", True), scan("2026-12-20", True)], TODAY) is None, "pre-demotion pass counts for nothing"
assert t.decide("watch", "2026-11-01", [scan("2026-12-01", True), scan("2026-12-20", True)], TODAY)[:2] == ("core", "U1")
assert t.decide("watch", "2026-06-01", miss, TODAY)[:2] == ("removed", "R1")
assert t.decide("watch", "2026-06-01", [], TODAY) is None, "never scanned is not a failure"
assert t.decide("core", "2026-12-24", [], TODAY, bar_gap=20)[:2] == ("removed", "R2"), "dead feed beats cooldown"
assert t.decide("removed", "2026-12-24", [], TODAY, rule="R2")[0] == "core"
assert t.decide("removed", "2026-01-01", [], TODAY, rule="MANUAL") is None
assert not t.due("X", "watch", [scan("2026-12-18")], TODAY) and t.due("X", "watch", [scan("2026-12-11")], TODAY)

CARD = """FINAL TRANSACTION PROPOSAL: **BUY**

## FINAL TRANSACTION PROPOSAL: **BUY**

## Verdict
APPROVE

| Field | Value |
|---|---|
| Entry zone | $100 – $102 |
| Stop | $95 |
| Target 1 | $115 |

## 相對同業
- 勝過 AMD:資料中心營收 YoY 較高

FINAL DECISION COMPLETE
"""
assert g.check(CARD, "NVDA", "LONG") == ("BUY", 2.33, ["AMD"], [])
assert g.check(CARD, "NVDA", "NEUTRAL")[3] and g.check(CARD, "NVDA", None)[3]
assert g.check(CARD.replace("$115", "$108"), "NVDA", "LONG")[3]
assert g.check(CARD.replace("$115", "$125"), "NVDA", "LONG")[3], "R:R above 3 = stretched target"
assert g.check(CARD.replace("AMD", "大盤"), "NVDA", "LONG")[3], "no named peer"
assert not g.check(CARD.replace("AMD", "大盤"), "8021.TW", "LONG")[3], "no peer group, no peer condition"
assert g.check(CARD.replace("BUY", "HOLD"), "NVDA", None)[3] == [], "gate only touches BUY"
assert g.edge_peers("## 相對同業\n勝過 4958", "2368.TW") == ["4958.TW"]
out = g.downgrade(CARD, ["x"])
assert "**BUY**" not in out and "REJECT" in out and out.rstrip().endswith("FINAL DECISION COMPLETE")
assert "續抱" in g.downgrade(CARD.replace("APPROVE", "加碼"), ["x"])

with tempfile.TemporaryDirectory() as tmp:           # end to end on a scratch root
    root = Path(tmp)
    d = root / "daily" / TODAY / "NVDA"
    d.mkdir(parents=True)
    (root / "pipeline" / "tools").mkdir(parents=True)
    (root / "pipeline" / "tools" / "held_tickers.txt").write_text("MRVL # x\n")
    (d / "final_decision.md").write_text(CARD); (d / "trade_proposal.md").write_text("x")
    (d / "investment_plan.md").write_text("## Directional stance\nNEUTRAL — conviction LOW\n")
    t.ROOT = t.u.ROOT = root
    t.STATE, t.LOG = root / "pipeline" / "tiers.json", root / "pipeline" / "tier_log.jsonl"
    g.run(TODAY, "NVDA"); g.run(TODAY, "NVDA")       # second run must not re-read HOLD as the raw verdict
    j = json.loads((d / "gate.json").read_text())
    assert (j["raw_verdict"], j["final_verdict"], j["stance"]) == ("BUY", "HOLD", "NEUTRAL")
    t.update(TODAY); assert not t.LOG.read_text()
    t.main(["set", "AMD", "removed", "測試"]); assert "測試" in t.LOG.read_text()
    p = t.plan("semi", TODAY)
    assert p["must_full"] == ["MRVL"] and "AMD" in p["skip"] and p["day_full_left"] == t.DAILY_FULL_CAP - 1
    assert t.picks("semi", TODAY)["full"] == ["MRVL"], "no screen file -> held only"
    s = root / "daily" / TODAY / "semi"; s.mkdir()
    rows = {"TSM": {"eligible": True, "rank": 2}, "MU": {"eligible": True, "rank": 1}, "ARM": {"eligible": False}}
    (s / "peer_screen.json").write_text(json.dumps({"rows": rows}))
    assert t.picks("semi", TODAY)["full"] == ["MRVL", "MU", "TSM"]
print("ok")
