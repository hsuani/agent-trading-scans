#!/usr/bin/env python3
"""
Aggregate all latest sector scans → single interactive dashboard.html.

Walks /Users/yht/Study/scans/daily/{DATE}/{SECTOR}/sector_report.md and each
ticker's final_decision.md, parses key fields (verdict, entry, stop,
T1/T2, size, triggers), embeds the whole thing as a JSON payload into
a self-contained HTML page that:

  - Lists every ticker grouped by sector
  - Color-codes verdict (BUY/HOLD/SELL)
  - Lets user check / uncheck "armed" status per ticker
  - Lets user record trade entries (size, price, time) per ticker
  - Persists everything to localStorage (no server)
  - Shows "next step" message based on current state
  - Provides "arm all triggers" / "disarm all" bulk actions
  - Links to per-sector full HTML report and catalyst calendar

Run after each sector scan or via launchd post-step.
"""
import json
from collections import OrderedDict
import re
from datetime import date, datetime, timezone, timedelta

_TPE = timezone(timedelta(hours=8))   # Asia/Taipei — all task/run times display in TPE


def _tpe(ts, fmt="%Y-%m-%d %H:%M"):
    """ISO timestamp (with tz, or naive=assume UTC) → Asia/Taipei display string."""
    if not ts:
        return "—"
    try:
        dt = datetime.fromisoformat(ts.strip().replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(_TPE).strftime(fmt)
    except Exception:
        return ts.replace("T", " ")[:16]
from pathlib import Path

import os as _os
# Portable root: env override, else repo root (<repo>/pipeline/tools/ → parents[2]).
SCANS = Path(_os.environ.get("TRADING_SCANS_ROOT") or Path(__file__).resolve().parents[2])
# Per-day scan output lives under daily/<date>/. dashboard.html, _catalysts.json,
# alerts.json and the doc HTMLs stay at the SCANS root.
DAILY = SCANS / "daily"


def _date_dirs():
    """Yield date-named dirs from daily/ (tolerating a missing daily/ → root)."""
    base = DAILY if DAILY.is_dir() else SCANS
    for d in base.iterdir():
        if d.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d.name):
            yield d


OUT = SCANS / "dashboard.html"

# Taxonomy lives in universe.py (single source). These names are kept so the
# rest of this file and validate.py keep working unchanged.
import universe as _u
import tiers as _tiers
SECTOR_LABELS = _u.LABELS
SECTORS_ORDER = list(_u.all_groups().keys())
SECTOR_TICKERS = _u.all_groups()
serenity_universe = _u.serenity_universe


def latest_scan_for_sector(sector: str) -> Path | None:
    """Find the most recent date dir that has scans/{date}/{sector}/sector_report.md."""
    candidates = []
    # A v2 group reads its v1 predecessor dirs (read-only) until it has its own report.
    for d in _date_dirs():
        for key in [sector] + _u.LEGACY_DIRS.get(sector, []):
            if (d / key / "sector_report.md").exists():
                candidates.append((d.name, d)); break
    if not candidates:
        return None
    candidates.sort(reverse=True)
    return candidates[0][1]


def parse_final_decision(text: str) -> dict:
    """Best-effort parse of a final_decision.md (Chinese or English)."""
    out = {
        "verdict": "UNKNOWN",
        "modify":  "",
        "entry":   "",
        "stop":    "",
        "t1":      "",
        "t2":      "",
        "size":    "",
        "horizon": "",
        "triggers": [],
        "monitoring": "",
        "raw_preview": "",
    }
    if not text:
        return out

    out["raw_preview"] = text[:400]

    # Verdict appears in several formats across agent outputs:
    #   "FINAL TRANSACTION PROPOSAL: **BUY**"  /  "## VERDICT: BUY"  /  "VERDICT：HOLD"
    for _vpat in (r"FINAL TRANSACTION PROPOSAL[:：]\s*\*{0,2}\s*(BUY|HOLD|SELL)",
                  r"VERDICT[:：]\s*\*{0,2}\s*(BUY|HOLD|SELL)"):
        m = re.search(_vpat, text, re.I)
        if m:
            out["verdict"] = m.group(1).upper()
            break

    # MODIFY/APPROVE/REJECT
    # New-position verdicts are English; held-position verdicts are Chinese
    # (加碼/續抱/減碼/出場) — both 減碼 and 出場 map to a SELL first line, so keep
    # the Chinese word here or the dashboard cannot tell a trim from a full exit.
    # Anchored first: held-position verdicts (加碼/續抱/減碼/出場) also appear in
    # the invalidation section as "→ 減碼 / 出場", so a whole-doc search would
    # mis-read a 續抱 card as a trim. Only accept them next to the Verdict heading.
    m = re.search(r"Verdict[:：]?\s*\n?\s*(?:新倉|持倉)?\s*[:：]?\s*\**"
                  r"(APPROVE|MODIFY|REJECT|加碼|續抱|減碼|出場)", text, re.I)
    if not m:
        # Pre-2026-08 cards state it in prose ("採用 **MODIFY**（…）") with no
        # Verdict heading. Fall back to a loose search, English tokens ONLY.
        m = re.search(r"(APPROVE|MODIFY|REJECT)", text)
    if m:
        out["modify"] = m.group(1)

    # Trade card lines (markdown table or bullet-like)
    def grab(pattern: str) -> str:
        m = re.search(pattern, text, re.I)
        return m.group(1).strip().rstrip(" ,") if m else ""

    # SEP tolerates markdown bold (**進場**:) between label and colon.
    SEP = r"\s*\*{0,2}\s*[:：\|]"
    out["entry"]   = grab(r"(?:Entry zone|Entry|進場區?間?|進場)" + SEP + r"\s*([^\n|]+)")
    out["stop"]    = grab(r"(?:Stop[- ]loss|Stop|停損|止損)" + SEP + r"\s*([^\n|]+)")
    out["size"]    = grab(r"(?:Size|尺寸|倉位|大小)" + SEP + r"\s*([^\n|]+)")
    out["horizon"] = grab(r"(?:Horizon|時間範圍|時間框架|持有期|期限|時程)" + SEP + r"\s*([^\n|]+)")
    # T1/T2 may be on their own line ("目標1: $78") OR combined on one
    # "目標: T1 $78 / T2 $105" line where the value follows a space, not a
    # colon. Make the separator optional and stop the capture at "/" or ",".
    # Currency (NT$ / TWD / US$ / ₩ …), bold and 約 may precede the number, and
    # thousands commas belong to it. "R:R to T1 | 2.0" is a ratio row, never a
    # target: blank those labels first or it is picked up when T1 itself fails.
    tgt_text = re.sub(r"R\s*[:/：]?\s*R\s*\**\s*[(（]?\s*(?:to|@|至|到)?\s*(?:Target ?|T|目標 ?)[12一二]", "R:R", text, flags=re.I)
    TGT = (SEP + r"?\s*\**\s*(?:約|≈|~)?\s*(?:NT\$|US\$|HK\$|TWD|NTD|USD|KRW|₩|\$)?\s*"
           r"(\d{1,3}(?:,\d{3})+[^\n/|，,（(、；;]*|[0-9][^\n/|，,（(、；;]*)")

    def grab_target(label: str) -> str:
        # Table rows before prose, and a price-shaped value before a ratio
        # ("至 T1 約 1.8"); the first raw hit is only the last resort.
        rows = "\n".join(l for l in tgt_text.splitlines() if l.lstrip().startswith("|"))
        hits = [m.group(1).strip().rstrip(" ,*") for src in (rows, tgt_text)
                for m in re.finditer(label + TGT, src, re.I)]
        return next((h for h in hits if _lv.parse_price(h)), hits[0] if hits else "")

    out["t1"]      = grab_target(r"(?:Target ?1|T1|目標 ?1|目標一)")
    out["t2"]      = grab_target(r"(?:Target ?2|T2|目標 ?2|目標二)")

    # Trade-card markdown TABLE fallback: rows like "| **Target 1 (T1)** | $237 |"
    # defeat the line regexes (parenthetical "(T1)" sits between label and value,
    # value in a separate cell). Parse table rows generically and fill any field
    # still empty. Price fields require the value to start with $/digit so R:R
    # formula rows ("($237 − $228)/…") and notes don't leak in.
    _PRICE = ("entry", "stop", "t1", "t2")
    _TABLE_KW = [
        ("entry",   ("進場", "entry", "建倉", "buy zone", "進場區間", "進場價")),
        ("stop",    ("止損", "停損", "stop")),
        ("t1",      ("target 1", "t1", "目標1", "目標 1", "目標一")),
        ("t2",      ("target 2", "t2", "目標2", "目標 2", "目標二")),
        ("size",    ("倉位", "position", "size", "nav", "部位")),
        ("horizon", ("時間", "horizon", "持有", "期限", "時程", "時間框架")),
    ]
    for line in text.splitlines():
        if line.count("|") < 2:
            continue
        cells = [c.strip().strip("*").strip() for c in line.split("|") if c.strip()]
        if len(cells) < 2:
            continue
        label, value = cells[0].lower(), cells[1]
        if set(value) <= set("-: "):   # skip header separator rows
            continue
        for field, kws in _TABLE_KW:
            if out[field] or not any(kw in label for kw in kws):
                continue
            if field in _PRICE and not re.match(r"^(?:NT\$|US\$|HK\$|TWD|NTD|USD|KRW|₩|\$)?\s*[0-9]", value):
                continue
            if field in ("t1", "t2") and re.search(r"r\s*[:/：]?\s*r\b", label):
                continue            # ratio row, not a target
            out[field] = value.rstrip(" ,")
            break

    # Triggers — collect lines mentioning "trigger" / "觸發" / "若 ... 則"
    triggers = []
    for line in text.splitlines():
        s = line.strip().lstrip("-* ").rstrip()
        if not s or len(s) > 280:
            continue
        if re.search(r"(trigger|觸發|若.*則|破 ?\$|跌破|突破|reclaim|站上|站穩|invalidat|失效)",
                     s, re.I):
            triggers.append(s)
    out["triggers"] = triggers[:8]

    # Monitoring trigger
    mon = grab(r"(?:Monitoring trigger|監控觸發|監測觸發)\s*[:：\|]\s*([^\n]+)")
    if mon:
        out["monitoring"] = mon

    return out


def parse_sector_report(text: str) -> dict:
    """Pull the ranking table + top pick from sector_report.md."""
    out = {"top_pick": "", "contrarian": "", "pairs": "", "risk_budget": ""}
    if not text:
        return out

    def grab(pat: str) -> str:
        m = re.search(pat, text, re.I)
        return m.group(1).strip()[:160] if m else ""

    out["top_pick"]    = grab(r"(?:Top pick|Consensus top pick|共識首選)[\s\S]{0,300}?\*\*([A-Z\.]+)\*\*")
    out["contrarian"]  = grab(r"(?:Contrarian pick|逆向選股|反向首選)[\s\S]{0,300}?\*\*([A-Z\.]+)\*\*")
    out["pairs"]       = grab(r"(?:Pairs trade|配對交易|對沖交易)([\s\S]{0,200})")
    out["risk_budget"] = grab(r"(?:Sector risk budget|Risk budget|風險預算)([\s\S]{0,200})")

    return out


def collect_ticker_history(ticker: str) -> dict:
    """Walk all dated scans/ dirs and collect any final_decision.md for this ticker.
    Returns {date: card_dict} ordered ascending."""
    history = {}
    for d in sorted(_date_dirs()):
        final = d / ticker / "final_decision.md"
        if not final.exists():
            continue
        try:
            text = final.read_text(encoding="utf-8", errors="ignore")
            card = parse_final_decision(text)
            card["scan_date"] = d.name
            # Drop bulky fields from history to keep payload small
            card.pop("raw_preview", None)
            card.pop("triggers", None)
            history[d.name] = card
        except Exception:
            continue
    return history


def parse_conviction(text: str) -> int:
    """Parse confidence % from final_decision.md. Returns 0-100."""
    if not text:
        return 50
    # Match "信心度 X%" / "conviction X%" / "信心 X%"
    m = re.search(r"(?:conviction|信心(?:度)?)[^0-9]{0,30}(\d{1,3})\s*%", text, re.I)
    if m:
        return int(m.group(1))
    # Match "MEDIUM (62%)" — first %-pattern in early lines
    head = text[:1500]
    m = re.search(r"\((\d{2,3})\s*%\)", head)
    if m:
        v = int(m.group(1))
        if 30 <= v <= 100:
            return v
    return 50


def _conviction_parsed(text: str) -> bool:
    """True when parse_conviction found a real figure (else it returned the 50 default)."""
    if not text:
        return False
    if re.search(r"(?:conviction|信心(?:度)?)[^0-9]{0,30}(\d{1,3})\s*%", text, re.I):
        return True
    m = re.search(r"\((\d{2,3})\s*%\)", text[:1500])
    return bool(m and 30 <= int(m.group(1)) <= 100)


GRADE_PCT = {"H": 75, "M": 55, "L": 40}   # PM card letter grade -> % when the card gives no figure
_CARD_ROW = r"^\|\s*{label}\s*\|\s*(.+?)\s*\|"


def _card_cell(text: str, label: str):
    m = re.search(_CARD_ROW.format(label=label), text, re.M | re.I)
    return m.group(1) if m else None


def _cell_ratio(cell):
    if not cell or re.search(r"不適用|N/?A|無", cell[:6]):
        return None
    m = re.search(r"\d+(?:\.\d+)?", cell)
    if m and 0.2 <= float(m.group()) <= 20:
        return float(m.group())
    return None


def parse_card(text: str) -> dict:
    """Read the portfolio-manager's trade-card table (`| Conviction | M（約 55%） |`,
    `| R:R to T1 | 1.8 |`). Returns grade H/M/L, stated conviction %, R:R to T1/T2 —
    each None when the row is absent or says 不適用."""
    out = {"grade": None, "conviction": None, "rr_t1": None, "rr_t2": None}
    if not text:
        return out
    cell = _card_cell(text, "Conviction")
    if cell:
        g = re.search(r"\b([HML])\b", cell)
        out["grade"] = g.group(1) if g else None
        pct = re.search(r"(\d{1,3})\s*%", cell)
        if pct and 1 <= int(pct.group(1)) <= 100:
            out["conviction"] = int(pct.group(1))
    out["rr_t1"] = _cell_ratio(_card_cell(text, r"R:R to T1"))
    out["rr_t2"] = _cell_ratio(_card_cell(text, r"R:R to T2"))
    return out


def parse_rr(text: str):
    """Parse R:R to T2 if any. Returns the ratio, or None when the card states
    none — callers must not treat a placeholder as a real target (the outcome
    tracker showed the old 1.5 default put T1 at 0.75R and inflated win rates)."""
    if not text:
        return None
    # Match "R:R T2 = 2.7" or "T2 R:R 3.0" or "R:R to T2 ≈ 2.70" or "T2 = 3.5x"
    patterns = [
        r"R[:\s]?R[\s\(\)]*(?:to\s+)?T2[^\d]{0,20}(\d+(?:\.\d+)?)",
        r"T2[^\d\n]{0,15}R[:\s]?R[^\d]{0,5}(\d+(?:\.\d+)?)",
        r"T2[^\n]{0,40}?(\d+(?:\.\d+)?)\s*[xX×]",
    ]
    for p in patterns:
        m = re.search(p, text)
        if m:
            try:
                v = float(m.group(1))
                if 0.2 <= v <= 20:
                    return v
            except ValueError:
                continue
    return None


def is_phase1_only(text: str) -> bool:
    if not text:
        return False
    return bool(re.search(r"PHASE 1 ONLY|Phase-1-only|僅\s*Phase[ -]1|跳過.*Top\s*\d", text, re.I))


def compute_score(card: dict, text: str) -> tuple[float, int, float, bool, dict]:
    """Score a ticker for Top 20 ranking. Returns (score, conviction%, rr, phase1_only, meta).
    rr is the stated R:R to T1 (the PM card's field) or, for legacy free-text cards,
    the parsed R:R to T2; meta says which, plus the letter grade and conviction source."""
    v = (card.get("verdict") or "UNKNOWN").upper()
    weight = {"BUY": 1.0, "SELL": 0.65, "HOLD": 0.3, "UNKNOWN": 0.05}.get(v, 0.05)
    cd = parse_card(text)
    if cd["conviction"] is not None:
        conf, conv_src = cd["conviction"], "stated"
    elif cd["grade"]:
        conf, conv_src = GRADE_PCT[cd["grade"]], "grade"
    elif _conviction_parsed(text):
        conf, conv_src = parse_conviction(text), "stated"
    else:
        conf, conv_src = 50, "default"
    if cd["rr_t1"] is not None:
        rr, rr_src = cd["rr_t1"], "T1"
    else:
        legacy = parse_rr(text)
        rr, rr_src = (legacy, "T2") if legacy is not None else (None, None)
    phase1 = is_phase1_only(text)
    price_missing = _lv.price_unavailable(text)
    # Phase-1-only and no-price cards are research notes, not trade plans: demote both.
    modifier = 0.35 if (phase1 or price_missing) else 1.0
    # Score: verdict * (1 + rr/5) * modifier, scaled to 0-100. No R:R -> factor 1, not a fake 1.5x.
    # R:R to T1 above 3 earns no bonus: those BUY cards won 12% (-0.58R) — tight stop or wishful T1.
    # Conviction is shown but NOT scored: over 2,833 v2 cards it did not predict 20d return vs peers.
    bonus = 1 + min(rr, 5) / 5 if rr and not (rr_src == "T1" and rr > 3) else 1.0
    score = weight * 50 * bonus * modifier
    meta = {"grade": cd["grade"], "conv_source": conv_src, "rr_source": rr_src,
            "rr_t1": cd["rr_t1"], "rr_t2": cd["rr_t2"]}
    return round(score, 1), conf, rr, phase1, meta


