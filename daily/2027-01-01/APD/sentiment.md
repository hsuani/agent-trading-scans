# Sentiment — APD as of 2027-01-01

資料說明：Yahoo 端點（yf 工具）部分連線被代理 403，但 `recommendations`、`rec_summary`、`insider`、`major_holders` 仍有回傳快取資料。Reddit 與 StockTwits 依指示未重試，視為 DATA_UNAVAILABLE。網路搜尋結果多為 2025 年 12 月舊聞，已僅作歷史背景，不計入現況數字。

## Analyst consensus

單位：分析師家數（個）

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 | 買方合計 (SB+B) |
|---|---|---|---|---|---|---|---|
| 當期 (0m) | 5 | 11 | 8 | 0 | 0 | 24 | 16 |
| -1m | 4 | 11 | 9 | 0 | 0 | 24 | 15 |
| -2m | 4 | 11 | 8 | 0 | 0 | 23 | 15 |
| -3m | 4 | 11 | 7 | 0 | 0 | 22 | 15 |

當期結論：24 家中 16 家買方（約 67%），0 家賣方。近三個月買方家數由 15 增至 16，Hold 在 7 至 9 之間波動，未見賣方評級。

Recent moves（個別券商異動，yf 工具未提供逐家歷史，以下來自網路搜尋，屬次級來源）：
- Argus Research 目標價由 $316 上調至 $329，維持 Buy（2026-09-09，Benzinga 頁面）。
- KeyBanc 首次覆蓋，評級 Sector Weight（2026-09-11，Benzinga 頁面）。
- RBC Capital 維持 Buy，目標價 $341（2026-05-05，Investing.com）。
- 2026 年 12 月以後的個別評級異動：DATA_UNAVAILABLE。

目標價：各來源平均目標價不一致，Benzinga 約 $329、TipRanks 約 $327.69、Fintel 約 $352，後兩者日期不明。Barchart 另列 23 家（14 Strong Buy、1 Moderate Buy、8 Hold），與 yf 的 24 家結構不同，本報告以 yf 為主。

2025 年 12 月的降目標價事件（Argus 降至 $265、Deutsche Bank 降至 $255、Wells Fargo 降評）屬於一年前舊資料，不納入現況判斷。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE（端點被封鎖，未重試）。
- StockTwits：DATA_UNAVAILABLE（端點被封鎖，未重試）。
- X / 新聞討論：本次搜尋未找到 2026 年 12 月的散戶意見文章，無法取得可靠的情緒傾向。
- 提及量（相對於一般水準）：DATA_UNAVAILABLE。
- 散戶傾向：DATA_UNAVAILABLE（無法判定偏多、偏空或混合）。
- 主題：DATA_UNAVAILABLE。

## Insider activity

以 2026-07-01 至 2027-01-01 的六個月窗口計算，公開市場交易（不含無償配發與贈與）：

單位：USD M

| 日期 | 內部人 | 職位 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-12-04 | Melissa N. Schaeffer | CFO | 賣出 @ $320.15 | 2,383 | 0.76 |
| 2026-11-16 | Kurt Lefevere | Officer | 賣出 @ $316.86 | 450 | 0.14 |

- 六個月淨買入：$0.00M
- 六個月賣出合計：$0.91M（2 筆）
- 淨額：約 -$0.91M（淨賣出）

窗口外參考（不計入上列統計）：2026-02-12 Mantle Ridge（10% 以上持股者）賣出約 $19.94M，為 2026 上半年最大一筆，但已超出六個月窗口。2026-05-01 CFO 賣出約 $0.82M，亦在窗口外。

Notable：
- CFO Schaeffer 在 2026 年 12 月與 5 月各有一筆賣出，為近期最明顯的內部人賣出訊號。
- CEO Menezes 最近一筆紀錄為 2025 年 12 月的股票授予，窗口內無公開市場買賣紀錄。
- 窗口內無任何內部人公開市場買入。
- 交易性質（例行、事前交易計畫或其他）：DATA_UNAVAILABLE，工具未提供。

## Ownership shifts

- 機構持股比例：約 94.6%（流通股約 94.7%）
- 機構家數：2,255
- 內部人持股比例：約 0.09%
- 集中度趨勢：DATA_UNAVAILABLE（工具只提供單一時點快照，無歷史比較）。

## Net sentiment score

Composite：**偏多 (bullish)，信心中低**
- 分析師面：偏多。買方占 67%、無賣方、買方家數近三個月小幅增加。信心中高，但資料源有差異（yf 與 Barchart 家數不同），目標價來源皆未標註確切日期。
- 內部人面：小幅偏空。六個月內僅有約 $0.91M 公開市場賣出、零買入，且集中在 CFO 與一名官員，金額相對公司規模不大，但方向一致。
- 散戶面：無資料（DATA_UNAVAILABLE），無法納入綜合評分。

因此綜合分數主要由分析師共識支撐，散戶與機構持股趨勢缺口使整體信心降低。

Divergence flag：**無法判定（DATA_UNAVAILABLE）**。散戶傾向缺失，無法檢查散戶與分析師是否方向相反。內部人面（小幅淨賣）與分析師面（偏多）方向不一致，可作為後續追蹤重點，但不足以單獨判定分歧。

SENTIMENT REPORT COMPLETE
