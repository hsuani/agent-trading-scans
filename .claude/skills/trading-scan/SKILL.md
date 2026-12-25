---
name: trading-scan
description: Run the multi-agent trading research pipeline (tier plan → 4 analysts → peer screen → bull/bear debate → trader → risk red-team → portfolio mgr → BUY gate → sector comparator) over one or more tickers in an AI-related sector. Use when user asks to "scan", "analyze", "evaluate", "research" stocks, or when user names a sector key (semi/power/cooling/reit/oem/security/robotics/materials) or list of tickers.
---

# trading-scan

Orchestrate the TradingAgents-style multi-agent pipeline using Claude Code subagents. No paid API. Data via local yfinance CLI at `pipeline/tools/`.

## Universe

**Canonical source = `pipeline/tools/universe.py`** (`python3 pipeline/tools/universe.py <key>` →
comma-separated tickers). The dict below is a verbatim copy for in-context resolution;
`pipeline/outcomes/test_universe.py` fails if the two ever differ.

Three separate ideas — do not mix them:
- **PEER GROUP** (`SECTORS` keys): who the comparables are → Phase 5 = `sector-comparator`.
- **DYNAMIC SOURCE** (`serenity`): why a name surfaced today → Phase 5 = `watchlist-digest`, never a ranking.
- **THEME TAG**: exposure only. `tw_unassigned` tickers carry tags but no peer group → Phase 5 = `watchlist-digest`.

```
SECTORS = {
  "semi":       ["NVDA", "AMD", "AVGO", "MRVL", "TSM", "ASML", "MU", "ARM", "CBRS"],
  "power":      ["VST", "CEG", "TLN", "GEV", "ETN", "PWR", "NEE", "SO"],
  "cooling":    ["VRT", "MOD", "ANET", "COHR", "LITE", "FN", "AAOI", "IPGP", "GLW"],
  "reit":       ["EQIX", "DLR", "IRM", "AMT"],
  "oem":        ["SMCI", "DELL", "HPE", "2317.TW", "2382.TW"],
  "security":   ["CRWD", "PANW", "ZS", "S", "OKTA"],
  "robotics":   ["TSLA", "ISRG", "ABBNY", "FANUY", "SYM", "SPAI"],
  "materials":  ["FCX", "MP", "LIN", "APD", "ALB"],
  "quantum":    ["IONQ", "RGTI", "QBTS", "QUBT", "ARQQ", "LAES", "HON", "IBM"],
  "photonics":  ["POET", "CRDO", "ALAB", "GFS", "INTC"],
  "memory":     ["000660.KS", "005930.KS", "SNDK", "WDC"],   # HBM/DRAM/NAND (MU 已在 semi)
  "hedge":      ["GLD", "TLT", "UUP", "SH"],
  # Taiwan supply chain — ONE primary peer group per ticker, no overlaps
  "tw_ic_substrate":  ["3037.TW", "8046.TW", "3189.TW"],                 # ABF 載板三雄
  "tw_ai_pcb":        ["2368.TW", "4958.TW"],                            # AI PCB 金像電 / 臻鼎
  "tw_ccl":           ["2383.TW", "6274.TWO", "6213.TW", "8358.TWO", "1815.TWO", "5475.TWO"],  # CCL 三雄 + 銅箔 + 玻纖布
  "tw_cooling":       ["3324.TWO", "8996.TW", "3017.TW", "3653.TW", "6805.TW"],
  "tw_server":        ["6669.TW", "3231.TW", "2356.TW", "2376.TW"],
  "tw_power":         ["2308.TW", "1513.TW", "1519.TW", "2301.TW"],
  "tw_asic":          ["3661.TW", "3443.TW"],                            # ASIC 設計服務 世芯 / 創意
  "tw_photonics":     ["3081.TWO", "2455.TW", "5455.TWO", "3163.TWO", "3008.TW", "4908.TWO", "3363.TWO", "4979.TWO", "4977.TW", "3711.TW", "6830.TW", "3587.TWO", "3289.TWO"],
  "tw_probe":         ["6510.TWO", "6223.TWO", "6515.TW", "6217.TWO"],  # 探針卡 only
  "tw_test_services": ["6257.TW", "2449.TW"],                            # IC 測試服務 矽格 / 京元電
  "tw_memory":        ["2408.TW", "2344.TW", "8299.TWO", "3260.TW"],
  # no primary peer group — theme tags only (8021 pcb_consumables, 6438 automation_equipment)
  "tw_unassigned":    ["8021.TW", "6438.TW"],
}
```