def compute_top20(sectors_data: dict, quotes: dict | None = None) -> tuple[list, list]:
    """Rank all tickers across sectors -> (top 20 by composite score, needs_reprice list).
    Levels come from levels.plan_status: R multiples / percents are never prices;
    a card whose entry is off-scale vs the live quote is excluded and reported."""
    quotes = quotes or {}
    ranked, needs_reprice = [], []
    tier_state = _tiers.load()
    for sector, sd in sectors_data.items():
        if sector in _u.NO_PEER_RANKING:
            continue            # serenity / tw_unassigned are watchlists, not comparables
        for t in sd.get("tickers", []):
            # Re-read final_decision text for scoring
            scan_date = t.get("scan_date")
            ticker = t.get("ticker")
            if _tiers.tier_of(ticker, tier_state) == "removed":
                continue            # no longer scanned: its last card must not keep a rank
            final_md = DAILY / scan_date / ticker / "final_decision.md"
            text = ""
            if final_md.exists():
                try:
                    text = final_md.read_text(encoding="utf-8", errors="ignore")
                except Exception:
                    text = ""
            score, conf, rr, phase1, meta = compute_score(t, text)
            price_missing = _lv.price_unavailable(text)
            q = quotes.get(ticker) or {}
            plan = _lv.plan_status(t, quote=q.get("price"))
            qstat = _lv.quote_status(q.get("quote_at")) if q else "UNAVAILABLE"
            emid, snum, t1s, t2s = plan["entry_mid"], plan["stop"], plan["t1"], plan["t2"]
            if plan["plan"] == "LEVEL_SCALE_SUSPECT":
                needs_reprice.append({"ticker": ticker, "sector": sector, "scan_date": scan_date,
                                      "reason": plan["reason"]})
                continue        # a NT$340 card on a NT$1,330 stock ranks nowhere until re-scanned
            ready = _lv.trade_ready(plan["plan"], qstat, scan_date, phase1_only=phase1)
            if price_missing and ready == "ACTIONABLE":
                ready = "RESEARCH_ONLY"   # the card itself said it had no price when written
            quality = []
            if rr is None:
                quality.append("no R:R parsed")
            elif meta["rr_source"] == "T2":
                quality.append("R:R from T2")      # legacy free-text card, no T1 ratio
            if t1s is None:
                quality.append("T1 derived" if rr else "no T1")
            if meta["conv_source"] == "default":
                quality.append("conv default")
            # R:R to T2: the card's own figure, else arithmetic on its stated levels (≈)
            rr2, rr2_derived = meta["rr_t2"], False
            if rr2 is None and None not in (emid, snum, t2s) and emid > snum:
                rr2, rr2_derived = round((t2s - emid) / (emid - snum), 2), True
            # LOW = the score rests on a fallback (no R:R) — no ordinal rank for those;
            # MEDIUM = derived T1 only; HIGH = all parsed.
            tier = ("LOW" if "no R:R parsed" in quality
                    else "MEDIUM" if quality else "HIGH")
            ranked.append({
                "trade_ready":  ready,
                "plan_status":  plan["plan"],
                "plan_reason":  plan["reason"],
                "quote_status": qstat,
                "quote_price":  q.get("price"),
                "score_quality": quality,
                "score_tier":   tier,
                "t1_stated":    t1s,
                "t2_stated":    t2s,
                "ticker":       ticker,
                "sector":       sector,
                "sector_label": SECTOR_LABELS.get(sector, sector),
                "verdict":      t.get("verdict", "UNKNOWN"),
                "modify":       t.get("modify", ""),
                "scan_date":    scan_date,
                "entry":        t.get("entry", "-"),
                "stop":         t.get("stop", "-"),
                "t1":           t.get("t1", "-"),
                "t2":           t.get("t2", "-"),
                "size":         t.get("size", "-"),
                "horizon":      t.get("horizon", "-"),
                "report_url":   t.get("report_url", ""),
                "score":        score,
                "conviction":   conf,
                "conv_grade":   meta["grade"],
                "conv_source":  meta["conv_source"],
                "rr_t1":        meta["rr_t1"],
                "rr_t2":        rr2,
                "rr_t2_derived": rr2_derived,
                "rr_source":    meta["rr_source"],
                "phase1_only":  phase1,
            })
    ranked.sort(key=lambda x: (x["score"], x["scan_date"]), reverse=True)
    return ranked[:20], needs_reprice


def tiers_html(limit=40) -> str:
    """Current scan tiers + the reason of every recent change (pipeline/tier_log.jsonl)."""
    state, held = _tiers.load(), _tiers.held()
    by = {}
    for t in sorted(_u.static_universe() | held):
        by.setdefault(_tiers.tier_of(t, state, held), []).append(t)
    label = {"held": "持倉(每週,完整)", "core": "核心(每週)", "watch": "觀察(隔週)",
             "tool": "工具(只跑 Phase 1)", "removed": "已剔除(不掃)"}
    lists = "".join(f'<p><b>{label[k]} {len(by[k])}</b>:{_esc(" ".join(by[k]))}</p>' for k in label if by.get(k))
    log = _tiers.LOG.read_text(encoding="utf-8").splitlines()[-limit:] if _tiers.LOG.is_file() else []
    rows = "".join("<tr>" + "".join(f'<td class="px-2 py-1 border-b">{_esc(str(e[k] or "—"))}</td>'
                                   for k in ("date", "ticker", "from", "to", "rule", "reason")) + "</tr>"
                   for e in map(json.loads, reversed(log)))
    table = ('<div class="overflow-x-auto"><table class="w-full text-xs mt-2"><tr class="bg-slate-100 text-left">'
             + "".join(f'<th class="px-2 py-1">{h}</th>' for h in ("日期", "標的", "原層級", "新層級", "規則", "原因"))
             + f"</tr>{rows}</table></div>") if rows else "<p>尚無異動紀錄</p>"
    return (f'<details id="tiers" class="bg-white rounded-lg shadow p-4 text-sm"><summary class="font-bold cursor-pointer">'
            f'掃描清單分層與異動原因(觀察 {len(by.get("watch", []))}、剔除 {len(by.get("removed", []))})</summary>'
            f'<div class="mt-2 space-y-1">{lists}{table}</div></details>')


