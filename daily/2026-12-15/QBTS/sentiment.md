# Sentiment — QBTS as of 2026-12-15

> 資料時點注意: 今日 (系統日期) 為 2026-12-14, 本報告 as-of 日期為 2026-12-15 (次日)。分析期間可用資料止於 2026-12-14 (yfinance 快取 `_refreshed_at` = 2026-12-14T09:47 UTC)。12-15 當日盤中/收盤資料尚未存在, 本報告未引用任何 12-15 之後的資訊。

## Analyst consensus
18 家分析師: 1 Strong Buy / 14 Buy / 3 Hold / 0 Sell / 0 Strong Sell (yfinance `rec_summary` 快取, period 0m)。
- **% BUY (含 Strong Buy)**: 15/18 = 83.3%; 嚴格 Buy: 14/18 = 77.8%
- **近 3 個月評級變化**: Hold 數由 −3m 的 2 家增至 0m 的 3 家, Buy 數維持 14 家, 無賣方評等。顯示有一家由 Buy 轉 Hold 或新增 Hold 的小幅降溫, 但未出現 Sell 評等。
- **目標價**: yfinance 快取內無個別目標價變化明細。WebSearch 摘要提到共識目標價約高於現價 92%, 但來源無日期, 僅作參考, 不採信為正式數字。
- **press 數字差異**: 部分 press 摘要寫 "14 of 16 Buy", 與 yfinance 的 18 家計數不同 (統計口徑差異), 本報告以 yfinance 為準。
- **近期新聞 (WebSearch)**: Jefferies 曾以 Buy 首次覆蓋 (日期待確認); 12 月前一個月 press 摘要記錄 0 家降評、1 家升評。

## Retail social
- **Reddit (r/wallstreetbets, r/stocks)**: 本次依任務規定僅用 WebSearch, 未直接抓取 Reddit JSON。WebSearch 未回傳 r/wallstreetbets 相關串文, 無法確認該社群 12 月的具體討論, 本項為**資料缺口 (soft-fail)**。
- **StockTwits**: 未直接抓取 (同上, 軟失敗); 無可靠的 bullish/bearish 訊息比例。
- **X / 社群摘要 (Quiver Quantitative AI 彙整, WebSearch)**: 社群討論集中於 Qubits26 大會的商業化進展 (Advantage2 系統出售、總部遷至 Boca Raton 佛州)。摘要原文傳達的意思為 "D-Wave Quantum dominated conversations on social media following its standout announcements" (摘要語句, 非原始貼文)。
- **Retail buzz 量 (定性)**: 中等偏高。QBTS 為量子運算族群的高關注標的, 但 WebSearch 無法提供可比的提及數量, 無法給出量化計數。
- **Retail tilt**: 混合 (mixed), 略偏多頭敘事但帶有明顯懷疑。
- **主要主題 (Themes)**:
  1. **商業化進展 (多方)**: Qubits26 公告、Advantage2 出售被解讀為商業化已出現跡象。
  2. **技術路線質疑 (空方)**: 量子退火 (quantum annealing) 技術路線過去即受批評, 被部分留言重提。
  3. **財報不如預期 (空方)**: press 指出最近一季 EPS 與營收同時低於分析師預期 (yfinance 快取: 2026-11-10 季報 EPS −0.13 vs 估 −0.10, 驚喜 −30%)。
  4. **估值與散戶擁擠 (空方)**: 部分評論認為股價與基本面脫節, 屬散戶/日內交易熱門股。
  5. **股價表現與訴訟 (中性偏空)**: press 指 2026 年內股價大幅回落 (YTD 約 −59%, 以 press 為準、未經行情驗證); TradingView 相關貼文提及 2026-12-15 為一項證券詐欺集體訴訟的關鍵期限。
- **代表性情緒樣本 (≤15 字, 摘要句)**: "Enthusiasts highlighted these as proof of surging commercial traction" (摘要, 非原文貼文)。

## Insider activity
**6 個月窗口 (2026-06-15 ~ 2026-12-15, 依 yfinance `insider` 快取計算)**:
- 公開市場買入 (Purchase): **0 筆, $0.00M**
- 公開市場賣出 (Sale): **4 筆, $6.68M**
- **淨額: −$6.68M (淨賣出)**

**明細 (公開市場賣出)**:
| 日期 | 人員 | 職位 | 金額 (USD M) |
|---|---|---|---|
| 2026-06-15 | MARKOVICH JOHN M | CFO | 6.25 |
| 2026-06-15 | GHAI ROHIT | Director | 0.36 |
| 2026-07-20 | AMES SOPHIE C | Officer | 0.05 |
| 2026-09-08 | DILULLO JOHN DAVID | Director | 0.02 |