Retired keys (history under `daily/<date>/<key>/` is kept, never rewritten):
`abf` → `tw_ic_substrate` + `tw_ai_pcb`; `tw_pkg` → `tw_asic` + `tw_unassigned`;
`tw_probe` (7) → `tw_probe` (4) + `tw_test_services`.

## Taiwan sector composition

| Sector | Theme | Tickers |
|---|---|---|
| `tw_ic_substrate` | ABF 載板三雄 (AI CPU/GPU substrate) | 欣興 3037 / 南電 8046 / 景碩 3189 |
| `tw_ai_pcb` | AI PCB (Vera Rubin 高層數板) | 金像電 2368 / 臻鼎 4958 |
| `tw_ccl` | PCB 上游材料: CCL 銅箔基板 + 銅箔 + 玻纖布 (TW) | CCL: 台光電 2383 / 台燿 6274 / 聯茂 6213 · 銅箔: 金居 8358 · 玻纖布: 富喬 1815 / 德宏 5475 |
| `tw_cooling` | 散熱模組 (TW VRT/MOD analogue) | 雙鴻 3324 / 高力 8996 / 奇鋐 3017 |
| `tw_server` | AI server ODM (補 oem 2317/2382) | 緯穎 6669 / 緯創 3231 / 英業達 2356 |
| `tw_power` | 電源 / 電網 (TW power) | 台達電 2308 / 中興電 1513 / 華城 1519 |
| `tw_asic` | ASIC 設計服務 | 世芯-KY 3661 / 創意電子 3443 |
| `tw_unassigned` | 無同業可比 — theme tags only,Phase 5 用 digest | 尖點 8021 (pcb_consumables) / 迅得 6438 (automation_equipment) |
| `tw_photonics` | 矽光子供應鏈上中下游+檢測 (TW) | 上游磊晶: 聯亞 3081 / 全新 2455 / 英特磊 5455 · 中游光模組/FAU: 波若威 3163 (NVDA Spectrum-X 夥伴) / 大立光 3008 / 前鼎 4908 / 上詮 3363 / 華星光 4979 / 眾達 4977 · 下游封測: 日月光 3711 · 檢測三雄: 汎銓 6830 / 閎康 3587 / 宜特 3289 |
| `tw_probe` | 探針卡 (TW) | 中華精測 6510 / 旺矽 6223 / 穎崴 6515 / 中探針 6217 |
| `tw_test_services` | IC 測試服務 (TW) | 矽格 6257 / 京元電 2449 |
| `tw_memory` | 記憶體 DRAM/NAND (TW) | 南亞科 2408 / 華邦電 2344 / 群聯 8299 / 威剛 3260 |

`memory` (US/韓 HBM/DRAM/NAND): SK海力士 000660.KS (HBM 龍頭, NVDA 主供) / 三星 005930.KS / SanDisk SNDK / Western Digital WDC — MU (美光) 已在 semi。韓股用 `.KS` 後綴 (yfinance)。

註: 舊 `tw_optics` (上詮/華星光/眾達) 已併入 `tw_photonics` 中游 (都是 CPO 光通訊); tw_optics sector key 已停用, 歷史資料保留.

`photonics` (US 矽光子純玩家): POET / CRDO / ALAB / GFS / INTC — CPO 大廠 AVGO/MRVL/COHR/LITE 已在 semi/cooling, 此族群補未涵蓋的純玩家.
TPEx 上櫃股用 `.TWO` 後綴 (聯亞/英特磊/波若威/前鼎/閎康/宜特), 上市股用 `.TW`.

