#!/usr/bin/env python3
"""Decision gate (v3): the BUY conditions are enforced here, not only asked for in a prompt.

A BUY survives only if ALL hold, else it becomes HOLD and the card says why:
  1. research-manager stance is LONG
  2. the card is priced and 1.5 <= (T1 - entry) / (entry - stop) <= 3.0, from its own levels.
     v2 BUY outcomes: R:R > 3 won 12% / -0.58R (CI95 below 0 — stop too tight or T1 stretched),
     < 1.5 also lost; 1.5-3 was about break-even. In-sample, so gate.json keeps the raw verdict.
  3. `## 相對同業` names at least one real peer it should beat (peer groups only)

Writes gate.json next to every card (stubs too) with the RAW and the FINAL verdict plus
the pipeline version, so peer_excess.py can test whether the gate itself adds anything.

    gate.py DATE TICKER [TICKER ...]
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_dashboard as bd  # noqa: E402
import levels  # noqa: E402
import tiers  # noqa: E402
import universe as u  # noqa: E402

PIPELINE = "v3.0"
MIN_RR, MAX_RR = 1.5, 3.0
MARK = "## v3 gate"


def edge_peers(text, ticker):
    m = re.search(r"^##\s*相對同業.*?$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    peers = [p for p in u.PEER_GROUPS.get(u.primary_group(ticker), []) if p != ticker]
    # TW names are often written without the exchange suffix (2368 for 2368.TW)
    return [p for p in peers if m and re.search(rf"(?<![\w.]){re.escape(p.split('.')[0])}(?!\w)", m.group(1))]


def check(text, ticker, stance):
    """-> (raw_verdict, rr_to_T1, peers_named, failed conditions)"""
    card = bd.parse_final_decision(text)
    p = levels.plan_status(card)
    e, s, t1 = p["entry_mid"], p["stop"], p["t1"]
    rr = round((t1 - e) / (e - s), 2) if None not in (e, s, t1) and e > s else None
    peers, fails = edge_peers(text, ticker), []
    if (card["verdict"] or "").upper() == "BUY":
        if stance != "LONG":
            fails.append(f"研究經理立場是 {stance or '缺'},不是 LONG")
        if levels.price_unavailable(text) or rr is None:
            fails.append("沒有完整可算的進場/停損/T1")
        elif not MIN_RR <= rr <= MAX_RR:
            fails.append(f"到 T1 的 R:R 是 {rr},不在 {MIN_RR}–{MAX_RR}")
        if u.primary_group(ticker) and not peers:
            fails.append("「相對同業」沒有指名任何同業")
    return (card["verdict"] or "UNKNOWN").upper(), rr, peers, fails


def downgrade(text, fails):
    text = re.sub(r"(FINAL TRANSACTION PROPOSAL:\s*)\*\*\s*BUY\s*\*\*", r"\1**HOLD**", text)
    text = re.sub(r"(^##\s*Verdict\s*\n+\s*)(\S+)",
                  lambda m: m.group(1) + ("續抱" if "加碼" in m.group(2) else "REJECT"), text, count=1, flags=re.M)
    note = f"\n{MARK}\n原判定 BUY,改為 HOLD:\n" + "".join(f"- {f}\n" for f in fails)
    end = "FINAL DECISION COMPLETE"
    return text.replace(end, note + "\n" + end) if end in text else text.rstrip() + "\n" + note


def run(date, ticker):
    d = u.ROOT / "daily" / date / ticker
    f = d / "final_decision.md"
    if not f.is_file():
        return f"{ticker}: 沒有 final_decision.md"
    text = f.read_text(encoding="utf-8", errors="ignore")
    if MARK in text and (d / "gate.json").is_file():
        return f"{ticker}: 已處理過"
    full, stance = (d / "trade_proposal.md").is_file(), tiers.stance_of(d)
    raw, rr, peers, fails = check(text, ticker, stance)
    if fails:
        f.write_text(downgrade(text, fails), encoding="utf-8")
    final = "HOLD" if fails else raw
    (d / "gate.json").write_text(json.dumps(
        {"pipeline": PIPELINE, "date": date, "ticker": ticker, "full": full, "raw_verdict": raw, "final_verdict": final,
         "stance": stance, "rr_t1": rr, "peers_named": peers, "fails": fails}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    return f"{ticker}: {raw} -> {final}" + (" (" + "; ".join(fails) + ")" if fails else "")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    for t in sys.argv[2:]:
        print(run(sys.argv[1], t))
