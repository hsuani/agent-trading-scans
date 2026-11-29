# Sentiment — AMZN as of 2026-11-30

注意事項: 系統日期為 2026-11-29, 任務指定 as-of 為 2026-11-30 (晚於系統日期一天)。內部人資料最新只到 2026-11-24, 新聞與搜尋結果多數未標日期, 以下結論以可取得的最新資料為準。

## Analyst consensus

62 家: 14 strong buy / 45 buy / 3 hold / 0 sell / 0 strong sell。買方比例約 95%, 沒有賣方評等。

近四個月趨勢 (rec_summary):

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 |
|---|---|---|---|---|---|
| 本月 (0m) | 14 | 45 | 3 | 0 | 62 |
| -1m | 16 | 43 | 2 | 0 | 61 |
| -2m | 16 | 44 | 2 | 0 | 62 |
| -3m | 16 | 46 | 2 | 0 | 64 |

Recent moves: 工具只回傳彙總家數, 沒有逐筆升降評等紀錄, 因此無法確認具體升降。最近一個月 Hold 由 2 增為 3, Strong Buy 減 2、Buy 增 2, 屬小幅偏向保守, 不是評等轉向。網路搜尋提到 Phillip Securities 由 accumulate 升至 buy, 目標價 $330 (日期不明); Oppenheimer 維持 Outperform (日期不明)。搜尋摘要的家數 (57 家, 50 Strong Buy) 與 Yahoo 彙總不一致, 以工具數字為準。

## Retail social

- Reddit: 直接抓取失敗 (WebFetch 回報 www.reddit.com 無法存取), 無法取得 r/wallstreetbets 與 r/stocks 的即時貼文量與傾向。
- StockTwits / X: StockTwits API 因網域無法解析而失敗 (api.stocktwits.com 需在工作階段網路設定中允許)。X 無直接資料。
- 搜尋補充 (日期多不明, 可信度低): 一則 r/wallstreetbets 裁員相關貼文據報有約 2,744 upvotes / 406 comments, 偏空; 一則 r/stocks 的 Trainium3 討論偏多 (242 upvotes), 兩者多半是 2025 年底的文章, 不代表 11 月情況。
- 聲量: 無法量化, 無法與平常基準比較。
- 傾向: 無法確認, 目前只能判定「混合, 信心低」。
- 主要主題 (來自新聞與搜尋): AI 資本支出 (報導提及 2026 年資本支出約 $220B)、AWS 與自研晶片 (Trainium3)、裁員、Q3 財報後股價反應、內部人大量賣出。

## Insider activity

6 個月窗口 (2026-05-30 至 2026-11-30), 以美元計:
- 買入: $0.0M (無公開市場買入紀錄)
- 賣出: $383.6M (約 1.35M 股), 其中 Bezos 單筆 $346.5M 佔九成以上; 扣除 Bezos 約 $37.1M
- 淨額: 約 -$383.6M (含 Bezos); 約 -$37.1M (不含 Bezos)

主要人員 (6 個月, 賣出, 以美元計):

| 人員 | 職位 | 筆數 | 股數 | 金額 (USD M) |
|---|---|---|---|---|
| Jeffrey P. Bezos | 董事 / officer | 1 (2026-08-03) | 1,209,649 | 346.5 |
| Andrew R. Jassy | CEO | 2 (2026-08-21, 11-23) | 40,000 | 10.3 |
| David A. Zapolsky | officer | 2 | 30,860 | 7.9 |
| Matthew S. Garman | officer | 2 | 29,082 | 7.5 |
| Douglas J. Herrington | officer | 10 | 26,206 | 6.8 |
| Brian T. Olsavsky | CFO | 2 | 12,344 | 3.2 |
| Shelley L. Reynolds | officer | 2 | 4,686 | 1.2 |
| Daniel P. Huttenlocher | 董事 | 1 | 783 | 0.2 |

Notable:
- Bezos 2026-08-03 以 $286.41 賣出 1,209,649 股 (金額已核對: 股數 × 價格 ≈ $346.5M)。另有兩筆 stock gift (2026-08-26 及 11-13, 合計約 1.19M 股, 無金額), 屬非現金轉移。
- Jassy 與 CFO Olsavsky 的賣出股數在 2 月、5 月、8 月、11 月的同一週重複出現 (Jassy 每次 20,000 股; Zapolsky 約 15,400 股; Garman 約 14,500 股), 形態接近排程或計畫性賣出。此資料無法確認是否為 10b5-1 計畫。
- 11-20、8-21 等日期另有多筆無價格的 officer 紀錄, 多半為 RSU 歸屬或扣繳, 待確認, 未計入金額。
- 本月 (11-23/24) 賣出價格約 $251.5–261.5。

## Ownership shifts

- 內部人持股 8.86%; 機構持股 69.07% (流通股中 75.79%); 機構數 7,996 家。
- 只有單一時點快照, 無法判斷集中度趨勢。

## Net sentiment score

Composite: neutral (信心: 低)

- 分析師: 偏多 (95% buy 以上, 無 sell, 近期 hold 小幅增加)
- 內部人: 偏空 (6 個月淨賣出, 但 Bezos 單筆佔大部分, 扣除後仍以 Jassy 與高階主管的定期賣出為主)
- 散戶: 無法確認 (Reddit 與 StockTwits 皆失敗, 僅有未標日期的零散搜尋結果)

Divergence flag: yes (部分)。分析師偏多與內部人淨賣出方向相反, 但散戶傾向無法驗證, 因此無法確認是否三方向皆分歧。

資料缺口: Reddit、StockTwits 皆無資料; 分析師逐筆升降評等歷史未取得; ownership 無趨勢資料。建議補抓後再更新。本報告不含交易建議。

SENTIMENT REPORT COMPLETE