### TW ticker 對照 (股號 / 中文名 / 後綴 — 防誤認, 上櫃 TPEx 用 `.TWO`, 上市 TWSE 用 `.TW`)

| 股號 | 中文名 | 後綴 | | 股號 | 中文名 | 後綴 |
|---|---|---|---|---|---|---|
| 2317 | 鴻海 | .TW | | 3661 | 世芯-KY | .TW |
| 2382 | 廣達 | .TW | | 8021 | 尖點 | .TW |
| 3037 | 欣興 | .TW | | 6438 | 迅得 | .TW |
| 8046 | 南電 | .TW | | 3081 | 聯亞 | **.TWO** |
| 3189 | 景碩 | .TW | | 2455 | 全新 | .TW |
| 3324 | 雙鴻 | **.TWO** | | 5455 | 英特磊 | **.TWO** |
| 8996 | 高力 | .TW | | 3163 | 波若威 | **.TWO** |
| 3017 | 奇鋐 | .TW | | 3008 | 大立光 | .TW |
| 6669 | 緯穎 | .TW | | 4908 | 前鼎 | **.TWO** |
| 3231 | 緯創 | .TW | | 3711 | 日月光投控 | .TW |
| 2356 | 英業達 | .TW | | 6830 | 汎銓 | .TW |
| 3363 | 上詮 | **.TWO** | | 3587 | 閎康 | **.TWO** |
| 4979 | 華星光 | **.TWO** | | 3289 | 宜特 | **.TWO** |
| 4977 | 眾達-KY | .TW | | 2308 | 台達電 | .TW |
| 1513 | 中興電 | .TW | | 1519 | 華城 | .TW |
| 6510 | 中華精測 | **.TWO** | | 2449 | 京元電 | .TW |
| 6223 | 旺矽 | **.TWO** | | 3443 | 創意電子 | .TW |
| 6515 | 穎崴 | .TW | | 6217 | 中探針 | **.TWO** |
| 6257 | 矽格 | .TW | | 4958 | 臻鼎-KY | .TW |
| 2368 | 金像電 | .TW | | 2376 | 技嘉 | .TW |
| 2301 | 光寶科 | .TW | | 3653 | 健策 | .TW |
| 6805 | 富世達 | .TW | | 2383 | 台光電 | .TW |
| 6274 | 台燿 | **.TWO** | | 6213 | 聯茂 | .TW |
| 8358 | 金居 | **.TWO** | | 1815 | 富喬 | **.TWO** |
| 5475 | 德宏 | **.TWO** | | | | |

Vera Rubin 台灣供應鏈新增 (2026-07): 載板 臻鼎4958/金像電2368 → `tw_ai_pcb`; ODM 技嘉2376 → `tw_server`; 電源 光寶科2301 → `tw_power`; 散熱 健策3653/富世達6805 → `tw_cooling`. (旺矽/穎崴/日月光/欣興/南電/景碩/鴻海/廣達/緯穎/緯創/台達電/奇鋐/雙鴻 已在既有 sector)

新族群皆 TW listed, 與 SMCI/DELL/HPE 等 US oem 互補.

`serenity` is a DYNAMIC SOURCE, not a peer group: its universe = Serenity's (@aleabitoreddit) current picks in `serenity/universe.txt` (auto-refreshed by `pipeline/tools/serenity.py` from trackserenity.com, dedup against `universe.py` static universe). Scan it with `sector=serenity`; `tiers.py plan` reads that file. Mentions already in the static universe (NVDA/MRVL/SNDK/…) are skipped — only his NEW picks scan here. **Phase 5 for serenity / tw_unassigned = `watchlist-digest` (no ranking), never `sector-comparator`.**

## Daily scan schedule

Source = `universe.py --schedule <DOW>`; `test_universe.py` checks this table. How many
tickers of a sector actually run is decided per day by `tiers.py plan` (below).