def collect_payload() -> dict:
    """Walk scans/ and assemble the full dashboard data payload."""
    sectors_data = {}
    for sector in SECTORS_ORDER:
        scan_dir = latest_scan_for_sector(sector)
        if scan_dir is None:
            continue
        report_key = next((k for k in [sector] + _u.LEGACY_DIRS.get(sector, [])
                           if (scan_dir / k / "sector_report.md").exists()), sector)
        sector_report = scan_dir / report_key / "sector_report.md"
        sr_text = sector_report.read_text(encoding="utf-8", errors="ignore") if sector_report.exists() else ""

        tickers = []
        # Only include tickers that belong to THIS sector (per SECTOR_TICKERS map).
        # For each ticker, use the LATEST scan that has a final_decision.md,
        # which may be newer than the sector_report.md date (e.g. ad-hoc
        # single-ticker scan of CBRS post sector run).
        for tname in SECTOR_TICKERS.get(sector, []):
            history = collect_ticker_history(tname)  # {date: card}
            if not history:
                continue
            latest_date = sorted(history.keys())[-1]
            # Find the sector_report HTML matching that ticker's scan_date
            # (may differ from sector_scan_dir.name if ad-hoc); fall back to
            # the sector scan_dir.
            ticker_scan_dir = DAILY / latest_date
            data = history[latest_date].copy()
            data["ticker"] = tname
            data["scan_date"] = latest_date
            # Report URL: prefer same-date sector html, else latest sector html
            same_date_sector_html = ticker_scan_dir / sector / f"{sector}_{latest_date}.html"
            if same_date_sector_html.exists():
                data["report_url"] = f"./daily/{latest_date}/{sector}/{sector}_{latest_date}.html#ticker-{tname.replace('.', '_')}"
            else:
                data["report_url"] = f"./daily/{scan_dir.name}/{report_key}/{report_key}_{scan_dir.name}.html#ticker-{tname.replace('.', '_')}"
            data["history"] = history
            tickers.append(data)

        sectors_data[sector] = {
            "label":       SECTOR_LABELS.get(sector, sector),
            "scan_date":   scan_dir.name,
            "report_url":  f"./daily/{scan_dir.name}/{report_key}/{report_key}_{scan_dir.name}.html",
            # A legacy (v1) report's ranking was over a different peer set, so its
            # top pick / pairs must not be shown under the v2 group's name.
            "sector_meta": (parse_sector_report(sr_text) if report_key == sector
                            else {**parse_sector_report(""), "legacy_report": True, "legacy_key": report_key}),
            "tickers":     tickers,
        }

    # Pull catalyst calendar if present
    cat_file = SCANS / "_catalysts.json"
    catalysts = {}
    if cat_file.exists():
        try:
            cat_data = json.loads(cat_file.read_text(encoding="utf-8"))
            # Just keep next 30 upcoming events per ticker
            from collections import defaultdict
            today = date.today().isoformat()
            by_ticker = defaultdict(list)
            for c in cat_data.get("all", []):
                if c["date"] >= today and c.get("date_precision", "exact_day") == "exact_day":
                    by_ticker[c["ticker"]].append({
                        "date": c["date"], "category": c["category"],
                        "desc": (c["description"][:160] + "…") if len(c["description"]) > 160 else c["description"],
                    })
            for t in by_ticker:
                by_ticker[t] = sorted(by_ticker[t], key=lambda x: x["date"])[:8]
            catalysts = dict(by_ticker)
        except Exception:
            catalysts = {}

    # Current quotes come from the L0 monitor (alerts.json), never from a scan's
    # entry text — the dashboard's unrealized P/L must use a real last price.
    quotes = {}
    af = SCANS / "alerts.json"
    if af.exists():
        try:
            adoc = json.loads(af.read_text(encoding="utf-8"))
            for r in adoc.get("alerts", []):
                if r.get("price"):
                    quotes[r["ticker"]] = {"price": r["price"], "quote_at": adoc.get("generated_at", ""),
                                           "source": "yfinance · L0 monitor"}
        except Exception:
            quotes = {}

    top20, needs_reprice = compute_top20(sectors_data, quotes)

    return {
        "quotes":       quotes,
        "needs_reprice": needs_reprice,
        "no_peer_ranking": list(_u.NO_PEER_RANKING),
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "today":        date.today().isoformat(),
        "sectors":      sectors_data,
        "catalysts":    catalysts,
        "top20":        top20,
    }


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<title>Trading Dashboard — 互動式</title>
<script src="https://cdn.tailwindcss.com"></script>
<style>
  body { font-family: "PingFang TC", -apple-system, BlinkMacSystemFont, "Microsoft JhengHei", sans-serif; }
  .v-BUY  { background: #dcfce7; color: #166534; }
  .v-HOLD { background: #fef3c7; color: #92400e; }
  .v-SELL { background: #fee2e2; color: #991b1b; }
  .v-UNKNOWN { background: #f3f4f6; color: #374151; }
  .armed { border-left: 4px solid #f59e0b; }
  .filled-LONG { border-left: 4px solid #16a34a; background: #f0fdf4; }
  .filled-SHORT { border-left: 4px solid #dc2626; background: #fef2f2; }
  table { border-collapse: collapse; font-size: 0.85rem; }
  th, td { border: 1px solid #e5e7eb; padding: 0.4rem 0.6rem; vertical-align: top; }
  th { background: #f9fafb; }
  details > summary { cursor: pointer; padding: 0.25rem 0; }
  input[type="text"], input[type="number"], textarea {
    border: 1px solid #d1d5db; border-radius: 4px; padding: 4px 6px;
    font-size: 0.875rem; width: 100%;
  }
  textarea { min-height: 60px; }
  .next-step {
    background: #1e293b; color: #f8fafc; padding: 10px 14px;
    border-radius: 6px; font-size: 0.85rem; line-height: 1.5;
  }
  .ser-md h1 { font-size: 1rem; font-weight: 700; margin: 0.5rem 0 0.25rem; }
  .ser-md h2 { font-size: 0.9rem; font-weight: 700; margin: 0.5rem 0 0.25rem; color:#0f766e; }
  .ser-md h3 { font-size: 0.82rem; font-weight: 600; margin: 0.4rem 0 0.2rem; }
  .ser-md ul { list-style: disc; margin-left: 1.1rem; margin-bottom: 0.4rem; }
  .ser-md li { margin: 0.15rem 0; line-height: 1.45; }
  .ser-md p  { margin: 0.3rem 0; line-height: 1.45; }
  .ser-md strong { font-weight: 700; color:#0f172a; }
  .ser-md blockquote { border-left: 3px solid #99f6e4; padding-left: 0.6rem; color:#64748b; margin:0.3rem 0; }
  /* offset anchor jumps so the sticky nav doesn't cover the target section */
  section[id], [id] { scroll-margin-top: 72px; }
  .nav-dd > summary::-webkit-details-marker, .tools-menu > summary::-webkit-details-marker { display: none; }
  .nav-dd[open] > summary, .tools-menu[open] > summary { text-decoration: underline; }
  .diff-table td, .diff-table th { padding: 2px 8px; }
  .diff-table tr + tr td { border-top: 1px solid #f1f5f9; }
</style>
</head>
<body class="bg-slate-50 text-slate-900">

<header class="bg-slate-900 text-white px-6 py-4 shadow">
  <div class="max-w-7xl mx-auto flex flex-wrap items-center gap-4">
    <div>
      <h1 class="text-2xl font-bold">Trading Cockpit</h1>
      <p class="text-slate-300 text-xs mt-1">Data as of __GENERATED__ · Quotes __QUOTES_AT__ · __SCAN_STATE__ · 互動狀態存 localStorage</p>
    </div>
    <details class="ml-auto relative tools-menu">
      <summary class="cursor-pointer bg-slate-700 hover:bg-slate-600 text-white px-3 py-1.5 rounded text-sm select-none">⋯ Tools</summary>
      <div class="absolute right-0 mt-1 w-64 bg-white text-slate-800 rounded-lg shadow-xl border border-slate-200 p-2 text-sm z-30">
        <button onclick="exportLog()" class="w-full text-left px-2 py-1.5 rounded hover:bg-slate-100">📥 匯出 trade log (CSV)</button>
        <button onclick="exportHeld()" class="w-full text-left px-2 py-1.5 rounded hover:bg-slate-100">📤 匯出持倉 → held_tickers</button>
        <div class="border-t my-1"></div>
        <button onclick="armAll()" class="w-full text-left px-2 py-1.5 rounded hover:bg-amber-50 text-amber-800">⚡ Arm 全部</button>
        <button onclick="disarmAll()" class="w-full text-left px-2 py-1.5 rounded hover:bg-slate-100">🔒 Disarm 全部</button>
        <div class="border-t my-1"></div>
        <a href="./HOWTO_READ.html" target="_blank" class="block px-2 py-1.5 rounded hover:bg-slate-100">📘 閱讀指南</a>
        <a href="./SECTOR_OVERVIEWS.html" target="_blank" class="block px-2 py-1.5 rounded hover:bg-slate-100">📖 族群 overview</a>
        <a href="./_catalysts.json" target="_blank" class="block px-2 py-1.5 rounded hover:bg-slate-100">📅 catalyst JSON</a>
        <div class="border-t my-1"></div>
        <div class="px-2 pt-1 text-[10px] uppercase tracking-wide text-rose-600 font-bold">Danger zone</div>
        <button onclick="resetAll()" class="w-full text-left px-2 py-1.5 rounded hover:bg-rose-50 text-rose-700">🗑 清空所有本地狀態</button>
      </div>
    </details>
  </div>
</header>

<nav class="bg-slate-100 border-b border-slate-300 px-3 py-2 sticky top-0 z-20 text-sm">
  <div class="max-w-7xl mx-auto flex flex-wrap items-center gap-4">
    <a class="font-semibold text-slate-800 hover:underline" href="#top">Overview</a>
    <a class="font-semibold text-slate-800 hover:underline" href="#dashboard-root" onclick="showHoldings()">Holdings</a>
    <details class="relative nav-dd"><summary class="cursor-pointer font-semibold text-slate-800 select-none">Research ▾</summary>
      <div class="absolute left-0 mt-1 bg-white rounded-lg shadow-xl border border-slate-200 p-3 z-30 grid grid-cols-2 gap-x-6 gap-y-0.5 text-xs w-[30rem]">
        <div class="col-span-2 mb-1"><a class="text-blue-700 hover:underline font-semibold" href="#top20">🔬 Research Rank</a></div>
        <div class="font-bold text-slate-500 uppercase text-[10px] tracking-wide">US</div><div class="font-bold text-slate-500 uppercase text-[10px] tracking-wide">TW</div>
        __NAV_RESEARCH__
      </div></details>
    <details class="relative nav-dd"><summary class="cursor-pointer font-semibold text-slate-800 select-none">Watchlists ▾</summary>
      <div class="absolute left-0 mt-1 bg-white rounded-lg shadow-xl border border-slate-200 p-3 z-30 text-xs w-56 space-y-1">
        __NAV_WATCHLISTS__
        <div class="text-slate-400">Political Trades <span class="text-[10px]">(Phase 3)</span></div>
      </div></details>
    <details class="relative nav-dd"><summary class="cursor-pointer font-semibold text-slate-800 select-none">System ▾</summary>
      <div class="absolute left-0 mt-1 bg-white rounded-lg shadow-xl border border-slate-200 p-3 z-30 text-xs w-60 space-y-1">
        <a class="block text-blue-700 hover:underline" href="#system-status">🛠 Schedule / pipeline status</a>
        <a class="block text-blue-700 hover:underline" href="./alerts.html" target="_blank">🚨 L0 Alerts (full)</a>
        <a class="block text-blue-700 hover:underline" href="#leverage">⚖️ Portfolio overlay (正2)</a>
        <a class="block text-blue-700 hover:underline" href="./pipeline/outcomes/REPORT.md" target="_blank">📐 Outcome report (v2.0-baseline)</a>
        <a class="block text-blue-700 hover:underline" href="./pipeline/evidence/EVIDENCE_REPORT.md" target="_blank">🧾 Evidence shadow (NOT used by PM)</a>
        <a class="block text-blue-700 hover:underline" href="./daily_briefing.html" target="_blank">📅 Daily briefing</a>
      </div></details>
    <span class="ml-auto text-xs text-slate-500">__SCAN_STATE__</span>
  </div>
</nav>

<main id="top" class="max-w-7xl mx-auto p-6 space-y-6">

  __STATUS__

  __ALERTS__

  <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
    __LEVERAGE__
    __SERENITY_SUMMARY__
  </div>

  <section id="us-dca" class="space-y-3">
    <h2 class="text-lg font-bold px-1">🇺🇸 美股 ETF 定投 <span class="text-xs font-normal text-slate-500">核心定投 · 加碼階梯 · TQQQ 濾網 · 崩跌訊號（進階）· GitHub Actions 每日 21:40Z 更新</span></h2>
    __US_DCA__
  </section>

  __TIERS__

  <section id="top20" class="bg-white rounded-lg shadow p-4">
    <div class="flex items-baseline justify-between mb-3 border-b pb-2">
      <div>
        <h2 class="text-xl font-bold">🔬 Research Rank <span class="text-sm font-normal text-amber-700">(legacy heuristic — 研究順位,不是「最值得買」)</span> <span class="text-xs font-normal text-slate-400">更新 __GENERATED__</span></h2>
        <p class="text-xs text-slate-500">score = verdict × 50 × (1 + R:R T1 / 5) × modifier（R:R T1 > 3 不加分,歷史勝率僅 12%;conviction 只顯示、不計分:回測對同業超額報酬沒有預測力） · Phase-1-only / 無報價 × 0.35 · 無法解析 R:R 時不套預設值 · conviction 用卡片百分比,只有 H/M/L 時取 75/55/40% · R:R T1 為卡片自述;R:R T2 / T1 / T2 的 ≈ 為由自述價位推得 · v2.0-baseline stated-T1 expectancy −0.152R,此表僅供研究分配</p>
      </div>
      <div class="text-xs text-slate-500">Trade Ready = quote (LIVE / STALE / UNAVAILABLE) × plan (PRICED / UNPRICED / LEVELS_INVALID / LEVEL_SCALE_SUSPECT) → ACTIONABLE / NEEDS_REPRICE（數字錯,要重掃）/ RESEARCH_ONLY（無價位計畫）/ DATA_STALE · 尺度異常不進榜：__NEEDS_REPRICE__</div>
    </div>
    <div class="overflow-x-auto">
      <table class="w-full text-xs">
        <thead>
          <tr class="bg-slate-100">
            <th class="text-center">#</th>
            <th>Ticker</th>
            <th>Sector</th>
            <th>Verdict</th>
            <th class="text-right">Score</th>
            <th>Trade Ready</th>
            <th>Quality</th>
            <th class="text-right">Conv%</th>
            <th class="text-right">R:R T1</th>
            <th class="text-right">R:R T2</th>
            <th>Phase</th>
            <th>Entry</th>
            <th>Stop</th>
            <th>T1</th>
            <th>T2</th>
            <th>Size</th>
            <th>Scan</th>
            <th>Report</th>
          </tr>
        </thead>
        <tbody id="top20-tbody">
__TOP20_ROWS__
        </tbody>
      </table>
    </div>
  </section>

  <div id="filter-bar" class="bg-white rounded-lg shadow p-4 flex flex-wrap items-center gap-4 text-sm">
    <span class="font-semibold">過濾:</span>
    <label><input type="checkbox" id="f-buy"  checked> BUY</label>
    <label><input type="checkbox" id="f-hold" checked> HOLD</label>
    <label><input type="checkbox" id="f-sell" checked> SELL</label>
    <label><input type="checkbox" id="f-armed"> 僅顯示 armed</label>
    <label><input type="checkbox" id="f-filled"> 僅顯示已下單</label>
    <input type="text" id="f-search" placeholder="搜尋 ticker (e.g. TLN)" class="ml-auto" style="max-width:200px;">
  </div>

  <h2 class="text-sm font-bold uppercase tracking-wide text-slate-500 pt-2">Peer groups</h2>
  <div id="dashboard-root"></div>

  <h2 id="watchlists" class="text-sm font-bold uppercase tracking-wide text-slate-500 pt-2">Watchlists — dynamic signal sources (不排名)</h2>
  __SERENITY__

</main>

<script>
const DATA = __DATA__;
const STORAGE_KEY = "trading_dashboard_v2";  // v2: adds active_card snapshot (strategy A)

function loadState() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
  } catch { return {}; }
}
function saveState(s) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(s));
}

const STATE = loadState();

function tState(ticker) {
  if (!STATE[ticker]) STATE[ticker] = { armed: false, fills: [], notes: "", active_card: null };
  // Backward compat: older state may lack active_card
  if (STATE[ticker].active_card === undefined) STATE[ticker].active_card = null;
  return STATE[ticker];
}

// Snapshot a trade card into state. Used when user fills first time.
// Locks the stop/target you actually entered with so later scans don't drift.
function snapshotCard(ticker, scanCard) {
  return {
    locked_at:  new Date().toISOString(),
    scan_date:  scanCard.scan_date,
    verdict:    scanCard.verdict,
    entry:      scanCard.entry || "",
    stop:       scanCard.stop || "",
    t1:         scanCard.t1 || "",
    t2:         scanCard.t2 || "",
    size:       scanCard.size || "",
    horizon:    scanCard.horizon || "",
  };
}

// Find the historical scan card whose date is closest to (and <=) fill_date.
// Falls back to the earliest history entry if fill_date is before any scan,
// or to scanCard (latest) if no history.
function pickHistoricalCard(scanCard, fillDate) {
  const hist = scanCard.history || {};
  const dates = Object.keys(hist).sort();
  if (dates.length === 0) return scanCard;
  // Pick latest date <= fillDate
  let chosen = null;
  for (const d of dates) {
    if (d <= fillDate) chosen = d;
    else break;
  }
  if (chosen === null) chosen = dates[0];  // fill_date earlier than any scan, use earliest
  const c = hist[chosen];
  // Merge minimal latest fields into the historical card (ticker, report_url)
  return Object.assign({}, c, {ticker: scanCard.ticker, report_url: scanCard.report_url});
}

// Extract a single representative price from a string like "$310-315" or "$301.45".
function parsePrice(s) {
  if (s == null) return null;
  const m = String(s).match(/\$?\s*([\d,]+(?:\.\d+)?)/);
  return m ? Number(m[1].replace(/,/g, "")) : null;
}

// Return drift label "(+5.2% 🔻)" / "(-3.1% 🟢)" / "" if cannot compute.
// For stop/T1/T2 — positive drift downward is bearish for longs, upward is bullish.
function drift(activeVal, latestVal, field) {
  const a = parsePrice(activeVal);
  const b = parsePrice(latestVal);
  if (a == null || b == null || a === 0) return "";
  const pct = ((b - a) / a) * 100;
  if (Math.abs(pct) < 1) return `<span class="text-slate-400">(${pct >= 0 ? "+" : ""}${pct.toFixed(1)}%)</span>`;
  let arrow = "";
  if (field === "stop") {
    // For long: lower stop = bad (further loss); higher stop = better (tighter)
    arrow = pct < 0 ? " 🔻" : " 🟢";
  } else if (field === "t1" || field === "t2") {
    // Lower target = bad; higher = good
    arrow = pct < 0 ? " 🔻" : " 🟢";
  } else {
    arrow = pct < 0 ? " 🔻" : " 🟢";
  }
  const cls = Math.abs(pct) > 5 ? "text-rose-600 font-semibold" : "text-amber-600";
  return `<span class="${cls}">(${pct >= 0 ? "+" : ""}${pct.toFixed(1)}%${arrow})</span>`;
}

function showHoldings() {
  document.getElementById("f-filled").checked = true;
  render();
}

function armAll() {
  for (const s of Object.values(DATA.sectors)) {
    for (const t of s.tickers) {
      tState(t.ticker).armed = true;
    }
  }
  saveState(STATE); render();
}
function disarmAll() {
  for (const k of Object.keys(STATE)) STATE[k].armed = false;
  saveState(STATE); render();
}
function resetAll() {
  if (!confirm("確定清空所有 armed / 下單紀錄?")) return;
  localStorage.removeItem(STORAGE_KEY);
  for (const k of Object.keys(STATE)) delete STATE[k];
  render();
}

function toggleArmed(ticker) {
  tState(ticker).armed = !tState(ticker).armed;
  saveState(STATE); render();
}
function setNotes(ticker, txt) {
  tState(ticker).notes = txt;
  saveState(STATE);
}
function addFill(ticker, fill, scanCard) {
  const s = tState(ticker);
  // Snapshot active_card on first non-CLOSE fill (LONG / SHORT). Strategy A:
  // first entry locks the trade card; later scans don't auto-overwrite.
  // IMPORTANT: pick the historical scan card whose date matches the fill date,
  // not the latest scan — back-dated fills should reflect the conditions that
  // were known when the user actually traded.
  if (s.active_card === null && fill.side !== "CLOSE" && scanCard) {
    const histCard = pickHistoricalCard(scanCard, fill.time || new Date().toISOString().slice(0,10));
    s.active_card = snapshotCard(ticker, histCard);
  }
  s.fills.push(fill);
  saveState(STATE); render();
}

// Re-snapshot active_card from historical scan, based on a user-supplied date.
// Useful when fill was back-dated and the original snapshot grabbed the wrong scan.
function resnapFromDate(ticker, scanCard) {
  const s = tState(ticker);
  const firstFill = (s.fills && s.fills[0]) ? s.fills[0].time : new Date().toISOString().slice(0,10);
  const histDates = Object.keys(scanCard.history || {}).sort();
  if (histDates.length === 0) {
    alert("此 ticker 無歷史 scan, 無法重抓.");
    return;
  }
  const prompt_msg = `輸入進場日 (YYYY-MM-DD), 會抓 ≤ 此日的最近 scan.\n可用 scan: ${histDates.join(", ")}`;
  const dateInput = prompt(prompt_msg, firstFill);
  if (!dateInput) return;
  const dateClean = dateInput.trim();
  const histCard = pickHistoricalCard(scanCard, dateClean);
  if (!confirm(`重抓 ${histCard.scan_date} 的 scan: stop ${histCard.stop || "-"} / T1 ${histCard.t1 || "-"} / T2 ${histCard.t2 || "-"}?`)) return;
  s.active_card = snapshotCard(ticker, histCard);
  saveState(STATE); render();
}

// Manual edit of active_card fields. Useful if user filled at a date with no
// scan history, or if scan snapshot doesn't match what they actually traded.
function editActiveCard(ticker) {
  const s = tState(ticker);
  if (!s.active_card) {
    alert("尚未鎖定 active_card. 先 fill 一筆才能編輯.");
    return;
  }
  const a = s.active_card;
  const fields = ["entry", "stop", "t1", "t2", "size", "horizon", "scan_date"];
  const labels = {entry:"Entry", stop:"Stop", t1:"T1", t2:"T2", size:"Size", horizon:"Horizon", scan_date:"鎖定 scan 日期"};
  const updated = {};
  for (const f of fields) {
    const v = prompt(labels[f] + " (原: " + (a[f] || "-") + ")", a[f] || "");
    if (v === null) return;  // user cancelled
    updated[f] = v.trim();
  }
  Object.assign(s.active_card, updated);
  s.active_card.edited_at = new Date().toISOString();
  saveState(STATE); render();
}
function removeFill(ticker, i) {
  const s = tState(ticker);
  s.fills.splice(i, 1);
  // If no fills remain, also clear the active_card snapshot
  if (s.fills.length === 0) s.active_card = null;
  saveState(STATE); render();
}

// Manual override: replace the locked active_card with the latest scan card.
// Use after deliberate re-evaluation when the new scan thesis is convincing.
function updateActiveCard(ticker, scanCard) {
  if (!confirm("確定用最新 scan 覆蓋已鎖定的進場條件? (建議: 只在明確 thesis 改變時)")) return;
  tState(ticker).active_card = snapshotCard(ticker, scanCard);
  saveState(STATE); render();
}

// Exit position: clear all fills + active_card (preserves notes).
function exitPosition(ticker) {
  if (!confirm("確定登記出場? 會清除 active_card + fills (不可復原, 但 notes 保留)")) return;
  const s = tState(ticker);
  s.fills = [];
  s.active_card = null;
  saveState(STATE); render();
}

// Compute weighted-average entry price for net position.
// Strategy: process fills in time order. LONG adds to position with weighted avg cost.
// CLOSE reduces position at FIFO. SHORT treated as separate inverse position.
// Returns {netSize, avgPrice, side, totalCost} for net position.
function computePosition(fills) {
  let longLots = [];   // [{size, price}] FIFO queue
  let shortLots = [];
  const sorted = [...(fills||[])].sort((a, b) => (a.time||"").localeCompare(b.time||""));
  for (const f of sorted) {
    const sz = Number(f.size || 0);
    const px = Number(f.price || 0);
    if (sz <= 0 || px <= 0) continue;
    if (f.side === "LONG") {
      longLots.push({size: sz, price: px});
    } else if (f.side === "SHORT") {
      shortLots.push({size: sz, price: px});
    } else if (f.side === "CLOSE") {
      // Close reduces existing position (long first, then short)
      let remaining = sz;
      while (remaining > 0 && longLots.length > 0) {
        const lot = longLots[0];
        const take = Math.min(remaining, lot.size);
        lot.size -= take;
        remaining -= take;
        if (lot.size <= 1e-9) longLots.shift();
      }
      while (remaining > 0 && shortLots.length > 0) {
        const lot = shortLots[0];
        const take = Math.min(remaining, lot.size);
        lot.size -= take;
        remaining -= take;
        if (lot.size <= 1e-9) shortLots.shift();
      }
    }
  }
  const netLong = longLots.reduce((a, b) => a + b.size, 0);
  const netShort = shortLots.reduce((a, b) => a + b.size, 0);
  const longCost = longLots.reduce((a, b) => a + b.size * b.price, 0);
  const shortCost = shortLots.reduce((a, b) => a + b.size * b.price, 0);
  if (netLong > 0 && netShort === 0) {
    return {netSize: netLong, avgPrice: longCost / netLong, side: "LONG", totalCost: longCost};
  }
  if (netShort > 0 && netLong === 0) {
    return {netSize: netShort, avgPrice: shortCost / netShort, side: "SHORT", totalCost: shortCost};
  }
  if (netLong > 0 && netShort > 0) {
    // Hedged or both sides — show net direction
    const netSize = netLong - netShort;
    return {netSize: netSize, avgPrice: netSize > 0 ? longCost / netLong : shortCost / netShort,
            side: netSize > 0 ? "LONG" : "SHORT", totalCost: longCost + shortCost};
  }
  return {netSize: 0, avgPrice: 0, side: "FLAT", totalCost: 0};
}

// Unrealized P/L % = avg cost vs the CURRENT QUOTE from the L0 monitor
// (DATA.quotes). Never falls back to a scan's entry text — that is a plan level,
// not a price, and showing it as "latest" produced wrong P/L.
function unrealizedPL(pos, t) {
  if (pos.netSize === 0 || pos.avgPrice === 0) return null;
  const q = (DATA.quotes || {})[t.ticker];
  if (!q || !(q.price > 0)) return null;
  const curPrice = Number(q.price);
  const pct = pos.side === "LONG"
    ? (curPrice - pos.avgPrice) / pos.avgPrice * 100
    : (pos.avgPrice - curPrice) / pos.avgPrice * 100;
  return {pct, curPrice, quoteAt: q.quote_at || "", source: q.source || ""};
}

// "Stop 205 · 5.2% away · T1 245 · 13.3% away" against the locked card, from the current quote.
function distanceLine(active, pnl) {
  if (!pnl || !(pnl.curPrice > 0)) return "";
  const cur = pnl.curPrice;
  const stopN = parsePrice(active.stop), t1N = parsePrice(active.t1);
  const part = (label, lvl, warnBelow) => {
    if (!(lvl > 0)) return "";
    const pct = (lvl - cur) / cur * 100;
    const cls = warnBelow ? (pct > -3 ? "text-rose-700 font-semibold" : "text-slate-700") : "text-slate-700";
    return `<span class="${cls}">${label} ${lvl}<span class="text-slate-500"> · ${Math.abs(pct).toFixed(1)}% ${pct < 0 ? "below" : "above"}</span></span>`;
  };
  const parts = [part("Stop", stopN, true), part("T1", t1N, false)].filter(Boolean);
  return parts.length ? `<div class="text-xs mb-2 flex gap-4">${parts.join("")}</div>` : "";
}

function nextStep(t) {
  const s = tState(t.ticker);
  const fills = s.fills || [];
  const pos = computePosition(fills);
  const net = pos.side === "LONG" ? pos.netSize : (pos.side === "SHORT" ? -pos.netSize : 0);
  // Strategy A: when filled, monitor against ACTIVE (locked) card not latest.
  const active = s.active_card;

  if (!s.armed && fills.length === 0) {
    return "⚪ 未 armed, 無持倉. " + (t.verdict === "BUY" ? "考慮 Arm 等觸發 / 進場." :
                                       t.verdict === "HOLD" ? "Arm 後觀察條件式 trigger." :
                                       t.verdict === "SELL" ? "Arm 後等空單條件." : "等下次掃描");
  }
  if (s.armed && fills.length === 0) {
    if (t.verdict === "BUY") return "🟢 已 Arm. 觸發條件達到時, 按 trade card 多單建倉 (尺寸 " + (t.size||"見計劃") + ").";
    if (t.verdict === "HOLD") return "🟡 已 Arm. 等任一 trigger 觸發 (見下方). 觸發後選邊執行.";
    if (t.verdict === "SELL") return "🔴 已 Arm. 觸發後做空 (尺寸 " + (t.size||"見計劃") + ").";
    return "已 Arm.";
  }
  if (net > 0) {
    const useStop = (active && active.stop) || t.stop || "見計劃";
    const useT1 = (active && active.t1) || t.t1 || "";
    const useT2 = (active && active.t2) || t.t2 || "";
    const tag = active ? "鎖定條件 (active_card)" : "最新 scan";
    return "🟢 已建多倉 " + net.toFixed(2) + " 股 @ 均價 $" + pos.avgPrice.toFixed(2) + ". 監控 [" + tag + "] stop " + useStop + " / T1 " + useT1 + " / T2 " + useT2 + ". 達 T1 → 半止盈; 觸 stop → 全出.";
  }
  if (net < 0) {
    const useStop = (active && active.stop) || t.stop || "見計劃";
    return "🔴 已建空倉 " + Math.abs(net).toFixed(2) + " 股 @ 均價 $" + pos.avgPrice.toFixed(2) + ". 監控空單 stop " + useStop + ". 注意空頭 squeeze.";
  }
  return "⚖️ 進出已 net flat. 紀錄複盤 vs trade card.";
}

function tickerCard(sector, t) {
  const s = tState(t.ticker);
  const filled = (s.fills && s.fills.length > 0);
  const pos = computePosition(s.fills || []);
  const net = pos.side === "LONG" ? pos.netSize : (pos.side === "SHORT" ? -pos.netSize : 0);
  const pnl = unrealizedPL(pos, t);
  const armedClass = s.armed ? "armed " : "";
  const fillClass = net > 0 ? "filled-LONG " : net < 0 ? "filled-SHORT " : "";
  const verdictClass = "v-" + (t.verdict || "UNKNOWN");

  // Avg holding price banner (shown when net position exists)
  let avgBanner = "";
  if (pos.netSize > 0) {
    const qt = pnl && pnl.quoteAt ? new Date(pnl.quoteAt).toLocaleString("zh-TW", {timeZone: "Asia/Taipei", hour12: false, month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit"}) : "";
    const pnlHtml = pnl ? (
      (pnl.pct >= 0
        ? `<span class="text-green-700 font-semibold">+${pnl.pct.toFixed(2)}%</span>`
        : `<span class="text-rose-700 font-semibold">${pnl.pct.toFixed(2)}%</span>`)
      + ` <span class="text-slate-600">現價 $${pnl.curPrice.toFixed(2)}</span>`
      + ` <span class="text-slate-400" title="${pnl.source}">報價 ${qt}</span>`
    ) : '<span class="text-amber-700">— ⚠ current quote unavailable (L0 monitor 未涵蓋此檔)</span>';
    const sideColor = pos.side === "LONG" ? "bg-green-50 border-green-300 text-green-900" : "bg-rose-50 border-rose-300 text-rose-900";
    avgBanner = `
      <div class="mb-3 ${sideColor} border rounded p-2 text-xs flex flex-wrap items-center gap-3">
        <span class="font-bold">💼 持倉 ${pos.side}</span>
        <span><b>淨部位:</b> ${pos.netSize.toFixed(2)} 股</span>
        <span><b>平均成本:</b> $${pos.avgPrice.toFixed(2)}</span>
        <span><b>總成本:</b> $${pos.totalCost.toFixed(2)}</span>
        <span class="ml-auto"><b>未實現 P/L:</b> ${pnlHtml}</span>
      </div>`;
  }

  const catalysts = (DATA.catalysts[t.ticker] || []).slice(0, 5);
  const catHtml = catalysts.length === 0 ? '<em class="text-slate-500">無即將事件</em>' :
    '<ul class="text-xs">' + catalysts.map(c =>
      `<li><b>${c.date}</b> [<span class="text-blue-700">${c.category}</span>] ${escapeHtml(c.desc)}</li>`
    ).join('') + '</ul>';

  const fillsHtml = (s.fills||[]).map((f, i) => `
    <tr>
      <td>${f.time||""}</td>
      <td>${f.side||""}</td>
      <td>${f.size||""}</td>
      <td>${f.price||""}</td>
      <td><button onclick="removeFill('${t.ticker}', ${i})" class="text-rose-600 hover:underline">×</button></td>
    </tr>
  `).join('');

  const trigsHtml = (t.triggers||[]).map(x => `<li class="text-xs">${escapeHtml(x)}</li>`).join('');

  return `
  <div class="bg-white rounded-lg shadow-sm border border-slate-200 p-4 ${armedClass}${fillClass}">
    <div class="flex items-start gap-3 mb-2">
      <div class="${verdictClass} px-3 py-1 rounded text-lg font-bold min-w-[80px] text-center">${t.verdict}</div>
      <div class="flex-1">
        <div class="flex items-baseline gap-2">
          <span class="text-xl font-bold">${t.ticker}</span>
          <span class="text-xs text-slate-500">${t.modify||""} · scan ${t.scan_date}</span>
          <a href="${t.report_url}" target="_blank" class="ml-auto text-xs text-blue-700 hover:underline">完整報告 →</a>
        </div>
      </div>
      <label class="flex items-center gap-2 text-sm whitespace-nowrap">
        <input type="checkbox" ${s.armed ? "checked" : ""} onchange="toggleArmed('${t.ticker}')" class="w-5 h-5">
        <span>Armed</span>
      </label>
    </div>

    ${avgBanner}

    ${
      s.active_card ? `
      <div class="mb-3 bg-amber-50 border border-amber-300 rounded p-3">
        <div class="flex items-center gap-2 mb-2 flex-wrap">
          <span class="bg-amber-200 text-amber-900 px-2 py-0.5 text-xs font-bold rounded">🔒 Locked @ scan ${escapeHtml(s.active_card.scan_date)}</span>
          <span class="text-xs text-slate-600">vs latest scan ${escapeHtml(t.scan_date)}</span>
          ${(t.verdict && s.active_card.verdict && t.verdict !== s.active_card.verdict)
              ? `<span class="bg-rose-100 text-rose-800 px-2 py-0.5 text-xs font-bold rounded">⚠ verdict ${escapeHtml(s.active_card.verdict)} → ${escapeHtml(t.verdict)}</span>` : ""}
          <details class="ml-auto relative"><summary class="cursor-pointer text-xs text-slate-600 select-none">⋯ locked card</summary>
            <div class="absolute right-0 mt-1 bg-white border border-slate-200 rounded shadow-lg p-1 z-30 flex flex-col text-xs w-44">
              <button onclick='resnapFromDate("${t.ticker}", ${JSON.stringify(t).replace(/'/g,"&apos;")})' class="text-left px-2 py-1 hover:bg-slate-100 rounded">🔄 從進場日重抓</button>
              <button onclick='editActiveCard("${t.ticker}")' class="text-left px-2 py-1 hover:bg-slate-100 rounded">✏️ 編輯鎖定值</button>
              <button onclick='updateActiveCard("${t.ticker}", ${JSON.stringify(t).replace(/'/g,"&apos;")})' class="text-left px-2 py-1 hover:bg-slate-100 rounded">📊 用最新覆蓋</button>
              <div class="border-t my-1"></div>
              <button onclick='exitPosition("${t.ticker}")' class="text-left px-2 py-1 hover:bg-rose-50 text-rose-700 rounded">🚪 登記出場</button>
            </div></details>
        </div>
        ${distanceLine(s.active_card, pnl)}
        <table class="diff-table w-full text-xs bg-white border border-amber-200 rounded">
          <thead><tr class="text-slate-500"><th class="text-left"></th><th class="text-right">Locked</th><th class="text-right">Latest</th><th class="text-right">Δ</th></tr></thead>
          <tbody>
            ${["entry","stop","t1","t2"].map(f => `<tr><td class="font-semibold">${f.toUpperCase()}</td><td class="text-right font-mono">${escapeHtml(s.active_card[f]||"-")}</td><td class="text-right font-mono">${escapeHtml(t[f]||"-")}</td><td class="text-right">${drift(s.active_card[f], t[f], f)}</td></tr>`).join("")}
            <tr><td class="font-semibold">Verdict</td><td class="text-right">${escapeHtml(s.active_card.verdict||"-")}</td><td class="text-right">${escapeHtml(t.verdict||"-")}</td><td class="text-right">${(t.verdict && s.active_card.verdict && t.verdict !== s.active_card.verdict) ? '<span class="text-rose-700 font-semibold">⚠ changed</span>' : '<span class="text-slate-400">=</span>'}</td></tr>
            <tr><td class="font-semibold">Size</td><td class="text-right">${escapeHtml((s.active_card.size||"-").slice(0,28))}</td><td class="text-right">${escapeHtml((t.size||"-").slice(0,28))}</td><td></td></tr>
            <tr><td class="font-semibold">Horizon</td><td class="text-right">${escapeHtml((s.active_card.horizon||"-").slice(0,28))}</td><td class="text-right">${escapeHtml((t.horizon||"-").slice(0,28))}</td><td></td></tr>
          </tbody>
        </table>
      </div>
      ` : `
      <div class="grid grid-cols-2 lg:grid-cols-4 gap-2 text-xs mb-3">
        <div class="bg-slate-50 p-2 rounded"><b>Entry</b><br>${escapeHtml(t.entry||"-")}</div>
        <div class="bg-slate-50 p-2 rounded"><b>Stop</b><br>${escapeHtml(t.stop||"-")}</div>
        <div class="bg-slate-50 p-2 rounded"><b>T1</b><br>${escapeHtml(t.t1||"-")}</div>
        <div class="bg-slate-50 p-2 rounded"><b>T2</b><br>${escapeHtml(t.t2||"-")}</div>
      </div>
      `
    }

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-3 mb-3">
      <div>
        <details><summary class="font-semibold text-sm">🔔 Triggers (${(t.triggers||[]).length})</summary>
          <ul class="list-disc ml-5 mt-1">${trigsHtml}</ul>
          ${t.monitoring ? '<p class="text-xs mt-2"><b>監控:</b> '+escapeHtml(t.monitoring)+'</p>' : ''}
        </details>
      </div>
      <div>
        <details><summary class="font-semibold text-sm">📅 即將事件 (${catalysts.length})</summary>
          ${catHtml}
        </details>
      </div>
    </div>

    <div class="next-step mb-3">${nextStep(t)}</div>

    <details>
      <summary class="font-semibold text-sm">📝 下單紀錄 (${(s.fills||[]).length}) / 備註</summary>
      <table class="w-full mt-2 mb-2">
        <thead><tr><th>時間</th><th>方向</th><th>數量</th><th>價位</th><th></th></tr></thead>
        <tbody>
          ${fillsHtml || '<tr><td colspan="5" class="text-center text-slate-400">尚無紀錄</td></tr>'}
        </tbody>
      </table>
      <form onsubmit="event.preventDefault(); submitFill('${t.ticker}', this);" class="grid grid-cols-5 gap-2 mb-3">
        <input name="time"  type="date" value="${new Date().toISOString().slice(0,10)}" required>
        <select name="side"  required class="border border-slate-300 rounded px-2 py-1 text-sm">
          <option value="LONG">LONG</option>
          <option value="SHORT">SHORT</option>
          <option value="CLOSE">CLOSE</option>
        </select>
        <input name="size"  type="number" step="any" placeholder="數量" required>
        <input name="price" type="number" step="any" placeholder="價位" required>
        <button class="bg-blue-600 hover:bg-blue-700 text-white rounded text-sm">加入</button>
      </form>
      <textarea placeholder="備註 (本地端儲存)..." oninput="setNotes('${t.ticker}', this.value)">${escapeHtml(s.notes||"")}</textarea>
    </details>
  </div>
  `;
}

function escapeHtml(s) {
  return String(s == null ? "" : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

function submitFill(ticker, form) {
  const fd = new FormData(form);
  // Find the matching latest scan card for this ticker so addFill can snapshot it.
  let scanCard = null;
  for (const s of Object.values(DATA.sectors)) {
    const found = s.tickers.find(x => x.ticker === ticker);
    if (found) { scanCard = found; break; }
  }
  addFill(ticker, {
    time:  fd.get("time"),
    side:  fd.get("side"),
    size:  fd.get("size"),
    price: fd.get("price"),
  }, scanCard);
  form.reset();
  form.time.value = new Date().toISOString().slice(0,10);
}

function applyFilters(t) {
  const showBuy  = document.getElementById("f-buy").checked;
  const showHold = document.getElementById("f-hold").checked;
  const showSell = document.getElementById("f-sell").checked;
  const onlyArmed  = document.getElementById("f-armed").checked;
  const onlyFilled = document.getElementById("f-filled").checked;
  const search = (document.getElementById("f-search").value || "").toUpperCase();

  if (!showBuy  && t.verdict === "BUY") return false;
  if (!showHold && t.verdict === "HOLD") return false;
  if (!showSell && t.verdict === "SELL") return false;

  const s = tState(t.ticker);
  if (onlyArmed && !s.armed) return false;
  if (onlyFilled && (s.fills||[]).length === 0) return false;
  if (search && !t.ticker.includes(search)) return false;
  return true;
}

function render() {
  const root = document.getElementById("dashboard-root");
  let html = "";
  for (const sec of Object.keys(DATA.sectors)) {
    const s = DATA.sectors[sec];
    const visibleTickers = s.tickers.filter(applyFilters);
    if (visibleTickers.length === 0) continue;
    html += `
      <section id="sec-${sec}" class="bg-white rounded-lg shadow p-4">
        <div class="flex items-baseline justify-between mb-3 border-b pb-2">
          <div>
            <h2 class="text-xl font-bold">${escapeHtml(s.label)}${(DATA.no_peer_ranking||[]).includes(sec) ? ' <span class="text-xs font-normal text-purple-700">watchlist · 不排名</span>' : ''}</h2>
            <p class="text-xs text-slate-500">scan ${s.scan_date} · ${visibleTickers.length} / ${s.tickers.length} ticker 顯示${s.sector_meta && s.sector_meta.legacy_report ? ' · <span class="text-amber-700">report 來自舊 key ' + escapeHtml(s.sector_meta.legacy_key) + '（尚無本群 Phase 5）</span>' : ''}</p>
          </div>
          <a href="${s.report_url}" target="_blank" class="text-sm text-blue-700 hover:underline">族群完整報告 →</a>
        </div>
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-3">
          ${visibleTickers.map(t => tickerCard(sec, t)).join('')}
        </div>
      </section>
    `;
  }
  root.innerHTML = html || '<div class="bg-white p-6 rounded shadow text-center text-slate-500">無符合條件的 ticker</div>';
}

function exportLog() {
  const rows = [["ticker","sector","verdict","time","side","size","price","notes"]];
  for (const sec of Object.keys(DATA.sectors)) {
    for (const t of DATA.sectors[sec].tickers) {
      const s = STATE[t.ticker] || {};
      for (const f of (s.fills||[])) {
        rows.push([t.ticker, sec, t.verdict, f.time, f.side, f.size, f.price, (s.notes||"").replace(/[\n,]/g," ")]);
      }
    }
  }
  if (rows.length === 1) { alert("尚無交易紀錄"); return; }
  const csv = rows.map(r => r.map(x => `"${String(x||"").replace(/"/g,'""')}"`).join(",")).join("\n");
  const blob = new Blob([csv], {type:"text/csv;charset=utf-8;"});
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = "trade_log_" + new Date().toISOString().slice(0,10) + ".csv";
  link.click();
}

// Export the set of held tickers (net position > 0 OR active_card locked) so
// the backend can sync held_tickers.txt to what you actually hold. Browser
// JS can't write the repo file directly (file:// sandbox), so it downloads
// held_export.txt; save it to /Users/yht/Study/scans/ (canonical read point).
// sync_held.py — run manually or auto at daily_scan.sh startup — merges it.
function exportHeld() {
  const held = new Set();
  for (const sec of Object.keys(DATA.sectors)) {
    for (const t of DATA.sectors[sec].tickers) {
      const s = STATE[t.ticker] || {};
      const pos = computePosition(s.fills || []);
      // Net position only. A leftover active_card after CLOSE is not a holding —
      // exporting it would force full scans and pollute held-cohort analysis.
      if (pos.netSize > 0) held.add(t.ticker);
    }
  }
  const list = Array.from(held).sort();
  if (list.length === 0) { alert("尚無持倉 (需有 fill 淨部位)"); return; }
  const body = "# exported from dashboard " + new Date().toISOString().slice(0,10) +
               "\n# tickers with net position > 0\n" +
               list.join("\n") + "\n";
  const blob = new Blob([body], {type:"text/plain;charset=utf-8;"});
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = "held_export.txt";
  link.click();
  alert("已匯出 " + list.length + " 檔 (held_export.txt → ~/Downloads):\n" +
        list.join(", ") +
        "\n\n下次 daily_scan.sh 開頭會自動把它從 ~/Downloads 搬進 scans/ 並併進 held_tickers.txt。\n" +
        "要立即併: mv ~/Downloads/held_export.txt /Users/yht/Study/scans/ && python3 ~/.claude/tools/trading/sync_held.py");
}

document.getElementById("f-buy").onchange = render;
document.getElementById("f-hold").onchange = render;
document.getElementById("f-sell").onchange = render;
document.getElementById("f-armed").onchange = render;
document.getElementById("f-filled").onchange = render;
document.getElementById("f-search").oninput = render;

render();
</script>

</body>
</html>
"""


def _esc(s) -> str:
    return (str(s) if s is not None else "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# Tokens that are digits but never a price. Dates are the dangerous ones: when a
# scan hits PRICE_DATA_UNAVAILABLE the analyst correctly declines to quote levels
# and writes a conditional entry instead ("2026 年 9 月上旬 8 月月營收公布…"), and
# without this the first two numbers are the YEAR and the MONTH — 3017.TW and
# 6805.TW both derived an "entry price" of (2026+9)/2 = 1017.5 that way, then got
# reported as hallucinated prices. The analyst had done the right thing; the
# parser invented the number.
# Shared with monitor.py / validate.py — see levels.py. Kept under the old names
# so _first_nums (which the outcome cohort depends on) keeps its exact behaviour.
from levels import DECLINED_PHRASES as _DECLINED_PHRASES, MONEY_RE as _MONEY_RE  # noqa: E402
from levels import NON_PRICE_PATTERNS as _NON_PRICE_PATTERNS  # noqa: E402
import levels as _lv  # noqa: E402


def _first_nums(s, n=2):
    """First n numeric values in a string, skipping anything that is not a price.

    Returns [] when nothing price-like is left, which is the correct answer for a
    conditional/prose entry — callers treat a missing level as 價格待補, not as a
    bad price. Getting this wrong is not cosmetic: the old version averaged the
    year and month out of "2026 年 9 月上旬…" into an entry price of 1017.5, which
    then showed on the dashboard and got reported as a hallucinated price.
    """
    if not s:
        return []
    if any(ph in s for ph in _DECLINED_PHRASES):
        return []
    # Strip non-price units BEFORE looking for money, or "NT$16.4 億" reads as a
    # share price of 16.4 instead of a revenue figure.
    cleaned = s
    for pat in _NON_PRICE_PATTERNS:
        cleaned = re.sub(pat, " ", cleaned)
    money = [g for pair in _MONEY_RE.findall(cleaned) for g in pair if g]
    if money:
        return [float(x.replace(",", "")) for x in money][:n]
    return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", cleaned.replace(",", ""))][:n]


def derive_targets(entry, stop, rr):
    """Compute (entry_mid, stop_num, T1, T2) from entry range + stop + R:R(T2),
    rather than trusting the report's T1/T2 (often empty or an 'x' ratio).
    Long assumption: T = entry_mid + R:R * (entry_mid - stop). T1 at half R:R.
    Returns (entry_mid, stop_num, t1, t2) with None where not derivable."""
    en = _first_nums(entry, 2)
    sn = _first_nums(stop, 1)
    if not en or not sn:
        return (sum(en) / len(en) if en else None,
                sn[0] if sn else None, None, None)
    entry_mid = sum(en) / len(en)
    stop_num = sn[0]
    risk = entry_mid - stop_num
    if not rr or rr <= 0 or risk <= 0:
        return entry_mid, stop_num, None, None
    t2 = entry_mid + rr * risk
    t1 = entry_mid + (rr / 2) * risk
    return entry_mid, stop_num, round(t1, 2), round(t2, 2)


def render_top20_rows(top20: list) -> str:
    """Ordinal ranks only for rows whose score is not a fallback; LOW-quality rows
    sit below a separator with no number, so four identical 50s never read as #1–#4."""
    rows = []
    ranked = [t for t in top20 if t.get("score_tier") != "LOW"]
    low = [t for t in top20 if t.get("score_tier") == "LOW"]
    ordered = [(i, t) for i, t in enumerate(ranked, 1)] + [(None, t) for t in low]
    if low:
        ordered.insert(len(ranked), ("SEP", None))
    for i, t in ordered:
        if i == "SEP":
            rows.append('<tr><td colspan="17" class="bg-amber-50 text-amber-800 text-[11px] px-2 py-1">'
                        f'── Insufficient score quality — 不給名次（{len(low)} 檔:卡片無 R:R）──</td></tr>')
            continue
        v = t["verdict"]
        vcls = {"BUY": "bg-green-100 text-green-800", "HOLD": "bg-amber-100 text-amber-800",
                "SELL": "bg-rose-100 text-rose-800"}.get(v, "bg-slate-100 text-slate-700")
        phase_cell = ('<span class="bg-slate-200 text-slate-700 px-1.5 py-0.5 rounded text-[10px]">P1 only</span>'
                      if t["phase1_only"] else
                      '<span class="bg-blue-100 text-blue-800 px-1.5 py-0.5 rounded text-[10px]">Full</span>')
        rr1 = t.get("rr_t1")
        rr1_color = "text-green-700 font-semibold" if (rr1 or 0) >= 2.0 else "text-slate-700"
        rr1_disp = f"{rr1:.1f}x" if rr1 else "—"
        rr_color = "text-green-700 font-semibold" if (t["rr_t2"] or 0) >= 2.0 else "text-slate-700"
        rr_disp = (("≈" if t.get("rr_t2_derived") else "") + f"{t['rr_t2']:.1f}x") if t["rr_t2"] else "—"
        ready = t.get("trade_ready", "")
        ready_cls = {"ACTIONABLE": "bg-green-100 text-green-800", "NEEDS_REPRICE": "bg-amber-100 text-amber-800",
                     "DATA_STALE": "bg-slate-200 text-slate-700"}.get(ready, "bg-amber-50 text-amber-800")
        qp = t.get("quote_price")
        detail = (f'quote {"✓" if t.get("quote_status") == "LIVE" else t.get("quote_status", "—")}'
                  f'{(" " + format(qp, "g")) if qp else ""} · plan {t.get("plan_status", "—")}'
                  + (f' ({_esc(t["plan_reason"])})' if t.get("plan_reason") else ""))
        ready_cell = (f'<span class="{ready_cls} px-1.5 py-0.5 rounded text-[10px]" title="{detail}">'
                      f'{"✓ " if ready == "ACTIONABLE" else "⚠ "}{ready}</span>'
                      f'<div class="text-[9px] text-slate-500">{detail}</div>')
        quality_cell = ('<span class="text-[10px] text-amber-700">⚠ ' + _esc(" · ".join(t.get("score_quality", []))) + "</span>"
                        if t.get("score_quality") else '<span class="text-[10px] text-slate-400">ok</span>')
        conv_color = "text-green-700 font-semibold" if t["conviction"] >= 60 else "text-slate-700"
        grade = t.get("conv_grade")
        conv_disp = (f'<span class="text-[10px] text-slate-500" title="PM grade {grade}'
                     f'{" → " + str(t["conviction"]) + "% (mapped)" if t.get("conv_source") == "grade" else ""}">{grade}</span> '
                     if grade else "") + f'{t["conviction"]}%'
        rank_color = ("text-slate-400" if i is None else
                      "bg-yellow-100 text-yellow-900 font-bold" if i == 1 else
                      "bg-slate-100 text-slate-700 font-semibold" if i <= 3 else
                      "text-slate-600")
        rank_disp = "—" if i is None else str(i)
        # T1/T2: the card's own stated targets when it gives them; a value derived
        # from entry+stop+R:R only when the R:R was actually parsed (shown as ≈);
        # never a number built on a default ratio.
        emid, snum, _, _ = derive_targets(t.get("entry"), t.get("stop"), None)
        risk = (emid - snum) if None not in (emid, snum) and emid > snum else None
        ct1 = round(emid + rr1 * risk, 2) if (risk and rr1) else None                       # from stated R:R T1
        ct2 = round(emid + t["rr_t2"] * risk, 2) if (risk and t["rr_t2"] and not t.get("rr_t2_derived")) else None
        entry_disp = f"{emid:g}" if emid is not None else "—"
        stop_disp = f"{snum:g}" if snum is not None else "—"
        t1_disp = (f"{t['t1_stated']:g}" if t.get("t1_stated") else f"≈{ct1:g}" if ct1 is not None else "—")
        t2_disp = (f"{t['t2_stated']:g}" if t.get("t2_stated") else f"≈{ct2:g}" if ct2 is not None else "—")
        rows.append(f"""
          <tr class="hover:bg-slate-50">
            <td class="text-center {rank_color}">{rank_disp}</td>
            <td class="font-mono font-bold"><a href="#sec-{t['sector']}" class="text-blue-700 hover:underline">{_esc(t['ticker'])}</a></td>
            <td class="text-xs">{_esc(t['sector_label'])}</td>
            <td><span class="{vcls} px-2 py-0.5 rounded font-semibold">{_esc(v)}</span></td>
            <td class="text-right font-mono font-semibold">{t['score']:.1f}</td>
            <td>{ready_cell}</td>
            <td>{quality_cell}</td>
            <td class="text-right font-mono {conv_color}">{conv_disp}</td>
            <td class="text-right font-mono {rr1_color}">{rr1_disp}</td>
            <td class="text-right font-mono {rr_color}">{rr_disp}</td>
            <td>{phase_cell}</td>
            <td class="text-xs font-mono" title="{_esc(t['entry'])}">{entry_disp}</td>
            <td class="text-xs font-mono" title="{_esc(t['stop'])}">{stop_disp}</td>
            <td class="text-xs font-mono">{t1_disp}</td>
            <td class="text-xs font-mono">{t2_disp}</td>
            <td class="text-xs">{_esc(t['size'])[:25]}</td>
            <td class="text-xs text-slate-500">{_esc(t['scan_date'])}</td>
            <td><a href="{_esc(t['report_url'])}" target="_blank" class="text-blue-700 hover:underline text-xs">↗</a></td>
          </tr>""")
    return "\n".join(rows)


def render_serenity_panel() -> str:
    """🧘 Serenity panel from serenity/serenity.json (trackserenity.com feed of
    @aleabitoreddit). Shows his most-mentioned tickers with OUR latest verdict
    (agree/diverge), his newest posts, and the daily strategy summary if present.
    Zero-LLM at render time."""
    f = SCANS / "serenity" / "serenity.json"
    if not f.exists():
        return ""
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        return ""

    def sparkline(tl):
        """Inline SVG of his sentiment sequence (-1/0/1) over time. Larger dots +
        colour bands (top=多 綠, mid=中, bottom=空 紅) so the trend reads clearly."""
        if not tl:
            return "<span class='text-slate-300 text-xs'>—</span>"
        pad, h, gap = 6, 34, 16
        n = len(tl)
        w = pad * 2 + gap * max(1, n - 1)
        yv = {1: 8, 0: h / 2, -1: h - 8}
        xs = [pad + i * gap for i in range(n)]
        pts = " ".join(f"{x},{yv[v]:.0f}" for x, v in zip(xs, tl))
        last = tl[-1]
        lcol = "#16a34a" if last > 0 else "#dc2626" if last < 0 else "#9ca3af"
        dots = "".join(
            f"<circle cx='{x}' cy='{yv[v]:.0f}' r='3.5' "
            f"fill='{'#16a34a' if v>0 else '#dc2626' if v<0 else '#cbd5e1'}'/>"
            for x, v in zip(xs, tl))
        return (
            f"<svg width='{w}' height='{h}' viewBox='0 0 {w} {h}' style='vertical-align:middle'>"
            f"<line x1='0' y1='8' x2='{w}' y2='8' stroke='#dcfce7' stroke-width='1'/>"
            f"<line x1='0' y1='{h/2}' x2='{w}' y2='{h/2}' stroke='#e5e7eb' stroke-width='1' stroke-dasharray='2 2'/>"
            f"<line x1='0' y1='{h-8}' x2='{w}' y2='{h-8}' stroke='#fee2e2' stroke-width='1'/>"
            f"<polyline points='{pts}' fill='none' stroke='{lcol}' stroke-width='2'/>"
            f"{dots}</svg>")

    # LLM-judged stance timeline (accurate) — falls back to keyword if absent.
    llm_sent = {}
    sf = SCANS / "serenity" / "sentiment.json"
    if sf.exists():
        try:
            llm_sent = json.loads(sf.read_text(encoding="utf-8")).get("tickers", {})
        except Exception:
            llm_sent = {}

    def latest_badge(tl):
        if not tl:
            return "⚪中"
        return "🟢多" if tl[-1] > 0 else "🔴空" if tl[-1] < 0 else "⚪中"

    rows = []
    for t in d.get("tickers", [])[:16]:
        tk = t["ticker"]
        hist = collect_ticker_history(tk)
        ours = hist[sorted(hist)[-1]]["verdict"] if hist else "—"
        vcls = {"BUY": "v-BUY", "HOLD": "v-HOLD", "SELL": "v-SELL"}.get(ours, "")
        tag = "" if t["in_universe"] else "<span class='text-teal-400 text-[10px]'>★</span>"
        # prefer LLM stance timeline; fall back to keyword heuristic
        tl = llm_sent.get(tk) or t.get("sentiment", {}).get("timeline", [])
        pos = sum(1 for x in tl if x > 0); neg = sum(1 for x in tl if x < 0)
        counts = f"<span class='text-[10px] text-slate-400'>+{pos}/-{neg}</span>"
        rows.append(
            f"<tr><td class='tk'>{_esc(tk)} {tag}</td>"
            f"<td class='text-center'>{t['mentions']}</td>"
            f"<td class='text-center whitespace-nowrap'>{latest_badge(tl)} {counts}</td>"
            f"<td>{sparkline(tl)}</td>"
            f"<td class='text-center'><span class='{vcls} px-1 rounded'>{_esc(ours)}</span></td>"
            f"<td class='text-[10px] text-slate-500'>{_esc(t['last_seen'])}</td></tr>"
        )

    tweets = []
    for tw in d.get("tweets", [])[:8]:
        cts = " ".join(f"<span class='text-teal-600'>${_esc(c)}</span>" for c in tw.get("cashtags", []))
        rt = "🔁 " if tw.get("is_retweet") else ""
        tweets.append(
            f"<div class='border-b border-slate-200 py-1.5'>"
            f"<div class='text-[11px] text-slate-500'>{rt}{_esc(tw['time'])} · {cts} "
            f"<a href='{_esc(tw['url'])}' target='_blank' class='text-blue-600'>↗</a></div>"
            f"<div class='text-xs'>{_esc(tw['text'][:280])}</div></div>"
        )

    # daily strategy summary (task #11) — newest serenity/strategy_*.md
    strat = ""
    sdir = SCANS / "serenity"
    strat_files = sorted(sdir.glob("strategy_*.md")) if sdir.is_dir() else []
    if strat_files:
        txt = strat_files[-1].read_text(encoding="utf-8")
        try:
            import markdown as _md
            body = _md.markdown(txt, extensions=["tables", "nl2br"])
        except Exception:
            body = "<pre class='whitespace-pre-wrap'>" + _esc(txt) + "</pre>"
        strat = (
            f"<details open><summary class='font-semibold text-sm cursor-pointer'>"
            f"📝 今日策略摘要 ({strat_files[-1].stem.replace('strategy_','')})</summary>"
            f"<div class='ser-md text-xs mt-1'>{body}</div></details>")

    picks = " ".join(f"<span class='bg-teal-100 text-teal-800 px-1.5 py-0.5 rounded text-xs'>{_esc(p)}</span>"
                     for p in d.get("new_picks", []))
    return (
        '<section id="serenity" class="bg-white rounded-lg shadow p-4 border-l-4 border-purple-300">'
        '<div class="flex items-baseline justify-between mb-2 border-b pb-2">'
        '<h2 class="text-xl font-bold">🧘 Serenity <span class="text-xs font-normal text-purple-700">dynamic signal source · 不做同業排名</span> '
        f'<span class="text-xs font-normal text-slate-500">{_esc(d.get("account",""))}</span></h2>'
        f'<span class="text-xs text-slate-400">feed {_esc(d.get("source_updated_at",""))} · '
        '<a class="text-blue-600" href="https://x.com/aleabitoreddit" target="_blank">X ↗</a></span></div>'
        f'<div class="mb-2 text-xs"><b>新 picks (掃描中):</b> {picks or "—"}</div>'
        '<div class="grid grid-cols-1 lg:grid-cols-2 gap-4">'
        '<div><table class="w-full text-sm"><tr class="text-slate-500 text-xs">'
        '<th class="text-left">Ticker</th><th>提及</th><th>他態度</th><th>趨勢</th><th>我方 verdict</th><th class="text-left">最近</th></tr>'
        + "".join(rows) + "</table></div>"
        '<div><div class="font-semibold text-sm mb-1">最新貼文</div>'
        + "".join(tweets) + "</div></div>"
        + (f'<div class="mt-3 border-t pt-2">{strat}</div>' if strat else "")
        + "</section>"
    )


def render_serenity_summary() -> str:
    """Overview card: only what changed — new picks, and tickers where his stance
    and our verdict disagree. The full feed lives under Watchlists."""
    f = SCANS / "serenity" / "serenity.json"
    if not f.exists():
        return ""
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        return ""
    llm_sent = {}
    sf = SCANS / "serenity" / "sentiment.json"
    if sf.exists():
        try:
            llm_sent = json.loads(sf.read_text(encoding="utf-8")).get("tickers", {})
        except Exception:
            pass
    new = set(d.get("new_picks", []))
    try:
        feed_dt = datetime.fromisoformat(str(d.get("source_updated_at", ""))[:19])
        age = (datetime.now() - feed_dt).days
    except ValueError:
        age = None
    fresh = ("NEW" if age is not None and age <= 1 else "RECENT" if age is not None and age <= 3 else "STALE")
    rows = []
    for t in d.get("tickers", [])[:20]:
        tk = t["ticker"]
        tl = llm_sent.get(tk) or t.get("sentiment", {}).get("timeline", [])
        stance = "bullish" if tl and tl[-1] > 0 else "bearish" if tl and tl[-1] < 0 else "neutral"
        hist = collect_ticker_history(tk)
        ours = hist[sorted(hist)[-1]]["verdict"] if hist else "—"
        grp = _u.primary_group(tk)
        flag = ""
        if tk in new:
            flag = (f"<span class='bg-purple-100 text-purple-800 px-1.5 rounded text-[10px] font-bold'>{fresh}</span>"
                    if fresh != "STALE" else
                    "<span class='bg-slate-200 text-slate-700 px-1.5 rounded text-[10px] font-bold'>CACHED</span>")
        elif (stance == "bullish" and ours == "SELL") or (stance == "bearish" and ours == "BUY"):
            flag = f"<span class='bg-rose-100 text-rose-800 px-1.5 rounded text-[10px] font-bold'>⚠ my verdict {_esc(ours)}</span>"
        if flag:
            rows.append(f"<tr><td class='font-mono font-semibold'>{_esc(tk)}</td><td>{flag}</td>"
                        f"<td class='text-slate-600'>{stance}</td><td class='text-slate-500'>{_esc(grp or 'watchlist')}</td></tr>")
        if len(rows) >= 4:
            break
    body = ("<table class='w-full text-xs'>" + "".join(rows) + "</table>") if rows else \
        "<p class='text-xs text-slate-500'>no new or diverging signals</p>"
    return (
        '<section class="bg-white rounded-lg shadow p-4 border-l-4 border-purple-300">'
        '<div class="flex items-baseline justify-between mb-2">'
        '<h2 class="text-sm font-bold">🧘 Serenity Watchlist '
        + ('<span class="bg-amber-100 text-amber-800 px-1.5 rounded text-[10px] font-bold">⚠ STALE · feed '
           f'{age}d old</span> ' if fresh == "STALE" else "")
        + '<span class="text-xs font-normal text-slate-500">'
        f'{len(new)} {"cached" if fresh == "STALE" else "new"} picks · feed {_esc(str(d.get("source_updated_at",""))[:16])}</span></h2>'
        '<a href="#serenity" class="text-xs text-blue-700 hover:underline">Open watchlist →</a></div>'
        + body + '</section>')


def render_status_banner() -> str:
    """Top status strip: 各排程最近成功/失敗. Derives from git history (scan/
    backfill/monitor/正2 commits) + today's sector completion + pending +
    validation. Lets the user see at a glance which schedule ran/failed."""
    import subprocess
    from datetime import date as _date

    def git(*a):
        try:
            return subprocess.run(["git", "-C", str(SCANS), *a],
                                  capture_output=True, text=True, timeout=15).stdout
        except Exception:
            return ""

    # For each schedule type, find its most-recent commit by --grep — robust
    # regardless of how deep it is (a window-based scan gets flooded by the
    # per-phase + per-sector dashboard-rebuild commits and misses the wrapper
    # commits). Needs full history: CI checkouts must use fetch-depth: 0.
    # Routine activity is read from ARTIFACTS, not commit subjects: the cloud
    # routines' "scan …"/"backfill …" commits reach main through a merge
    # workflow that keeps only "merge routine scan data", so a --grep on main
    # stopped at 2026-08-21 while scans were still happening.
    TYPES = [("🌙 nightly routine", None), ("📁 latest scan data", None),
             ("📊 L0 monitor", r"^L0 monitor"), ("⚖️ 正2 盤中", r"^正2 intraday")]
    last_of = {}   # label -> (iso_time, detail)
    for label, pat in TYPES:
        if not pat:
            continue
        out = git("log", "-1", "-i", "-E", "--grep=" + pat, "--pretty=format:%cI|%s")
        if "|" in out:
            ts, subj = out.split("|", 1)
            last_of[label] = (ts.strip(), subj.strip())
    # nightly: it writes serenity/strategy_<date>.md as its very first step, even
    # when the price-feed gate then stops the scan — so that file's date is the
    # last night the routine ran at all.
    sdir0 = SCANS / "serenity"
    strat = sorted(sdir0.glob("strategy_*.md")) if sdir0.is_dir() else []
    if strat:
        d0 = strat[-1].stem.replace("strategy_", "")
        last_of["🌙 nightly routine"] = (d0 + "T00:00:00+08:00", f"digest {d0}")
    # scans: newest daily/<date>/<sector>/sector_report.md and which sectors it covered
    scan_dates = sorted(d for d in _date_dirs() if any(p.is_file() for p in d.glob("*/sector_report.md")))
    if scan_dates:
        dd = scan_dates[-1]
        secs = " ".join(sorted(p.parent.name for p in dd.glob("*/sector_report.md")))
        last_of["📁 latest scan data"] = (dd.name + "T00:00:00+08:00", secs)

    # today's scan — per-sector done/missing (weekday sectors)
    DAY = _u.SCHEDULE
    WK = ["", "一", "二", "三", "四", "五", "六", "日"]
    today = _date.today()
    dow = today.isoweekday()
    exp = DAY.get(dow, [])
    done_secs = [s for s in exp if (DAILY / today.isoformat() / s / "sector_report.md").exists()]
    miss_secs = [s for s in exp if s not in done_secs]

    # pending + validation + freshness (L0 / Serenity digest)
    pend = []
    pf = SCANS / "pending.txt"
    if pf.exists():
        pend = [l.split("#", 1)[0].strip() for l in pf.read_text(encoding="utf-8").splitlines()
                if l.split("#", 1)[0].strip()]
    verr = 0
    vpp = 0   # price_pending: 掃描時無報價、待重掃補值 (not a defect)
    vf = SCANS / "validation.json"
    if vf.exists():
        try:
            _vj = json.loads(vf.read_text(encoding="utf-8"))
            verr = _vj.get("errors", 0)
            vpp = _vj.get("price_pending", 0)
        except Exception:
            pass
    l0 = ""
    af = SCANS / "alerts.json"
    if af.exists():
        try:
            l0 = json.loads(af.read_text(encoding="utf-8")).get("generated_at", "")
        except Exception:
            pass
    sdir = SCANS / "serenity"
    sfiles = sorted(sdir.glob("strategy_*.md")) if sdir.is_dir() else []
    ser_date = sfiles[-1].stem.replace("strategy_", "") if sfiles else ""
    ser_stale = bool(ser_date) and ser_date < (today.isoformat())

    def short(ts):
        return _esc(_tpe(ts)) if ts else "—"

    def chip(text, kind):
        c = {"ok": "bg-emerald-100 text-emerald-800 border-emerald-200",
             "warn": "bg-amber-100 text-amber-800 border-amber-200",
             "err": "bg-rose-100 text-rose-800 border-rose-200",
             "info": "bg-slate-100 text-slate-600 border-slate-200"}[kind]
        return f"<span class='{c} border px-2 py-0.5 rounded'>{text}</span>"

    # today scan chip — explicit sector names
    if not exp:
        scan_chip = ""
    elif not miss_secs:
        scan_chip = chip(f"✅ 今日(週{WK[dow]}) scan 全完: {_esc(' '.join(done_secs))}", "ok")
    else:
        parts = []
        if done_secs:
            parts.append("已完成 " + _esc(' '.join(done_secs)))
        parts.append("待跑 " + _esc(' '.join(miss_secs)))
        scan_chip = chip(f"⏳ 今日(週{WK[dow]}) scan · " + " · ".join(parts), "warn")

    last_data = last_of.get("📁 latest scan data", ("", ""))
    time_chip = chip(f"🌙 nightly {last_of.get('🌙 nightly routine', ('', ''))[1] or '—'} · "
                     f"📁 data {last_data[0][:10] or '—'} {_esc(last_data[1])[:40]}", "info")
    # cloud price-feed gate: today's sectors all queued in pending and none reported
    gate_chip = (chip("⛔ cloud price feed down — today's sectors queued, not scanned", "err")
                 if exp and not done_secs and all(x in pend for x in exp) else "")

    pend_chip = (chip(f"⚠️ pending {len(pend)}: {_esc(' '.join(pend[:8]))}", "err")
                 if pend else chip("pending 0", "ok"))
    val_chip = chip(f"❌ 驗證 {verr} 錯", "err") if verr else chip("✅ 驗證通過", "ok")
    pp_chip = chip(f"💲 待補 {vpp}（掃描時無報價，待重掃）", "warn") if vpp else ""
    l0_chip = chip(f"📊 L0 {short(l0)}", "info")
    ser_chip = (chip(f"🧘 摘要 {ser_date} (過期!)", "warn") if ser_stale
                else chip(f"🧘 摘要 {ser_date}", "info") if ser_date else "")

    hist = "".join(
        f"<tr><td class='pr-3 whitespace-nowrap font-medium'>{label}</td>"
        f"<td class='pr-3 text-slate-500 whitespace-nowrap'>{short(last_of[label][0])}</td>"
        f"<td class='text-slate-600'>{_esc(last_of[label][1])[:64]}</td></tr>"
        for label, _pat in TYPES if label in last_of)

    healthy = not verr and not miss_secs and not ser_stale
    summary = (chip("Pipeline ✅ healthy", "ok") if healthy else chip("Pipeline ⚠ attention", "warn")) \
        + (chip(f"Scan ✅ today {len(done_secs)}/{len(exp)}", "ok") if exp and not miss_secs
           else chip(f"Scan ⏳ {len(done_secs)}/{len(exp)}", "warn") if exp else "") \
        + (chip(f"Pending ⚠ {len(pend)}", "warn") if pend else chip("Pending 0", "ok")) \
        + (chip(f"Price gaps ⚠ {vpp}", "warn") if vpp else "") \
        + (chip(f"驗證 ❌ {verr}", "err") if verr else "")
    return (
        '<section id="system-status" class="bg-white border border-slate-200 rounded-lg shadow-sm p-2">'
        '<details><summary class="cursor-pointer flex flex-wrap items-center gap-2 text-xs select-none">'
        '<span class="font-bold text-slate-700">🛠 System</span>' + summary +
        '<span class="ml-auto text-slate-400">details ▾</span></summary>'
        '<div class="flex flex-wrap items-center gap-2 text-xs mt-2 pt-2 border-t">'
        f'{scan_chip}{gate_chip}{time_chip}{pend_chip}{val_chip}{pp_chip}{l0_chip}{ser_chip}</div>'
        f'<table class="text-[11px] mt-2 text-slate-600">{hist}</table></details></section>'
    )


def render_validation_banner() -> str:
    """Red banner if validation.json has ERROR-level issues (missing Top-20
    levels or hallucinated prices). Empty when clean."""
    f = SCANS / "validation.json"
    if not f.exists():
        return ""
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        return ""
    errs = [i for i in d.get("issues", []) if i.get("level") == "ERROR"]
    if not errs:
        return ""
    items = "".join(
        f"<li><b>{_esc(i['ticker'])}</b>: {_esc(i['msg'])}</li>" for i in errs[:12])
    return (
        '<section class="bg-rose-50 border border-rose-300 rounded-lg p-3">'
        f'<div class="font-bold text-rose-800 text-sm">⚠️ 驗證錯誤 {len(errs)} 項 '
        '<span class="font-normal text-xs text-rose-600">(Top-20 價位缺失 / 疑似幻想價 — 勿直接採用)</span></div>'
        f'<ul class="text-xs text-rose-700 list-disc ml-5 mt-1">{items}</ul></section>'
    )


def render_leverage_panel() -> str:
    """正2 (00631L) Beta 調整規則面板 — reads alerts.json['leverage']. Shows
    0050 drawdown from peak, prior high/low, distance to the 28% deploy trigger,
    and the current Beta action."""
    f = SCANS / "alerts.json"
    if not f.exists():
        return ""
    try:
        lv = json.loads(f.read_text(encoding="utf-8")).get("leverage")
    except Exception:
        lv = None
    if not lv:
        return ""
    if lv.get("signal") == "DATA_UNAVAILABLE" or lv.get("price") in (None, 0) or lv.get("drawdown_pct") is None:
        return ('<section id="leverage" class="bg-slate-100 border border-slate-300 rounded-lg shadow-sm p-3">'
                '<div class="flex flex-wrap items-center gap-3 text-xs">'
                '<span class="font-bold text-sm">⚖️ Portfolio Overlay</span>'
                f'<span>{_esc(lv.get("etf", "00631L"))} · Beta 1</span>'
                f'<span class="text-amber-700 font-semibold">⚠ {_esc(lv.get("underlying", "0050"))} quote unavailable</span>'
                '<span>Drawdown —</span><span class="text-slate-500">Action paused until quote recovers</span>'
                '</div></section>')
    urg = lv.get("urgency", 3)
    bg = {0: "bg-rose-100 border-rose-300", 1: "bg-green-100 border-green-300",
          3: "bg-slate-100 border-slate-300"}.get(urg, "bg-slate-100 border-slate-300")
    dd = lv.get("drawdown_pct", 0)
    ddcol = "text-rose-700" if dd <= -10 else "text-slate-700"
    cell = ("<div class='bg-white/70 rounded p-2'><div class='text-[10px] text-slate-500'>{k}</div>"
            "<div class='font-bold text-sm'>{v}</div></div>")
    grid = "".join([
        cell.format(k="現價 " + _esc(lv["underlying"]), v=lv["price"]),
        cell.format(k=f"前高 ({_esc(lv['peak_date'])})", v=lv["peak"]),
        cell.format(k=f"前高後最低 ({_esc(lv['trough_date'])})", v=lv["trough"]),
        f"<div class='bg-white/70 rounded p-2'><div class='text-[10px] text-slate-500'>現回撤</div>"
        f"<div class='font-bold text-sm {ddcol}'>{dd:.1f}%</div></div>",
        cell.format(k="最深回撤", v=f"{lv['max_drawdown_pct']:.1f}%"),
        cell.format(k=_esc(lv["etf"]),
                    v=(f"${lv['etf_price']:.2f}" if lv.get("etf_price") else "—")),
    ])
    # threshold ladder — crossed 紅實心✓ / next 琥珀高亮 / pending 灰空心
    chips = []
    for step in lv.get("ladder", []):
        pct = step["pct"]; crossed = step["crossed"]
        is_next = (lv.get("next_trigger") == pct)
        cls = ("bg-rose-600 text-white" if crossed else
               "bg-amber-200 text-amber-900 ring-2 ring-amber-400" if is_next else
               "bg-white text-slate-400 border border-slate-300")
        chips.append(f"<span class='{cls} px-2 py-0.5 rounded text-xs font-semibold'>"
                     f"-{pct:.0f}%{'✓' if crossed else ''}</span>")
    gapline = (f"　下一觸發 <b>-{lv['next_trigger']:.0f}%</b>，還差 <b>{lv['gap_pp']:.1f}pp</b>"
               if lv.get("next_trigger") is not None else "　已達最深門檻")
    ladder_html = (
        "<div class='flex flex-wrap items-center gap-1.5 mt-2'>"
        "<span class='text-[11px] text-slate-500 mr-1'>回撤門檻階梯:</span>"
        + "".join(chips) + f"<span class='text-[11px] text-slate-600'>{gapline}</span></div>")
    nxt = (f"下一觸發 <b>-{lv['next_trigger']:.0f}%</b> ({lv['gap_pp']:.1f}pp away)"
           if lv.get("next_trigger") is not None else "已達最深門檻")
    return (
        f'<section id="leverage" class="{bg} border rounded-lg shadow-sm p-3">'
        '<details><summary class="cursor-pointer select-none">'
        '<div class="flex flex-wrap items-center gap-3 text-xs">'
        '<span class="font-bold text-sm">⚖️ Portfolio Overlay</span>'
        f'<span>00631L · <b>{_esc(lv["action"])[:40]}</b></span>'
        f'<span>0050 回撤 <b class="{ddcol}">{dd:.1f}%</b></span>'
        f'<span>{nxt}</span>'
        '<span class="ml-auto text-slate-400">ladder ▾</span></div></summary>'
        f'<div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-2 mt-3">{grid}</div>'
        f'{ladder_html}'
        '<div class="text-[11px] text-slate-500 mt-2">規則：平常 Beta 1 (≈50% 00631L + 50% 現金) · '
        '0050 回撤越深越加碼 00631L (Beta→2) · 回前高 → 回 Beta 1 重建現金。'
        '工具/回測規則，非投資建議。</div></details></section>'
    )


def render_dca_panel() -> str:
    """📆 ETF 定投面板 — reads alerts.json['dca'] (monitor.py dca_rule, daily via
    Actions). Three blocks: TQQQ 濾網 進/出場價, 每月定投拆分 (per $1,000),
    加碼階梯 (QQQ drawdown from its 2-year high, per $1,000 and vs the BOXX reserve)."""
    f = SCANS / "alerts.json"
    if not f.exists():
        return ""
    try:
        d = json.loads(f.read_text(encoding="utf-8")).get("dca")
    except Exception:
        d = None
    if not d:
        return ""
    urg = d.get("urgency", 3)
    bg = {0: "bg-rose-50 border-rose-300", 1: "bg-green-50 border-green-300",
          2: "bg-amber-100 border-amber-300"}.get(urg, "bg-slate-100 border-slate-300")
    cell = ("<div class='bg-white/70 rounded p-2'><div class='text-[10px] text-slate-500'>{k}</div>"
            "<div class='font-bold text-sm'>{v}</div></div>")
    above_attr = "1" if (d.get("sleeve") or {}).get("hold") else "0"
    head = (f'<section id="dca" class="{bg} border rounded-lg shadow-sm p-3" data-above="{above_attr}"><details><summary class="cursor-pointer select-none">'
            '<div class="flex flex-wrap items-center gap-3 text-xs"><span class="font-bold text-sm">📆 ETF 定投 / 加碼 / TQQQ</span>'
            f'<span><b>{_esc(d["action"])}</b></span><span id="dca-cta-head" class="font-bold"></span>'
            '<span class="ml-auto text-slate-400">details ▾</span></div></summary>')
    if not d.get("sleeve"):
        return head + f'<div class="text-xs text-amber-700 mt-2">{_esc(d.get("error", "no data"))}</div></details></section>'
    sl, bo = d["sleeve"], d["boost"]
    lead = d["tickers"][0]
    # A. TQQQ sleeve
    hold = sl["hold"]
    a_state = ("<span class='bg-green-100 text-green-800 px-1.5 rounded font-bold'>濾網：持有區</span>" if hold
               else "<span class='bg-rose-100 text-rose-800 px-1.5 rounded font-bold'>濾網：出場區</span>")
    a = (f"<div class='mt-3 text-xs'><div class='font-bold mb-1 flex flex-wrap items-center gap-2'>A. TQQQ 濾網（QQQ 200 日線）　{a_state}"
         f"<span class='text-slate-500 font-normal'>{sl['days']} 天，自 {_esc(sl['since'])}</span>"
         "<label class='font-normal ml-auto'>我目前 <select id='dca-pos' class='border rounded px-1 py-0.5 text-xs'>"
         "<option value='flat'>空手</option><option value='held'>持有 TQQQ</option><option value='na'>尚未開通槓桿資格</option></select></label></div>"
         "<div id='dca-cta' class='rounded px-2 py-1.5 mb-2 text-sm font-bold'></div>"
         "<div class='grid grid-cols-2 md:grid-cols-5 gap-2'>"
         + cell.format(k="QQQ 收盤", v=f"{lead['close']:g}")
         + cell.format(k="QQQ MA200", v=f"{sl['exit_below']:g}")
         + cell.format(k="緩衝", v=f"{sl['buffer_pct']:+.1f}%")
         + cell.format(k="出場線（收盤跌破 → 隔日賣）", v=f"{sl['exit_below']:g}")
         + cell.format(k="TQQQ", v=(f"${sl['tqqq_price']:.2f}" if sl.get("tqqq_price") else "—"))
         + "</div></div>")
    cta_js = """<script>(function(){
  var sec=document.getElementById('dca'); if(!sec) return;
  var above=sec.getAttribute('data-above')==='1', sel=document.getElementById('dca-pos'),
      cta=document.getElementById('dca-cta'), head=document.getElementById('dca-cta-head');
  var ma=%s, px=%s;
  function paint(){
    var held=sel.value==='held', msg, cls;
    if(sel.value==='na'){ msg=(above?'⏸ 等資格開通 · 濾網目前在線上（QQQ '+px+' > MA200 '+ma+'）· 衛星金先存 BOXX，開通當天若仍在線上就一次買進累積額':'⏸ 等資格開通 · 濾網目前在線下（QQQ '+px+' < MA200 '+ma+'）· 衛星金存 BOXX，開通後等站回再進'); cls='bg-slate-200 text-slate-700'; }
    else if(above && !held){ msg='🟢 進場訊號：QQQ '+px+' 在 MA200 '+ma+' 之上 → 隔日買 TQQQ（停損紀律 = 收盤跌破 '+ma+' 隔日出場）'; cls='bg-green-200 text-green-900'; }
    else if(above && held){ msg='✅ 持有 TQQQ：出場線 '+ma+'（收盤跌破 → 隔日賣）'; cls='bg-green-100 text-green-800'; }
    else if(!above && held){ msg='🔴 出場訊號：QQQ '+px+' 收在 MA200 '+ma+' 之下 → 隔日賣 TQQQ 換 BIL/BOXX'; cls='bg-rose-200 text-rose-900'; }
    else { msg='⏸ 空手等待：QQQ 收盤站回 '+ma+' 之上才進場'; cls='bg-slate-200 text-slate-700'; }
    cta.className='rounded px-2 py-1.5 mb-2 text-sm font-bold '+cls; cta.textContent=msg;
    head.textContent=' · '+msg.split('：')[0]; head.className='font-bold '+(cls.indexOf('rose')>=0?'text-rose-700':cls.indexOf('green-200')>=0?'text-green-800':'text-slate-600');
  }
  try{ sel.value=localStorage.getItem('dca_tqqq_pos')||'flat'; }catch(e){}
  sel.addEventListener('change',function(){ try{localStorage.setItem('dca_tqqq_pos',sel.value);}catch(e){} paint(); });
  paint();
})();</script>""" % (sl["exit_below"], lead["close"])
    # B. monthly core split
    chips = " · ".join(f"<b>{_esc(x['ticker'])}</b> ${x['per_1000']:,.0f}" for x in d.get("plan", []))
    plan_str = ",".join(f"{x['ticker']}:{x['per_1000']:.0f}" for x in d.get("plan", []))
    b = (f"<div class='mt-3 text-xs'><div class='font-bold mb-1 flex flex-wrap items-center gap-2'>B. 定投（每 $1,000）　<span id='dca-plan-chips' class='font-normal'>{chips}</span>"
         f"<label class='ml-auto font-normal'>拆分 <input id='dca-plan' class='border rounded px-1 py-0.5 w-72 font-mono' value='{plan_str}' title='標的:每千金額，逗號分隔；總和 1000'></label></div>"
         "<div class='text-slate-600'>每月 3 / 13 / 23 / 29 日各扣 $1,000 = 這份拆分剛好一次，一個月 $4,000。"
         "固定扣、不看行情、不停扣。券商定期定額沒有的標的（如豐存股無 VGT）就換：XLK ≈ VGT（15 年 CAGR 20.9% vs 21.0%）；都沒有就併入 QQQM。</div>"
         "<div class='text-slate-600 mt-1'><b>TQQQ 衛星金額</b>：每 $1,000 現金流撥 <b>$130</b>（≈13%，含 $4,000 定投 + $1,000 加碼金的 $5,000/月 → 每月 $650）。"
         "濾網在線上 → 當期的 $130 買 TQQQ；線下 → 存 BOXX，站回時一次投入累積額。TQQQ 市值 > 總資產 15% 時當季停買並平回核心。</div></div>")
    if bo.get("next_pct") is not None:
        c_now = (f"現在距高點 <b>{bo['drawdown_pct']:+.1f}%</b>，還沒到首檔 −{bo['next_pct']:.0f}%（QQQ ≤ {bo['next_level']:g}，還差 {bo['gap_pp']:.1f}pp）→ "
                 f"<b>本期加碼 $0，加碼金繼續存</b>" if not bo["deployable_share"] else
                 f"現在距高點 <b>{bo['drawdown_pct']:+.1f}%</b>，已跨到 −{[x for x in bo['ladder'] if x['crossed']][-1]['pct']:.0f}% → "
                 f"<b>累計可投 {bo['deployable_share']:.0f}% 的加碼金</b>；下一檔 −{bo['next_pct']:.0f}%（QQQ ≤ {bo['next_level']:g}，還差 {bo['gap_pp']:.1f}pp）")
    else:
        c_now = f"現在距高點 <b>{bo['drawdown_pct']:+.1f}%</b>，三檔全跨 → <b>加碼金 100% 可投</b>"
    lad = []
    for st in bo["ladder"]:
        is_next = bo.get("next_pct") == st["pct"]
        cls = ("bg-amber-500 text-white" if st["crossed"] else
               "bg-amber-100 text-amber-900 ring-2 ring-amber-400" if is_next else "bg-white text-slate-500 border border-slate-300")
        lad.append(f"<tr class='{cls}'><td class='px-2 py-0.5 font-semibold'>−{st['pct']:.0f}%{' ✓' if st['crossed'] else ''}</td>"
                   f"<td class='px-2 text-right font-mono'>{st['qqq_level']:g}</td><td class='px-2 text-right'>{st['share']:.0f}%</td>"
                   f"<td class='px-2 text-right font-mono'>${st['per_1000']:.0f}</td>"
                   f"<td class='px-2 text-right font-mono dca-tier-amt' data-share='{st['share']}'>${st['reserve_amt']:,.0f}</td></tr>")
    reset = "<span class='text-green-700 ml-2'>已回高點 1% 內 → 階梯重置，加碼金重新累積</span>" if bo.get("reset") else ""
    c = (f"<div class='mt-3 text-xs'><div class='font-bold mb-1'>C. 加碼階梯（觸發參考：QQQ 距 2 年高點 {bo['high']:g}，{_esc(bo['high_date'])}）</div>"
         f"<div class='mb-1'>{c_now}{reset}</div>"
         "<table class='text-xs'><thead><tr class='text-slate-500'><th class='px-2 text-left'>門檻</th><th class='px-2 text-right'>QQQ 觸發價</th>"
         "<th class='px-2 text-right'>投存量的</th><th class='px-2 text-right'>每 $1,000 存量</th><th class='px-2 text-right'>以目前存量 <span id='dca-reserve-now'></span></th></tr></thead>"
         + "".join(lad) + "</table>"
         "<div class='text-[11px] text-slate-500 mt-1'>加碼金每月 +$1,000 存 BOXX；跨一檔就把那檔的金額按 B 的四檔比例買進（不是只買 QQQ）。每檔的 % 以「這一輪開始時的存量」為基數（= 現在餘額 + 高點後已投），三檔合計剛好 100%。回到高點 1% 內重置：E 的「高點後已投」歸零。"
         "「以目前存量」= E 的 BOXX 存量欄位。</div></div>")
    # E. positions (localStorage) — the user edits shares + total cost (fees included) directly
    closes = json.dumps(d.get("closes", {}))
    e = ("<div class='mt-3 text-xs' id='dca-pos-block'><div class='font-bold mb-1 flex flex-wrap items-center gap-2'>E. 庫存與現金（直接改股數／總成本，含手續費；存在瀏覽器）"
         "<span class='ml-auto'><button id='dp-add' class='border rounded px-2 py-0.5'>＋標的</button> <button id='dp-export' class='border rounded px-2 py-0.5'>匯出</button> <button id='dp-import' class='border rounded px-2 py-0.5'>匯入</button></span></div>"
         "<table class='w-full text-xs' id='dp-table'></table>"
         "<div class='flex flex-wrap items-end gap-3 mt-2'>"
         "<label>BOXX 存量 $<br><input id='dp-boxx' type='number' step='0.01' class='border rounded px-1 py-0.5 w-28'></label>"
         "<label>高點後已投加碼 $<br><input id='dp-boost' type='number' step='0.01' class='border rounded px-1 py-0.5 w-28' title='QQQ 這次高點（C 的日期）之後已經投出去的加碼金；回高點重置時歸零'></label>"
         "<label>最近定投日<br><input id='dp-last' type='date' class='border rounded px-1 py-0.5'></label>"
         "<label>每月定投目標 $<br><input id='dp-target' type='number' class='border rounded px-1 py-0.5 w-20' value='4000'></label>"
         "<label>頻率<br><select id='dp-freq' class='border rounded px-1 py-0.5'><option value='d' selected>每月固定日</option><option value='w'>每週</option><option value='m'>每月一次</option></select></label>"
         "<label>扣款日（每月固定日）<br><input id='dp-days' class='border rounded px-1 py-0.5 w-28 font-mono' value='3,13,23,29'></label>"
         "<label>週幾（每週）<br><select id='dp-wd' class='border rounded px-1 py-0.5'><option value='1'>週一</option><option value='2'>週二</option><option value='3'>週三</option><option value='4'>週四</option><option value='5' selected>週五</option></select></label>"
         "</div><div id='dp-remind' class='rounded px-2 py-1 mt-2 font-semibold'></div></div>")
    ledger_js = """<script>(function(){
  var CL=%s, RES_ENV=%s, LAD=%s, PLAN_DEF='%s';
  var K='dca_pos', KM='dca_misc', KP='dca_plan';
  function load(k,d){ try{var v=JSON.parse(localStorage.getItem(k)); return v==null?d:v;}catch(e){return d;} }
  function save(k,v){ try{localStorage.setItem(k,JSON.stringify(v));}catch(e){} }
  var $=function(id){return document.getElementById(id);};
  var P=load(K,null), M=load(KM,{boxx:RES_ENV,boost:0,last:'',target:4000,wd:5,freq:'d',days:'3,13,23,29'}), planStr=load(KP,PLAN_DEF);
  if(!M.days) M.days='3,13,23,29'; if(!M.freq) M.freq='d';
  function plan(){ var o=[]; planStr.split(',').forEach(function(x){var a=x.split(':'); if(a.length===2&&parseFloat(a[1])>0) o.push({tk:a[0].trim().toUpperCase(),amt:parseFloat(a[1])});}); return o; }
  if(!P){ P={}; plan().forEach(function(x){P[x.tk]={sh:0,cost:0};}); P.TQQQ={sh:0,cost:0}; }
  $('dca-plan').value=planStr; $('dp-boxx').value=M.boxx; $('dp-boost').value=M.boost; $('dp-last').value=M.last||''; $('dp-target').value=M.target; $('dp-wd').value=M.wd; $('dp-freq').value=M.freq; $('dp-days').value=M.days;
  function fmt(n,d){ return (n<0?'-':'')+'$'+Math.abs(n).toLocaleString(undefined,{maximumFractionDigits:d==null?0:d}); }
  function ymd(x){ return x.getFullYear()+'-'+('0'+(x.getMonth()+1)).slice(-2)+'-'+('0'+x.getDate()).slice(-2); }
  function recalc(){
    var pl=plan(), tot=pl.reduce(function(a,x){return a+x.amt;},0);
    $('dca-plan-chips').innerHTML=pl.map(function(x){return '<b>'+x.tk+'</b> $'+x.amt;}).join(' · ')+(Math.abs(tot-1000)>0.5?' <span class="text-rose-700">（總和 '+tot+'，應為 1000）</span>':'');
    var h='<tr class="text-slate-500"><th class="text-left">ETF</th><th class="text-right">股數</th><th class="text-right">總成本（含手續費）</th><th class="text-right">均價</th><th class="text-right">現價</th><th class="text-right">市值</th><th class="text-right">損益</th><th></th></tr>', tv=0, tc=0, tq=0;
    Object.keys(P).forEach(function(t){ var p=P[t], px=CL[t]||0, mv=p.sh*px, pls=mv-p.cost; tv+=mv; tc+=p.cost; if(t==='TQQQ') tq=mv;
      h+='<tr><td class="font-mono font-bold">'+t+'</td><td class="text-right"><input data-t="'+t+'" data-f="sh" type="number" step="0.0001" class="dp-in border rounded px-1 w-24 text-right font-mono" value="'+p.sh+'"></td>'
        +'<td class="text-right"><input data-t="'+t+'" data-f="cost" type="number" step="0.01" class="dp-in border rounded px-1 w-28 text-right font-mono" value="'+p.cost+'"></td>'
        +'<td class="text-right font-mono">'+(p.sh?(p.cost/p.sh).toFixed(2):'—')+'</td><td class="text-right font-mono">'+(px?px.toFixed(2):'<span class="text-amber-700" title="無報價：monitor DCA_TICKERS 加上這檔">—</span>')+'</td>'
        +'<td class="text-right font-mono">'+fmt(mv)+'</td><td class="text-right font-mono '+(pls>=0?'text-green-700':'text-rose-700')+'">'+(px?fmt(pls)+(p.cost?' ('+(pls/p.cost*100).toFixed(1)+'%%)':''):'—')+'</td>'
        +'<td><button data-t="'+t+'" class="dp-del text-rose-600">✕</button></td></tr>'; });
    var boxx=parseFloat($('dp-boxx').value)||0, total=tv+boxx;
    h+='<tr class="font-semibold border-t"><td>ETF 合計</td><td></td><td class="text-right font-mono">'+fmt(tc)+'</td><td></td><td></td><td class="text-right font-mono">'+fmt(tv)+'</td><td class="text-right font-mono '+(tv-tc>=0?'text-green-700':'text-rose-700')+'">'+fmt(tv-tc)+(tc?' ('+((tv-tc)/tc*100).toFixed(1)+'%%)':'')+'</td><td></td></tr>';
    h+='<tr><td>總資產（ETF + BOXX）</td><td colspan="4"></td><td class="text-right font-mono">'+fmt(total)+'</td><td colspan="2"></td></tr>';
    h+='<tr><td>TQQQ 占總資產</td><td colspan="4" class="text-slate-500">上限 15%%，超過季末平回核心</td><td class="text-right font-mono '+(total&&tq/total>0.15?'text-rose-700 font-bold':'')+'">'+(total?(tq/total*100).toFixed(1):'0.0')+'%%</td><td colspan="2"></td></tr>';
    $('dp-table').innerHTML=h;
    document.querySelectorAll('.dp-in').forEach(function(i){ i.onchange=function(){ P[i.getAttribute('data-t')][i.getAttribute('data-f')]=parseFloat(i.value)||0; save(K,P); recalc(); }; });
    document.querySelectorAll('.dp-del').forEach(function(b){ b.onclick=function(){ if(confirm('移除 '+b.getAttribute('data-t')+'？')){ delete P[b.getAttribute('data-t')]; save(K,P); recalc(); } }; });
    // ladder amounts from the BOXX balance; still-due = crossed share × reserve − already deployed since the high
    var dep=0; LAD.forEach(function(t){ if(t.crossed) dep+=t.share; });
    var done=parseFloat($('dp-boost').value)||0, base=boxx+done;   // 基數 = 這一輪開始時的存量（餘額 + 高點後已投）
    document.querySelectorAll('.dca-tier-amt').forEach(function(td){ td.textContent=fmt(base*parseFloat(td.getAttribute('data-share'))/100); });
    var due=base*dep/100-done;
    $('dca-reserve-now').innerHTML=fmt(boxx)+'（基數 '+fmt(base)+'）'+(dep?'；已跨 '+dep+'%% → 累計應投 '+fmt(base*dep/100)+'，已投 '+fmt(done)+'，<b>待投 '+fmt(Math.max(due,0))+'</b>':'');
    // reminder
    var now=new Date(), wd=parseInt($('dp-wd').value), freq=$('dp-freq').value, target=parseFloat($('dp-target').value)||4000, last=$('dp-last').value;
    var today=new Date(now.getFullYear(),now.getMonth(),now.getDate()), next, per, gapMax, label;
    if(freq==='d'){
      var days=$('dp-days').value.split(',').map(function(x){return parseInt(x);}).filter(function(x){return x>=1&&x<=31;}).sort(function(a,b){return a-b;});
      if(!days.length) days=[1];
      per=Math.round(target/days.length); gapMax=Math.ceil(31/days.length)+2;
      next=null; for(var k=0;k<3&&!next;k++){ var y=now.getFullYear(), mo=now.getMonth()+k; days.forEach(function(dd){ if(next) return; var cand=new Date(y,mo,dd); if(cand.getMonth()!==((mo%%12)+12)%%12) cand=new Date(y,mo+1,0); if(cand>=today) next=cand; }); }
      label='每月 '+days.join('/')+' 日';
    } else if(freq==='w'){ var diffw=(wd-now.getDay()+7)%%7; next=new Date(today); next.setDate(today.getDate()+diffw); per=Math.round(target/4.33); gapMax=8; label='每週'+['日','一','二','三','四','五','六'][wd]; }
    else { next=new Date(now.getFullYear(),now.getMonth()+(now.getDate()>1?1:0),1); per=target; gapMax=33; label='每月 1 日'; }
    var diff=Math.round((next-today)/864e5);
    var overdue = last ? (now-new Date(last))/864e5 > gapMax : true;
    var split=pl.map(function(x){return x.tk+' '+fmt(per*x.amt/1000);}).join(' / ');
    var m=label+' · 下次 '+ymd(next)+(diff===0?' <b>就是今天</b>':'，還 '+diff+' 天')+' · 每次 '+fmt(per)+'（'+split+'）'+(last?' · 最近 '+last:'');
    if(overdue) m='⚠ 超過一個週期沒更新 — 扣完請改庫存並更新「最近定投日」 · '+m;
    $('dp-remind').innerHTML=m; $('dp-remind').className='rounded px-2 py-1 mt-2 font-semibold '+(overdue?'bg-amber-100 text-amber-900':diff===0?'bg-blue-100 text-blue-900':'bg-slate-100 text-slate-700');
  }
  ['dp-boxx','dp-boost','dp-last','dp-target','dp-wd','dp-freq','dp-days'].forEach(function(id){ $(id).onchange=function(){ M={boxx:parseFloat($('dp-boxx').value)||0, boost:parseFloat($('dp-boost').value)||0, last:$('dp-last').value, target:parseFloat($('dp-target').value)||4000, wd:parseInt($('dp-wd').value), freq:$('dp-freq').value, days:$('dp-days').value}; save(KM,M); recalc(); }; });
  $('dca-plan').onchange=function(){ planStr=$('dca-plan').value; save(KP,planStr); plan().forEach(function(x){ if(!P[x.tk]) P[x.tk]={sh:0,cost:0}; }); save(K,P); recalc(); };
  $('dp-add').onclick=function(){ var t=prompt('標的代號'); if(!t) return; t=t.trim().toUpperCase(); if(!P[t]) P[t]={sh:0,cost:0}; save(K,P); recalc(); };
  $('dp-export').onclick=function(){ var t=JSON.stringify({pos:P,misc:M,plan:planStr}); navigator.clipboard&&navigator.clipboard.writeText(t); prompt('已複製到剪貼簿，也可從這裡複製：',t); };
  $('dp-import').onclick=function(){ var t=prompt('貼上匯出的 JSON'); if(!t) return; try{ var o=JSON.parse(t); P=o.pos||P; M=o.misc||M; planStr=o.plan||planStr; save(K,P); save(KM,M); save(KP,planStr); location.reload(); }catch(e){ alert('格式不對'); } };
  recalc();
})();</script>""" % (closes, d.get("reserve", 0), json.dumps(bo["ladder"]), plan_str)
    # D. per-ETF table
    rows = []
    for r in d.get("tickers", []):
        if r.get("close") is None:
            rows.append(f"<tr><td class='font-mono font-bold'>{_esc(r['ticker'])}</td><td colspan='5' class='text-amber-700'>無資料</td></tr>"); continue
        st = ("<span class='bg-green-100 text-green-800 px-1.5 rounded text-[10px] font-bold'>ABOVE</span>" if r["above"]
              else "<span class='bg-rose-100 text-rose-800 px-1.5 rounded text-[10px] font-bold'>BELOW</span>")
        vcol = "text-green-700" if r["vs_ma200_pct"] >= 0 else "text-rose-700"
        rows.append(f"<tr><td class='font-mono font-bold'>{_esc(r['ticker'])}</td><td class='text-right font-mono'>{r['close']:g}</td>"
                    f"<td class='text-right font-mono'>{r['ma200']:g}</td><td class='text-right font-mono {vcol}'>{r['vs_ma200_pct']:+.1f}%</td>"
                    f"<td>{st} <span class='text-slate-500'>{r['days_in_state']}d</span></td><td class='text-right font-mono'>{r['vs_high_pct']:+.1f}%</td></tr>")
    dtab = ("<table class='w-full text-xs mt-3'><thead><tr class='text-slate-500'><th class='text-left'>ETF</th><th class='text-right'>收盤</th>"
            "<th class='text-right'>MA200</th><th class='text-right'>vs MA200</th><th class='text-left'>狀態</th><th class='text-right'>距 2 年高</th></tr></thead>"
            + "".join(rows) + "</table>")
    return (head + a + b + c + e + dtab + cta_js + ledger_js +
            '<div class="text-[11px] text-slate-500 mt-2">回測：TQQQ 濾網 2016–2026 CAGR 39% ≈ 買進持有，最大回撤 −56% vs −82%；'
            '核心擇時版本全輸固定扣款。工具/回測規則，非投資建議。</div></details></section>')


def render_crash_panel() -> str:
    """🚨 崩跌加碼訊號（進階）— reads alerts.json['crash'] (monitor.py crash_rule).
    Five flags with live level vs threshold, the composite count, and the
    deployment share of the boost reserve the tiers imply. Backtest numbers
    quoted from pipeline/research/crash_signals_backtest.py."""
    f = SCANS / "alerts.json"
    if not f.exists():
        return ""
    try:
        d = json.loads(f.read_text(encoding="utf-8")).get("crash")
    except Exception:
        d = None
    if not d:
        return ""
    urg = d.get("urgency", 3)
    bg = {0: "bg-rose-100 border-rose-300", 2: "bg-amber-50 border-amber-300"}.get(urg, "bg-slate-50 border-slate-300")
    rows = []
    for k in ("vix", "spx", "breadth", "hy", "fed"):
        x = d["flags"].get(k)
        if not x:
            continue
        st = ("<span class='bg-rose-600 text-white px-1.5 rounded text-[10px] font-bold'>ON</span>" if x["on"]
              else "<span class='bg-slate-200 text-slate-500 px-1.5 rounded text-[10px]'>off</span>" if x["on"] is not None
              else "<span class='bg-amber-100 text-amber-800 px-1.5 rounded text-[10px]'>無資料</span>")
        rows.append(f"<tr><td>{st}</td><td class='font-semibold'>{_esc(x['label'])}</td><td class='font-mono'>{_esc(x['level'])}</td>"
                    f"<td class='text-slate-600'>{_esc(x['threshold'])}</td><td class='text-slate-500'>{_esc(x.get('note', ''))}</td></tr>")
    tiers = " · ".join(f"≥{t['min_signals']} 個 → 投 {t['share']:.0f}%" for t in d.get("tiers", []))
    return (
        f'<section id="crash" class="{bg} border rounded-lg shadow-sm p-3"><details><summary class="cursor-pointer select-none">'
        '<div class="flex flex-wrap items-center gap-3 text-xs"><span class="font-bold text-sm">🚨 崩跌加碼訊號（進階）</span>'
        f'<span><b>{_esc(d["action"])}</b></span><span class="ml-auto text-slate-400">details ▾</span></div></summary>'
        "<table class='w-full text-xs mt-2'><thead><tr class='text-slate-500'><th></th><th class='text-left'>訊號</th><th class='text-left'>今日</th>"
        "<th class='text-left'>門檻</th><th class='text-left'>備註</th></tr></thead>" + "".join(rows) + "</table>"
        f"<div class='text-[11px] text-slate-600 mt-2'>門檻：{tiers}（存量 = E 的 BOXX 存量；與 C 的回撤階梯取較大者，不疊加）。</div>"
        "<div class='text-[11px] text-slate-500 mt-1'>回測 1993–2026（首次觸發、60 日冷卻、QQQ 往後 6 個月）：VIX &gt; 40 → 中位 +21.7%、92% 正報酬（12 次）；"
        "≥3 訊號 → +12.4%、85%（13 次）；VIX &gt; 30 → +14.6%、79%；SPY &lt; MA200 且 RSI &lt; 30 → +12.5%、65%；"
        "<b>Fed 降息單獨出現 → -1.4%、48%，不是買點</b>；任意日買 QQQ 基準 +9.3%。寬度為掃描 universe 美股代理，非全市場。工具/回測規則，非投資建議。</div>"
        "</details></section>")


def render_alert_banner() -> str:
    """Top-of-dashboard L0 monitor banner from alerts.json (zero-LLM price
    tracker output). Shows the most urgent actionable alerts (urgency<=2:
    stop breached / near stop / T1-T2 hit / in entry zone). Empty if no file."""
    f = SCANS / "alerts.json"
    if not f.exists():
        return ""
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        return ""
    hot = [a for a in data.get("alerts", []) if a.get("urgency", 9) <= 2]
    if not hot:
        return ""
    chips = []
    color = {0: "bg-rose-200 text-rose-900", 1: "bg-amber-200 text-amber-900",
             2: "bg-sky-200 text-sky-900"}
    for a in hot[:24]:
        c = color.get(a["urgency"], "bg-slate-200 text-slate-800")
        px = f"${a['price']:.2f}" if a.get("price") else "—"
        flag = (a.get("flags") or ["—"])[0]
        chips.append(
            f'<span class="{c} px-2 py-1 rounded text-xs whitespace-nowrap" '
            f'title="{_esc(", ".join(a.get("flags", [])))}">'
            f'<b>{_esc(a["ticker"])}</b> {px} · {_esc(flag)}</span>'
        )
    gen = _esc(data.get("generated_at", ""))
    return (
        '<section class="bg-slate-900 text-white rounded-lg shadow p-4">'
        '<div class="flex items-baseline justify-between mb-2 border-b border-slate-700 pb-2">'
        f'<h2 class="text-lg font-bold">🚨 L0 Monitor — {len(hot)} 個觸發</h2>'
        f'<span class="text-xs text-slate-400">價格追蹤 (零 LLM) · {_tpe(gen)} (台北) · '
        '<a class="text-blue-400 hover:underline" href="./alerts.html" target="_blank">完整 →</a></span>'
        '</div><div class="flex flex-wrap gap-2">' + "".join(chips) + "</div></section>"
    )


def main():
    payload = collect_payload()

    # Research dropdown: peer groups split US / TW (two columns, row by row); dynamic
    # sources go under Watchlists — the nav mirrors PEER GROUP vs DYNAMIC SOURCE.
    us = [(k, v["label"]) for k, v in payload["sectors"].items() if k not in _u.NO_PEER_RANKING and not k.startswith("tw_")]
    tw = [(k, v["label"]) for k, v in payload["sectors"].items() if k not in _u.NO_PEER_RANKING and k.startswith("tw_")]
    cell = lambda kv: (f'<a class="text-blue-700 hover:underline" href="#sec-{kv[0]}">{_esc(kv[1])}</a>' if kv else "<span></span>")  # noqa: E731
    nav_research = []
    for i in range(max(len(us), len(tw))):
        nav_research.append(cell(us[i] if i < len(us) else None) + cell(tw[i] if i < len(tw) else None))
    nav_watch = [f'<a class="block text-blue-700 hover:underline" href="#serenity">🧘 Serenity</a>'
                 if "serenity" in payload["sectors"] else ""]
    q = payload.get("quotes") or {}
    quotes_at = _tpe(next(iter(q.values()))["quote_at"]) if q else "—"
    dow = date.today().isoweekday()
    exp = _u.SCHEDULE.get(dow, [])
    done = [k for k in exp if (DAILY / date.today().isoformat() / k / "sector_report.md").exists()]
    scan_state = (f"Scan ✅ today {len(done)}/{len(exp)}" if exp and len(done) == len(exp)
                  else f"Scan ⏳ today {len(done)}/{len(exp)}" if exp else "Scan —")

    top20_html = render_top20_rows(payload.get("top20", []))

    html = (HTML_TEMPLATE
            .replace("__GENERATED__", _tpe(payload["generated_at"]) + " (台北)")
            .replace("__NAV_RESEARCH__", "\n".join(nav_research))
            .replace("__NAV_WATCHLISTS__", "\n".join(nav_watch))
            .replace("__QUOTES_AT__", quotes_at)
            .replace("__SCAN_STATE__", scan_state)
            .replace("__STATUS__", render_status_banner())
            .replace("__ALERTS__", render_validation_banner() + render_alert_banner())
            .replace("__LEVERAGE__", render_leverage_panel())
            .replace("__US_DCA__", render_dca_panel() + "\n" + render_crash_panel())
            .replace("__SERENITY_SUMMARY__", render_serenity_summary())
            .replace("__SERENITY__", render_serenity_panel())
            .replace("__TIERS__", tiers_html())
            .replace("__TOP20_ROWS__", top20_html)
            .replace("__NEEDS_REPRICE__", (", ".join(f"{n['ticker']} ({_esc(n['reason'])})" for n in payload.get("needs_reprice", [])) or "none"))
            .replace("__DATA__", json.dumps(payload, ensure_ascii=False)))

    leaked = sorted(k for k in _u.RETIRED_KEYS if k in payload["sectors"]
                    or any(t["sector"] == k for t in payload["top20"]))
    if leaked:
        raise SystemExit(f"dashboard still carries retired taxonomy keys: {leaked}")
    OUT.write_text(html, encoding="utf-8")
    print(f"dashboard → {OUT}")
    print(f"  sectors covered: {len(payload['sectors'])}")
    total = sum(len(s['tickers']) for s in payload['sectors'].values())
    print(f"  tickers: {total}")
    print(f"  catalysts: {sum(len(v) for v in payload['catalysts'].values())} upcoming")
    print(f"  Top 20 ranked from {total} tickers (top score {payload['top20'][0]['score'] if payload['top20'] else 0})")


if __name__ == "__main__":
    main()
