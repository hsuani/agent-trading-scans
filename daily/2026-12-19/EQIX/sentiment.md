# Sentiment — EQIX as of 2026-12-19

資料時效說明: yf 即時 feed 因 Yahoo 端點 403 失敗, 本次全部取自 yf 快取 (屬正常 fallback)。Reddit / StockTwits 直接抓取未執行, 改用 WebSearch 取得間接資訊。所有引用資料日期均不晚於 2026-12-19。

## Analyst consensus

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 當期 (0m) | 7 | 22 | 4 | 0 | 0 | 33 |
| -1m | 6 | 23 | 5 | 0 | 0 | 34 |
| -2m | 6 | 24 | 5 | 0 | 0 | 35 |
| -3m | 5 | 23 | 6 | 0 | 0 | 34 |

當期分布: 29 buy (含 Strong Buy) / 4 hold / 0 sell, 買進比例約 88%。過去三個月 buy 類數量持平 (28 → 30 → 29 → 29), hold 由 6 降至 4, 評級小幅往上調, 沒有賣出評級。

近期動作:
- Barclays 於 2026-12-15 由 Equal Weight 升至 Overweight, 目標價 $1,164 (來源為 Quiver Quant 摘要, 單一來源, 未交叉驗證)。
- Benzinga 頁面顯示 JMP Securities / Stifel / TD Securities 三家平均目標價 $1,089.33 (僅為三家樣本, 非完整共識)。
- Raymond James 2026-05 曾升至 Strong Buy 的說法僅見於鏡像網站, 來源品質低, 標為未驗證。
- 目標價歷史序列: DATA_UNAVAILABLE (yf 本次未回傳 price target 歷史)。

## Retail social

- **Reddit**: 未找到 r/wallstreetbets 直接相關主題串。第三方 mention 追蹤器 (autobound, 日期不明) 顯示過去 7 日約 45 則提及, 較前 7 日 +96%, 情緒約中性, 提及多出現在 r/stocks 等一般投資社群, 主題多與 AI 基礎設施概念股一起被討論。與基準 (baseline) 的比較: DATA_UNAVAILABLE。
- **StockTwits**: 本次無法取得當期 bull/bear 比例 (頁面僅見導覽列)。AltIndex 估計單日約 9 則提及, 資料只到 2026-03, 粉絲數約 2,985, 屬低聲量。
- **X / 其他**: SentiSense 2026-11-08 的 30 日情緒判讀為 bullish, 其中新聞與 Reddit 偏多、X 偏空。TipRanks 投資人情緒標示 Very Positive。
- **聲量等級**: 整體偏低至中等 (定性判斷)。散戶聲量沒有可靠的歷史基準, 無法量化。
- **Themes**:
  1. AI 互連樞紐 (interconnection hub) 定位, 被視為 AI 基礎設施受惠者。
  2. 預訂量加速與利潤率擴張是多方主要論點。
  3. 估值偏高: Webull 引述 P/E 約 69.5 倍, 遠高於產業平均, 是主要空方論點。
  4. 2026-12-14 SEC 申報 $750M senior notes 發行, 屬融資事件, 本身不代表情緒方向。

代表性情緒 (引述 ≤15 字, 來源為摘要而非原文):
- 「AI 時代的互連樞紐」(多方, 摘要引用)
- 「估值 P/E 69.5 倍, 情緒轉弱即有下行風險」(空方, 摘要引用)

## Insider activity

資料取自 yf 快取, 6 個月窗口 = 2026-06-19 至 2026-12-19。

Net 6mo: $0.00M buys, $5.46M sells (9 筆有價成交; 另有 3 筆無價格紀錄, 見下)。

| 日期 | 內部人 | 職稱 | 股數 | 金額 (USD M) | 性質 |
|---|---|---|---|---|---|
| 2026-08-03 | Christopher B. Paisley | Director | 4,000 | 4.08 | 賣出 @ $1,019.28 |
| 2026-08-18 | Christopher B. Paisley | Director | 125 | 0.14 | 賣出 @ $1,103.58 |
| 2026-08-20 | Kurt Pletcher | Officer | 135 | 0.15 | 賣出 @ $1,075.50 |
| 2026-09-02 | Michael Shane Paladin | Officer | 203 | 0.21 | 賣出 @ $1,008–1,018 |
| 2026-09-04 | Michael Shane Paladin | Officer | 307 | 0.32 | 賣出 @ $1,035.01 |
| 2026-11-06 | Kurt Pletcher | Officer | 198 | 0.20 | 賣出 @ $1,014.18 |
| 2026-11-16 | Kurt Pletcher | Officer | 135 | 0.14 | 賣出 @ $1,041.36 |
| 2026-12-02 | Kurt Pletcher | Officer | 78 | 0.08 | 賣出 @ $1,001.79–1,021.17 |
| 2026-12-02 | F. Abdel Raouf | Officer | 155 | 0.16 | 賣出 @ $1,001.79–1,021.17 |

- 無價格紀錄的 3 筆: 2026-09-01 Paladin 510 股、2026-12-01 Pletcher 182 股、2026-12-01 Abdel Raouf 364 股。交易性質 (如授予、稅款代扣或公開市場) DATA_UNAVAILABLE, 不計入上述金額。
- 窗口外的重要紀錄 (僅供背景): 2026-06-02 CEO Adaire Fox-Martin 賣出 2,935 股, 約 $3.10M (@ $1,052–1,062), 不計入 6 個月合計。
- 角色結構: 最大金額來自 Director (Paisley, 約 $4.22M, 佔窗口內賣出約 77%); 其餘為 Officer (Pletcher、Paladin、Abdel Raouf)。窗口內無 CEO 或 CFO 的有價交易。
- 資料差異: Quiver 摘要稱過去 6 個月內部人交易 120 筆, 皆為賣出、0 筆買進, 筆數與 yf 快取明顯不同, 兩來源口徑不一致, 以 yf 明細為準。

## Ownership shifts

- 內部人持股比例: 0.29% (yf)。
- 機構持股比例: 101.04% (yf institutionsPercentHeld), 浮動股口徑 101.34%。超過 100% 屬資料口徑問題 (可能重複計算), 不可直接採信。
- 機構數量: 1,999 家 (yf institutionsCount)。
- 機構持股趨勢: DATA_UNAVAILABLE (yf 僅回傳單一快照, 無歷史序列, 無法判斷集中度是增加或減少)。

## Net sentiment score

**綜合判斷: 偏多 (bullish-leaning), 信心中低。**

| 面向 | 判讀 | 權重說明 |
|---|---|---|
| 分析師共識 | 偏多 (29/33 buy, 近期 Barclays 升評) | 資料完整, 高權重 |
| 內部人交易 | 偏空 (窗口內 $5.46M 賣出, 0 買進) | 集中於少數人, 常見為計畫性出售, 中權重 |
| 散戶社群 | 中性偏多 (新聞/Reddit 偏多, X 偏空, 聲量低) | 樣本弱, 低權重 |
| 第三方情緒指標 | 偏多 (SentiSense, TipRanks) | 時點不一致, 低權重 |

**Divergence flag: 是 (部分分歧)。** 分析師與內部人方向相反 (分析師偏多, 內部人淨賣出)。散戶與分析師方向大致一致偏多, 但 X 端偏空, 散戶面資料不足以判定是否反向。

**資料限制**: 散戶聲量與 StockTwits 當期數據缺失; 機構持股趨勢缺失; 內部人 3 筆交易性質不明。上述缺口會降低信心, 未填入任何推測數值。

SENTIMENT REPORT COMPLETE