| Day | DOW | Sectors |
|---|---|---|
| Mon | 1 | `semi tw_asic tw_unassigned serenity` |
| Tue | 2 | `power tw_power quantum` |
| Wed | 3 | `cooling tw_cooling memory` |
| Thu | 4 | `oem tw_server tw_ic_substrate tw_ai_pcb tw_ccl tw_memory` |
| Fri | 5 | `security materials robotics` |
| Sat | 6 | `hedge reit tw_probe tw_test_services` |
| Sun | 7 | `photonics tw_photonics` |

Multi-sector days run sequentially; dashboard rebuild + catalyst extract happen once after all sectors finish.

## Tiers — who gets scanned, and why that changes

`pipeline/tools/tiers.py` (zero LLM). State `pipeline/tiers.json`, append-only reasons `pipeline/tier_log.jsonl`.
Only the GitHub Actions monitor applies the rules; a scan session only READS them (never run `tiers.py update`/`set`).

| Tier | Cadence | Depth |
|---|---|---|
| held | weekly | always full |
| core | weekly | Phase 1; full if the peer screen picks it |
| watch | every 2 weeks | same as core |
| tool (GLD TLT UUP SH) | weekly | Phase 1 only — instruments, no debate |
| removed | never | still counted as a price comparable |

Rules D1/D2 (demote), U1 (promote), R1/R2 (remove), 28-day cooldown: see the docstring of `tiers.py`.

## Quantum sector composition

量子運算族群 (Tue, 與 power 同日跑):

| Ticker | 公司 | 技術 / 角色 |
|---|---|---|
| IONQ | IonQ | 離子阱 (trapped ion) 純玩家 |
| RGTI | Rigetti | 超導 (superconducting) |
| QBTS | D-Wave Quantum | 量子退火 (annealing) |
| QUBT | Quantum Computing Inc | 光子 (photonic) |
| ARQQ | Arqit Quantum | 量子加密 (QKD / encryption) |
| LAES | SEALSQ | 後量子半導體 (post-quantum chips) |
| HON | Honeywell | **Quantinuum 母公司** (持股 ~54%) |
| IBM | IBM | 超導量子 + Qiskit 生態 |

注意: **Quantinuum 本身無獨立 ticker** — 私有公司, Honeywell 多數持股, IPO 規劃中尚未上市.
目前以母公司 HON 作代理曝險. Quantinuum 真正掛牌後, 換成其 ticker 並可降 HON 權重.
QMCO (Quantum Corp) 是儲存公司, 非量子運算, 名稱碰撞, 刻意排除.

## Hedge sector composition

The `hedge` sector is intentionally non-AI, trimmed to 4 core instruments:
gold (GLD), long Treasuries (TLT), USD index (UUP), short S&P (SH). (Dropped
GDX/MUB/DBC/BTAL — macro ETFs don't need the full multi-agent debate; they are
instruments, not companies.) Use it to balance equity-cluster correlation when
the other sectors are net-long.

## Output language policy

