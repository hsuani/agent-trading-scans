# News — CRWV as of 2026-11-30

注意事項（先看）:
- 資料截止: 系統日期為 2026-11-29，任務 DATE 為 2026-11-30。本報告只採計 2026-11-29 (含) 以前的資訊，之後一律視為未知。
- yf news 端點失敗: `pipeline/tools/yf CRWV news` 回傳 CONNECT tunnel 403 (Yahoo 網域被 agent proxy 政策拒絕)。依規定不重試、不繞過，改用 WebSearch 補足。`yf CRWV info` 成功，但來源為 cache (cached_at 2026-11-29)，價格時點不明確。
- 價格資料互相衝突: 不同來源對 11 月份價位說法不一，下表以可交叉比對的數字為準。

## Top company-specific headlines (last 14d)
- 2026-11-10 — Q3 2026 財報: 營收 $3.66B (YoY +168%)，每股虧損 $1.27，淨虧損 $709M；FY26 營收指引上調至 $13.0–13.3B (原 $12.4–13.2B 區間)，年化營收 run-rate 指引 $20–21B，調整後營業利益指引 $1.275–1.375B；2026 年底 backlog 約 $132.5B。(SiliconAngle, investinglive, pulse2, 247wallst 等彙整). Impact: bullish。營收與指引超預期，但虧損仍大。
- 2026-11-11 — 財報後股價大漲 24.7%，收 $60.77，市值約 $33.5B。(Kalkine, WebSearch 彙整). Impact: bullish。短期情緒反轉，但之後全數回吐。
- 2026-11-11 — Bloomberg 報導 (經二手來源轉述): 規劃 ≥$4B 投資等級 (IG) 貸款，主辦行 Morgan Stanley、MUFG，利率 7–7.5%，約為無擔保債券殖利率 (14.21%) 的一半。擔保品來源說法不一 (GPU/Meta 合約 vs 投資等級客戶)。(aiweekly, fourweekmba). Impact: bullish。融資成本下降，但細節未經一手確認。
- 2026-11-12 — 股價跌 6.9%，同步於 NVDA 相關股賣壓。(WebSearch 彙整). Impact: bearish。板塊連動。
- 2026-11-12/13 — NBIS 財報後大跌 14%，CRWV 跟跌約 10%，收近 $54.57。(Webull, Stocktwits). Impact: bearish。同業 (neocloud) 的前瞻指引拖累情緒。
- 2026-11-13 — StockStory 報價 $52.54，較 52 週高點 $137.98 低約 62%。(StockStory). Impact: bearish (價格資訊)。
- 2026-11-19 — 盤中大漲 8.4% 至 $51.84，無公司公告解釋。(WebSearch 彙整). Impact: neutral。屬雜訊，不採計為基本面訊號。
- 背景 (非 14 天內): 2026-09-16 公布 multi-rack NVIDIA Vera Rubin NVL72 叢集部署，已於 9 月公告，不算新聞。Impact: neutral。
- 資訊缺口: 未找到 11-20 至 11-29 之間的公司層級公告 (無 CEO/CFO 異動、無法規或訴訟新聞)。yf info 的 price 44.15 (+3.7%) 顯示股價在 11-13 至 11-26 之間又續跌，但無法對應到具體事件。

## Sector macro
- 2026-11 (政治) — 美國期中選舉後，民主黨獲勝的可能性引發對 AI 資料中心的監管收緊擔憂 (AP 2026-11-17 報導)。Impact on 雲端/AI 基礎設施: bearish 風險偏高，但尚未有具體法案。
- 2026-12-08 至 12-09 — FOMC 會議 (含新經濟預測)。Fed 官員近期 (10 月) 有提及 AI 資本支出推升通膨 (Seeking Alpha 彙整，來源品質低)。Impact on neocloud: 若偏鷹，高槓桿與再融資成本敏感的 CRWV 承壓。
- 信用利差 — 科技板塊 IG 利差自 2025 年底起相對大盤擴大約 50bp (S&P Market Intelligence)。Impact: bearish。融資成本上升，直接衝擊 CRWV 的債務滾動。
- 超大型雲端資本支出 — 2026 年 AMZN/GOOGL/MSFT/META/SpaceX(含 xAI) 合計資本支出上限約 $828B (Fortune 彙整)；UBS 預估 AI 資本支出 2027 年再增 33% 至約 $1.2T，但 neocloud 佔比不到 10%。Impact: bullish 需求面，但 CRWV 的客戶集中度與 neocloud 份額需另外評估。
- 供應鏈/NVDA 領導層 — NVDA 由 interim CEO Colette Kress 主持首季財報 (11-17 盤後公布)，董事會新增國安與貿易合規委員會。Impact: mixed。GPU 供應與客戶情緒的不確定性上升。
- 2026-11-05 市場事件 — NVDA 單日 -9.3%，據報 S&P 500 當日 -4.4%，歸因於選後資料中心放緩擔憂。(WebSearch 彙整，數字可信度低，待一手確認). Impact: bearish。

## Peer signals
- NBIS — Q3 2026 營收 $980.8M (優於預期)，但 2026 指引偏軟且資本支出計畫擴大，股價 -14% (11-12 前後)。2026 年初至今 NBIS 漲幅遠高於 CRWV (來源為無日期文章，數字僅供參考)。
- IREN — 同日下跌 7%；資料中心交付延遲為共同風險。
- NVDA — 11-05 單日 -9.3%；11-17 盤中大幅擺盪後收近平盤；財報後反應分歧 (來源互相矛盾)。
- AMD — 11-17 盤中由 +1.6% 轉 -4.7%，收跌 0.2%，AI 股同步震盪。

## Forward calendar (next 14d)
- 2026-12-02 — 美國 11 月非農就業報告 (FOMC 的輸入資料)。Expected impact: 利率預期波動，對高槓桿 AI 基礎設施股為主要宏觀變數。
- 2026-12-08 至 12-09 — FOMC 決議與新經濟預測。Expected impact: 偏高風險事件，影響 CRWV 融資成本與估值。
- 未確認 — CRWV $4B+ IG 貸款的定價/交割公告，原報導稱「下一週」完成，目前無一手確認。Expected impact: 若如期完成，有助於短期融資風險緩解。
- 不在窗口內 — CRWV 下一次財報預估 2027 年 2 月 (非 14 天內)。
- 未找到 — CRWV 特定產品發布、解鎖、股東會或其他公司事件。

## Net read
過去 14 天 (11-15 至 11-29) 的 CRWV 公司層級資訊以 11-10 財報為主，基本面面向是「營收與指引上調、融資成本下降」的正面訊號，但淨虧損仍大 (Q3 EPS -1.27)，TTM 自由現金流約 -$19.6B，總債務本金約 $47.5B、流動性約 $9.84B，這使得股價對利率與融資條件極度敏感。財報後的 24.7% 反彈在一週內被同業 NBIS 財報與 NVDA 相關賣壓完全回吐，之後股價持續下探 (yf cache 價位 $44.15，與 11-11 收盤 $60.77 相比下跌約 27%)。宏觀面則是利率/信用利差偏緊、期中選舉後的監管風險、以及 12 月 FOMC 的不確定性。整體新聞標的偏向「mixed 偏空」，幅度中等：正面基本面與融資利多被板塊風險與價格趨勢抵消。資料可信度注意: 價格與部分數字來源衝突，yf news 端點未能取得，11-20 至 11-29 的公司事件覆蓋有缺口。

NEWS REPORT COMPLETE
