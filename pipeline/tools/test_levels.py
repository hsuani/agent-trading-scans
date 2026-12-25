#!/usr/bin/env python3
"""Self-check for entry/stop level parsing. Run: python3 test_levels.py

Regression guard for the fake-price class of bug. _first_nums used to take the
first two numbers out of whatever the entry field said. When a scan hit
PRICE_DATA_UNAVAILABLE the analyst correctly refused to quote levels and wrote a
condition instead — "2026 年 9 月上旬 8 月月營收公布…" — and the parser averaged
the YEAR and the MONTH into an entry price of (2026+9)/2 = 1017.5. Both 3017.TW
and 6805.TW landed on that same number, it was shown on the dashboard as a real
entry, and validate.py then reported it as 疑似幻想價 — blaming the analyst for a
number the parser invented.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("TRADING_SCANS_ROOT", os.getcwd())

from build_dashboard import _first_nums, derive_targets, parse_rr, compute_score  # noqa: E402

# 0. No R:R in the card -> None, and the score must not pretend it was 1.5x.
assert parse_rr("no ratio here") is None and parse_rr("R:R to T2 ≈ 2.70") == 2.7
assert derive_targets("$100 – $104", "$95", None)[2] is None
s_none = compute_score({"verdict": "BUY"}, "VERDICT: BUY 信心度 60%")[0]
s_rr = compute_score({"verdict": "BUY"}, "VERDICT: BUY 信心度 60% R:R to T2 = 2.5")[0]
assert s_none == 50.0 and s_rr == 75.0, (s_none, s_rr)
assert compute_score({"verdict": "BUY"}, "VERDICT: BUY 信心度 60% PRICE_DATA_UNAVAILABLE")[0] == 17.5

# 0a. Targets: currency prefix and thousands commas are part of the price, the
#     "R:R to T1" ratio row never is (3037.TW 2026-12-24 showed T1 = 2.0).
from build_dashboard import parse_final_decision as pfd  # noqa: E402
c = pfd("| Target 1 | TWD 790.00 |\n| Target 2 | TWD 858.00 |\n| R:R to T1 | 2.0（655 進場） |")
assert (c["t1"], c["t2"]) == ("790.00", "858.00"), c
c = pfd("| **Target 1 (T1)** | NT$3,682 |\n| Target 2 | **NT$4,734** |")
from levels import parse_price  # noqa: E402
assert (parse_price(c["t1"]), parse_price(c["t2"])) == (3682.0, 4734.0), c
c = pfd("| R:R to T1 | 2.0 |\n| R:R T2 | 3.1 |")
assert (c["t1"], c["t2"]) == ("", ""), c
c = pfd("至 T1 約 1.8、至 T2 約 3.0\n| Target 1 | $316.00 |\n| Target 2 | $339.63 |")
assert (c["t1"], c["t2"]) == ("316.00", "339.63"), c
c = pfd("目標: T1 $6,095、T2 $7,440")
assert (c["t1"], c["t2"]) == ("6,095", "7,440"), c

# 0b. The PM's trade-card table is the primary source: letter grade maps to a %
#     only when the card gives none, R:R to T1 drives the score, 不適用 is None.
from build_dashboard import parse_card, GRADE_PCT  # noqa: E402
card = "| Field | Value |\n|---|---|\n| Conviction | M |\n| R:R to T1 | 1.5 |\n"
assert parse_card(card) == {"grade": "M", "conviction": None, "rr_t1": 1.5, "rr_t2": None}
assert parse_card("| Conviction | L（約 40%） |\n| R:R to T1 | 約 2.4（區間中點 $3,725 計）|\n| R:R to T2 | 約 4.4 |") \
    == {"grade": "L", "conviction": 40, "rr_t1": 2.4, "rr_t2": 4.4}
assert parse_card("| Conviction | REJECT 信心 M |\n| R:R to T1 | 不適用（多、空兩向 R:R 均低於 2.0 門檻） |")["rr_t1"] is None
assert parse_card("| Conviction | M（續抱）／L（加碼） |")["grade"] == "M"
sc, conf, rr, _, meta = compute_score({"verdict": "BUY"}, card)
assert (conf, rr, meta["conv_source"], meta["rr_source"]) == (GRADE_PCT["M"], 1.5, "grade", "T1")
assert sc == round(50 * (1 + 1.5 / 5), 1), sc      # conviction is displayed, not scored
assert compute_score({"verdict": "BUY"}, card.replace("1.5", "4.0"))[0] == 50.0, "R:R to T1 > 3 earns no bonus"
assert compute_score({"verdict": "BUY"}, "VERDICT: BUY 信心度 60%")[4]["conv_source"] == "stated"
assert compute_score({"verdict": "BUY"}, "nothing here")[4] == {"grade": None, "conv_source": "default", "rr_source": None, "rr_t1": None, "rr_t2": None}

# 1. A card that refuses to quote a level yields NO number, whatever digits the
#    sentence happens to contain. This is the rule that matters: the downstream
#    treats a missing level as 價格待補, which is the truth.
for txt in (
    "2026 年 9 月上旬 8 月月營收公布，達 Q2 單月均值（≈ NT$16.4 億）以上，以市價執行首批",
    "PRICE_DATA_UNAVAILABLE — 待 2026-08-26 財報後即時報價恢復",
    "無即時價格，暫不給進出場價位（財報後不晚於 2026-08-06 開盤）",
    "不設價位（PRICE_DATA_UNAVAILABLE）。進場條件＝2026-08-27 Q2 報告消化完畢（發布後 24–48 小時）",
    "無即時價格；三項條件同夜同時成立才進場：Q2 non-GAAP EPS ≥$0.80",
):
    assert _first_nums(txt) == [], (txt, _first_nums(txt))

# The exact pair that produced 1017.5.
assert derive_targets("2026 年 9 月上旬 8 月月營收公布，達 Q2 單月均值以上", "", None) \
    == (None, None, None, None)

# 2. Real levels still parse, including ranges where only the low end carries the
#    currency marker — taking just the low end would shift every derived target.
for txt, want in (
    ("$270.00 – $275.00",                      [270.0, 275.0]),
    ("NT$2,050 – NT$2,100",                    [2050.0, 2100.0]),
    ("NT$390–401（首選）/ NT$497（次選）",        [390.0, 401.0]),
    ("NT$6,000 – 6,300（分兩批各 0.20% NAV）",   [6000.0, 6300.0]),
    ("** TWD 775–795（目標均價 ≤ NT$785）",      [775.0, 795.0]),
    ("$310 / $360 call spread（現價 $303.58）",  [310.0, 360.0]),
    ("$226.00 – $230.00（R:R 3.9x, 上檔 12%）",  [226.0, 230.0]),
    ("1,017.5 – 1,050.0",                      [1017.5, 1050.0]),
):
    assert _first_nums(txt) == want, (txt, _first_nums(txt), want)

# 3. Units that are not prices never become one, even with no currency marker.
for txt in (
    "Q2 財報後 1–3 個交易日以市價分批",     # trading days
    "到期 2026-09/10 涵蓋財報後 4-6 週",   # weeks
    "H2 EPS 達標後進場，Q3 毛利率 ≥ 32%",  # halves / quarters / percent
    "2026Q3 財報後再評估",
):
    assert _first_nums(txt) == [], (txt, _first_nums(txt))

# 4. A normal long card still derives a full ladder.
emid, stop, t1, t2 = derive_targets("$270.00 – $275.00", "$256.10", 3.4)
assert emid == 272.5 and stop == 256.1 and t1 and t2 and t1 < t2, (emid, stop, t1, t2)

print("ok")