**All subagent markdown outputs are 繁體中文 (Traditional Chinese).** Technical
identifiers (ticker symbols, financial metric names like P/E / EV/EBITDA /
MACD / RSI / ATR / R:R / NAV, regulatory body names like FERC / DOE / SEC,
and section markers like "FINAL TRANSACTION PROPOSAL" / "BULL ROUND N
COMPLETE") stay in English. Narrative, argumentation, table column labels,
and conclusions are in Chinese. No simplified Chinese.

The HTML renderer (`pipeline/tools/render_html.py`) renders the
Chinese markdown into a single self-contained HTML report and links the
glossary at `./HOWTO_READ.html`.

Agent-prompt tweaks for hedge tickers:
- Treat ETF tickers as instruments, not companies. Fundamentals agent reports
  holdings concentration, expense ratio, AUM trend, fund-flow data instead
  of revenue/margin.
- Sentiment agent skips insider/holders (not applicable to ETFs).
- News agent focuses on the underlying macro driver (gold spot, real rates,
  USD strength, VIX, etc).
- Bull/Bear debate is about whether the hedge is appropriately priced for
  the current macro regime, not about company moat.

Args:
- `sector=<key>` — run the named sector
- `tickers=AAA,BBB,CCC` — explicit list (overrides sector)
- `date=YYYY-MM-DD` — analysis as-of date (default: today)
- `rounds=N` — debate rounds (default 1, max 3)
- `mode=<plan_all|plan_c5|plan_c3|full>` — default `plan_all`. `plan_c5` / `plan_c3` additionally keep only
  the first 5 / 3 non-held names of `picks.full` (local quota saver). `full` = every ticker, only on explicit request.

`tickers=` WITHOUT `sector=` (a user naming stocks) bypasses tiers and the screen: run them all, full.
Whenever `sector=` is given, `tiers.py plan` decides, even if `tickers=` is passed too.
`HELD TICKERS` / `FORCE FULL` in a prompt are already covered by `must_full`; add any that are missing.

## Pipeline (per ticker)

### MODEL TIERS — pass `model` EXPLICITLY on every Task/Agent call

The cloud routine sandbox ignores the `model:` frontmatter in `.claude/agents/trading/*.md`
and runs every subagent on the session model unless the call names one. Always pass it.
Which version each alias means is pinned in `.claude/settings.json` (`ANTHROPIC_DEFAULT_*_MODEL`).

| model | version | agents |
|---|---|---|
| `haiku` | claude-haiku-5-5 | fundamentals-analyst, market-analyst, news-analyst, sentiment-analyst, evidence-shadow |
| `sonnet` | claude-sonnet-5-6 | bull-researcher, bear-researcher, trader, risk-conservative, watchlist-digest |
| `opus` | claude-opus-5-6 | sector-comparator (screen AND report), research-manager |
| `fable` | claude-fable-5-2 | portfolio-manager |

### ORCHESTRATION — the session running this skill spawns every persona itself

NEVER hand a whole sector, or a ticker's whole Phase 1-5, to one Agent "to run the
trading-scan skill". A sub-agent has no Agent/Task tool, so it writes bull, bear, the
risk red-team and the portfolio manager itself in one context with one model, and skips
evidence_shadow — a silent quality failure (2026-10-22 tw_memory ran that way). If you
want parallelism, spawn personas for several tickers at once; the fan-out is yours.

Pipeline version `v3.0` (stamped into every card's gate.json). Run Phase 0–1.6 for the WHOLE
sector first, then Phase 2–4 for the picks: a peer comparison needs every peer's Phase 1.

```
Phase 0 (zero LLM):
  Bash: python3 pipeline/tools/tiers.py plan {SECTOR} {DATE}      → phase1 / must_full / skip lists
  Bash: python3 pipeline/tools/peer_table.py {SECTOR} {DATE}      → daily/{DATE}/{SECTOR}/peer_table.md
  `skip` tickers get NO files today. Do not second-guess the lists.

Phase 1 (every ticker in `phase1`; parallel fanout via Task):
  Task(fundamentals-analyst, TICKER, DATE)
  Task(market-analyst,       TICKER, DATE)
  Task(news-analyst,         TICKER, DATE)
  Task(sentiment-analyst,    TICKER, DATE)
  → daily/{DATE}/{TICKER}/{fundamentals|market|news|sentiment}.md

**PRICE-DATA INTEGRITY (critical):** the market analyst gets prices via
`pipeline/tools/ta.py <TICKER> snapshot` / `yf.py <TICKER> fast_info`. Both now
run through `pipeline/tools/pricefeed.py` (cnyes 鉅亨網 primary for quotes AND
daily OHLCV, then Yahoo v8, yfinance, TWSE, then the repo cache `prices/`) —
the cloud sandbox cannot reach ANY quote host, so there the chain lands on
`prices/<TICKER>.csv` + `prices/quotes.json`, refreshed and committed daily by
the GitHub Actions monitor workflow (quote `source: cache`, bars = last close;
ignored once older than 4 days). The same workflow caches `yf.py` fundamentals
(info / statements / earnings_dates / ratings / insider / holders) to
`prices/yf/<TICKER>.json`, which `yf.py <kind>` serves when Yahoo is unreachable
(≤ 14 days old). Before a scan, `pricefeed.py probe`
(exit 0/1) tells whether ANY feed answers; the routines skip scanning when it
fails, because a full Phase 2-4 run without prices only produces
PRICE_DATA_UNAVAILABLE cards. If after retries it STILL cannot obtain a
real price, it MUST NOT invent/estimate price levels from news or narrative.
Instead: report `PRICE_DATA_UNAVAILABLE`, set no RSI/MA/levels, and the
downstream trader/portfolio-manager MUST NOT emit fabricated entry/stop/target
numbers — the final_decision states "無即時價格，暫不給進出場價位" and stays
Phase-1-only. NEVER present a made-up price as if real (e.g. FN 7/8 showed
$685-850 entry while the stock was ~$470 — that was hallucinated from a 403).

Phase 1.5 (SHADOW, every ticker that got Phase 1 — enabled 2026-09-10 after calibration):
  Task(evidence-shadow, TICKER, DATE)
  → daily/{DATE}/{TICKER}/evidence_shadow.json
  Bash: python3 pipeline/evidence/source_grades.py daily/{DATE}/{TICKER}/evidence_shadow.json
  Run it right after the four Phase-1 reports land, before Phase 2. It is a
  measurement sidecar: **nothing in Phase 2–5 may read evidence_shadow.json**,
  and the four analyst prompts are unchanged. Cost = 1 haiku / ticker
  (check_quota.py counts it). A failure here is soft — log and continue to Phase 2.

Phase 1.6 (one call per sector, after ALL its Phase 1 reports landed):
  Task(sector-comparator, SECTOR, DATE, MODE=screen, TICKERS=<`phase1` minus `phase1_only`>)
  → daily/{DATE}/{SECTOR}/peer_screen.json
  Bash: python3 pipeline/tools/tiers.py picks {SECTOR} {DATE}     → full / stub / eligible_over_cap
  This replaces the old "≥3 of 5 signals" gate: in the v2 record, names it promoted did not beat
  names it stubbed. Cap = 10 non-held full runs per Taipei DAY (nightly + backfill together),
  shared across the day's unfinished sectors; tiers.py computes it — never exceed `full`.
  If peer_screen.json is not valid JSON, re-run the screen once; still bad → held only.

Stub (every ticker in `stub`; no more agents): write daily/{DATE}/{TICKER}/final_decision.md:
  first line `FINAL TRANSACTION PROPOSAL: **HOLD**`, a line `Phase-1-only`, the screen's reason for
  this ticker (`eligible_over_cap` → 「合格但超過當日上限」), 2-3 sentences of Phase 1 facts. No price levels.

Phase 2 (debate loop, max `rounds`; only `full`):
  for N in 1..rounds:
    Task(bull-researcher, TICKER, DATE, SECTOR, ROUND=N)
    Task(bear-researcher, TICKER, DATE, SECTOR, ROUND=N)
  Task(research-manager, TICKER, DATE, SECTOR)
  → daily/{DATE}/{TICKER}/debate/round_N_{bull,bear}.md
  → daily/{DATE}/{TICKER}/investment_plan.md

Phase 3:
  Task(trader, TICKER, DATE)
  → daily/{DATE}/{TICKER}/trade_proposal.md

Phase 4:
  Task(risk-conservative, TICKER, DATE)      single red-team voice
  then  Task(portfolio-manager, TICKER, DATE, SECTOR)
  → daily/{DATE}/{TICKER}/risk_debate/conservative.md
  → daily/{DATE}/{TICKER}/final_decision.md

Phase 4.5 (zero LLM, mandatory, for `full` AND `stub` tickers, before Phase 5):
  Bash: python3 pipeline/tools/gate.py {DATE} {TICKER1} {TICKER2} ...
  → daily/{DATE}/{TICKER}/gate.json; a BUY that misses a condition (stance LONG, R:R to T1 1.5–3.0, named peer) is rewritten to HOLD with the reason.
  Never edit a card back to BUY after the gate.
```

Phase 1 fans out inside each ticker; run tickers in small batches to stay polite to the feeds.

After all tickers done:
```
Phase 5 (peer group → comparator; dynamic source / tw_unassigned → digest, NO ranking):
  if SECTOR in ("serenity", "tw_unassigned"):
    Task(watchlist-digest, SECTOR, DATE)
  else:
    Task(sector-comparator, SECTOR, DATE, MODE=report)
  → daily/{DATE}/{SECTOR}/sector_report.md

Phase 6 (mandatory, always run after Phase 5):
  Bash: python3 pipeline/tools/render_html.py {SECTOR} {DATE} \
    --out daily/{DATE}/{SECTOR}/{SECTOR}_{DATE}.html
  Bash: python3 pipeline/tools/extract_catalysts.py
  Bash: python3 pipeline/tools/build_dashboard.py
  → ./dashboard.html (Top 20 跨族群排行自動刷新)
```

**Top 20 全自動刷新** (mandatory step, do NOT skip):
- `build_dashboard.py` 掃所有 `daily/{DATE}/{TICKER}/final_decision.md` 重算 score
- Score 公式 = verdict_weight × 50 × (1 + min(R:R, 5) / 5) × phase_modifier;R:R to T1 > 3 不加分(conviction 只顯示、不計分)
- verdict_weight: BUY=1.0, SELL=0.65, HOLD=0.3, UNKNOWN=0.05
- phase_modifier: Phase-1-only × 0.35 (壓低 stragglers)
- Top 20 表格寫到 dashboard.html 頂部 "🏆 Top 20 綜合排行" 區塊
- **任一 sector 跑完 Phase 5 後必須執行 build_dashboard.py**, 否則跨族群排行不會反映最新結果

## Output tree

```
daily/{DATE}/
  {SECTOR}/
    peer_table.md
    peer_screen.json
    sector_report.md
  {TICKER}/                  # symlinked or copied into {SECTOR}/
    fundamentals.md
    market.md
    news.md
    sentiment.md
    debate/
      round_1_bull.md
      round_1_bear.md
    investment_plan.md
    trade_proposal.md
    risk_debate/
      conservative.md
    final_decision.md
    gate.json                # version, raw vs final verdict, stance, R:R, failed conditions
```

## Orchestrator behavior

1. Parse args. Resolve ticker list from `sector` or explicit `tickers`.
2. Print plan (which tickers, which date, how many phases).
3. For each ticker, run pipeline. On any phase failure, log to `daily/{DATE}/{TICKER}/errors.log` and continue.
4. After all tickers in a sector, run `sector-comparator` (peer group) or `watchlist-digest` (serenity / tw_unassigned).
5. Final summary: print sector ranking table to user (top 3 BUY, any SELL, top contrarian).

## Cost

- Per scanned ticker: 4 analysts + 1 evidence-shadow (haiku)
- Per full run: 2×rounds debaters + trader + risk-conservative (sonnet), research-manager (opus), portfolio-manager (fable)
- Per sector: 2 comparator calls (opus) or 1 screen + 1 digest

## Measuring it

`pipeline/outcomes/peer_excess.py` → `PEER_REPORT.md` (refreshed by GitHub Actions). KPI = 20-day return minus
own peers, by pipeline version. Pre-registered v3 verdict: judged only after 60 independent BUY cards over ≥ 8
weeks; pass = CI95 lower bound > 0; fail = mean ≤ 0. Do not tune prompts on fewer cards than that.

## Rate limiting

Between tickers: `sleep 3` to be polite to yfinance.

## Date discipline

Always pass `DATE` to each subagent and tell it to treat any data dated after `DATE` as unknown. Default `DATE = $(date +%Y-%m-%d)`.

## When user invokes

If user types something like:
- "scan semi" → run sector=semi
- "analyze NVDA AMD MU" → tickers=NVDA,AMD,MU
- "run trading-scan power" → sector=power

Confirm the ticker list + date with the user before starting (since it spawns many subagents).
