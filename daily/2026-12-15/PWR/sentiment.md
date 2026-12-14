# Sentiment — PWR (Quanta Services) as of 2026-12-15

資料來源: `pipeline/tools/yf.py` 即時 Yahoo 端點全部 403 (proxy 阻擋), 全部改用 `prices/yf/PWR.json` 快取 (2026-12-14 09:47 UTC 刷新)。Reddit / StockTwits 依指示改用 WebSearch, 未取得原始貼文。

## Analyst consensus

快取 `rec_summary` (0m) 共 32 家: Strong Buy 1 / Buy 25 / Hold 5 / Sell 0 / Strong Sell 1, 買方合計 26 家 (約 81%), 持有 5 家 (約 16%), 賣方 1 家 (約 3%)。`info` 欄位 numberOfAnalystOpinions 為 30, 與分項加總 32 不一致, 以分項為準。recommendationMean 1.44 (strong_buy 區間)。

目標價 (USD): 平均 769.78 / 中位數 800.00 / 最高 967 / 最低 420。以現價 596.07 計, 平均目標價隱含上行約 +29%, 中位數約 +34%。

近期評等變化: 計數趨勢由 -2m 30 家 (買 24 / 持有 4) 至 0m 32 家 (買 26 / 持有 5), 買方家數小幅增加。WebSearch 提及 KeyBanc 於 2026-08-07 升評為 Overweight、目標價 807 (未經原始頁面核實)。

## Retail social

- Reddit: 未找到 PWR 相關 WSB 討論串, 聲量為 DATA_UNAVAILABLE。
- StockTwits: DATA_UNAVAILABLE。
- X / NLP 指標: AltIndex 彙整社群情緒顯示 100/100 看多分數 (機器生成指標, 更新日期不明)。Fintel 2026-12-07 分析師情緒分數 67.36。
- 主要主題: (1) AI 資料中心 / 電力基礎建設受惠者 (看多); (2) 估值偏高 (Trailing P/E 約 54 倍); (3) 受 AI 基礎建設類股系統性波動牽動。
- 聲量相對基準: 無法量化, 定性判斷為中低。

## Insider activity

6 個月窗口 (2026-06-15 至 2026-12-15) 內無公開市場買入或賣出紀錄。
- 窗口外背景 (供脈絡參考): 2026-05-05 CEO Earl Austin Jr. 出售 155,992 股 (約 $120.2M)；2026-05-04 Paul Nobel (Officer) 出售約 $3.0M；2025-11 群聚出售 (GC、Gerald Ducey、董事等)。
- 內部人持股 0.67%。

## Ownership shifts

- 機構持股 91.06%, 機構數 2,571 家, 內部人 0.67%。
- 2026-09-30 13F: 指數型加碼 (BlackRock +1.5%、Vanguard CM +0.4%)；主動型減碼 (JPMorgan -25.4%、Peconic -14.3%、FMR -16.4%)。
- 判讀: 指數與被動資金小幅增持, 部分主動型機構同季明顯減碼, 結構上分歧。

## 價格與基本面快照 (快取)

- 現價 596.07 USD; 前收 598.57; 52 週區間 408.36–788.75; 距 52 週高點約 -24%。
- 市值約 $89.8B。
- Trailing P/E 53.9x、Forward P/E 27.4x。
- 最近一季 (2026-10-29 公布) EPS 6.06 vs 預估 5.03, 超出 +20.5%。下次財報 2027-02-18。
- 空頭比率 3.0%。

## Net sentiment score

- 分析師面: 偏多, 信心高 (81% 買方, 平均目標價高於現價約 29%)。
- 散戶面: 偏多但信心低 (NLP 指標正面, 但無原始貼文驗證)。
- 內部人面: 中性 (6 個月窗口內無市場交易, 5 月 CEO 大額出售屬窗口外負面訊號)。
- 機構面: 中性偏分歧。
- 綜合: **偏多 (bullish), 信心中等**。

Divergence flag: **否**。散戶與分析師皆偏多。

## Metrics table

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 買方評等家數 | 26 / 32 | 約 81% |
| 持有家數 | 5 / 32 | 約 16% |
| 賣方評等家數 | 1 / 32 | 約 3% |
| recommendationMean | 1.44 | 1 = Strong Buy |
| 平均目標價 | 769.78 | USD |
| 中位數目標價 | 800.00 | USD |
| 目標價隱含上行 | +29.1% | 相對現價 |
| 現價 | 596.07 | USD |
| 距 52 週高點 | -24.4% | 高點 788.75 |
| 市值 | 89.8 | USD B |
| 6 個月內部人淨買賣 | $0 | 窗口內無交易 |
| 機構持股比率 | 91.06% | % |
| Trailing / Forward P/E | 53.9x / 27.4x | 倍 |
| 最近一季 EPS 超出預估 | +20.5% | 2026-10-29 |
| 空頭比率 | 3.0% | % |
| 綜合情緒 | 偏多 | 信心中等 |
| 分歧旗標 | 否 | 散戶與分析師同向 |

SENTIMENT REPORT COMPLETE