- **窗口邊界敏感度**: 扣除 06-15 CFO 大宗賣出, 淨額約 −$0.43M, 結論仍為淨賣出但規模小。
- **窗口外重要交易**: CEO BARATZ ALAN E 於 2026-06-08 賣出 $17.97M (另有同日 option conversion), 位於 6 個月窗口之外, 但仍屬近期大額 insider 減持訊號。
- **非市場交易 (award / grant)**: CEO 2026-04-30 股票獎勵 753,941 股 (USD 0); 董事於 06-04、08-13、09-18 有獎勵股。不計入買賣淨額。
- **解讀**: 高階主管 (CEO/CFO/GC) 在 2025 年底至 2026 年中持續有大額賣出, 且 6 個月內無任何公開市場買入。此為偏空的 insider 訊號。部分交易可能與 10b5-1 預定計畫或股權歸屬有關, 但快取資料未標示計畫屬性, 無法確認。

## Ownership shifts (institutional)
- **機構持股比例**: institutionsPercentHeld 54.8%; institutionsFloatPercentHeld 56.0%; 持有機構 702 家; insidersPercentHeld 2.2%。
- **最新申報期 (2026-09-30) 前 9 大機構合計股數**: 約 1.112 億股, 較前期推估約 +0.66% (近乎持平, 微幅淨增)。
- **個別機構**: BlackRock −5.2%, Vanguard PM −0.5%, Vanguard CM +4.1%, UBS −4.8%, Geode +2.6%, State Street +1.2%, Van Eck +77.1%, Goldman Sachs +37.8%, Bank of America −16.2%。上升 6 家、下降 4 家。
- **NORGES BANK**: 2026-06-30 申報, 持股增加 (pctChange 約 +2716%, 由極低基數起算, 數字不具可比性)。
- **流向判讀**: 機構流向**近乎中性, 微幅淨流入**; 被動指數基金持股大致穩定, 主動/量化機構有增有減。

## Net sentiment score
**Composite: NEUTRAL (信心: 中等)**

| 維度 | 傾向 | 權重理由 |
|---|---|---|
| 分析師共識 | 偏多 (強) | 83% 含 Strong Buy, 0 Sell, 但 Hold 近期增加 |
| Retail 社群 | 混合, 略偏多敘事但有明顯質疑 | Reddit/StockTwits 未取得直接資料, 信心降低 |
| Insider | 偏空 | 6 個月 $6.68M 淨賣出, 0 筆買入 |
| 機構流向 | 中性 (微幅淨流入) | 前 9 大持股合計近乎持平 |

- **Divergence flag: 是 (部分分歧)** — 分析師明顯偏多, 但 insider 為淨賣出, 散戶對財報與技術路線持懷疑態度。分歧方向為「專業/券商偏多 vs 內部人與散戶偏保守」, 與常見的「券商偏多、散戶追捧」不同, 值得後續 bull/bear 辯論核對。
- **信心限制**: Reddit、StockTwits 直接資料缺失; 目標價數字來源不明; 行情資料為 12-14 快取, 非 12-15 即時資料。
- 本報告僅呈現情緒與共識事實, 不提供交易建議。

## Metrics table (as of 2026-12-15, 資料至 2026-12-14)

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 分析師評級總數 | 18 | 家 (yfinance rec_summary) |
| Strong Buy / Buy / Hold / Sell / Strong Sell | 1 / 14 / 3 / 0 / 0 | 家 |
| **Analyst consensus % BUY (含 Strong Buy)** | **83.3%** | 15/18 |
| Analyst consensus % BUY (嚴格 Buy) | 77.8% | 14/18 |
| Analyst consensus % HOLD | 16.7% | 3/18 |
| Hold 家數變化 (3 個月) | +1 (2 → 3) | 家 |
| Insider 6mo 公開市場買入 | 0.00 | USD M, 0 筆 |
| Insider 6mo 公開市場賣出 | 6.68 | USD M, 4 筆 |
| Insider 6mo 淨額 | −6.68 | USD M (扣除 06-15 CFO 大宗後約 −0.43) |
| **Institutional flow direction (前 9 大, 2026-09-30)** | **近乎持平, +0.66% 股數 (中性, 微淨流入)** | % 股數變化 |
| 機構持股比例 | 54.8% | % of shares outstanding |
| 持有機構家數 | 702 | 家 |
| Insider 持股比例 | 2.2% | % |
| 社群 retail 買賣傾向 | 混合 (略偏多敘事, 有懷疑) | 定性 |
| Retail buzz 量 | 中等偏高 | 定性, 無可比計數 |
| 下次財報 | 2027-02-25 (預估 EPS −0.06) | 日期 / USD per share |
| 綜合情緒 | **Neutral (中等信心)** | — |
| Divergence flag | **是 (部分)** | 分析師 vs insider / 散戶 |

SENTIMENT REPORT COMPLETE
