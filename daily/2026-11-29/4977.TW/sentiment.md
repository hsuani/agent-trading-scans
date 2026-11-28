# Sentiment — 4977.TW (眾達-KY) as of 2026-11-29

> 資料完整度警示：本次只取得有限資料，多數來源失效或過期。最新可取得的市場資料約停在 2026 年 10 月，並非 11 月。

## Analyst consensus
資料不可得。`yf rec_summary` 與 `yf recommendations` 皆回傳空陣列（Yahoo cookie/crumb 取得失敗，ConnectionError）。
- 唯一的外部線索：Investing.com 頁面顯示共識「中立」，但僅 1 位分析師（持有），12 個月目標價 132 元，較當時股價低約 4.7%。該頁面日期不明，參考價值極低。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：兩個 JSON 端點皆無法連線。本來源未取得任何樣本，無法判斷聲量與傾向。
- StockTwits：api.stocktwits.com 無法解析（ENOTFOUND）。
- X / 新聞聊天：WebSearch 結果以公司公告與行情頁為主，沒有可辨識的散戶討論樣本。
- 聲量：無量化資料，無法與平常水準比較。
- 傾向：無法判定（樣本為零）。
- Themes（從公告與報導間接可見的議題，非散戶討論）：
  - 115 年現金增資（2026-09 公告股款收足與新股上市掛牌）
  - 馬來西亞檳城子公司購廠（2026-03 董事會決議，總價 MYR 7,000 萬）
  - 3 月股價劇烈波動，曾被列為注意股，當日單日漲停至 187 元
  - 9 月本益比約 50 倍（依來源），估值偏高是可能的討論焦點

## Insider activity
Net 6mo：資料不可得。`yf insider` 回傳空陣列。無法判定近 6 個月的 CEO / CFO 或其他董監事買賣方向與金額。不可將空值解讀為「無內部人交易」。

## Ownership shifts
`yf major_holders` 僅有部分欄位：
- insidersPercentHeld：9.16%
- institutionsPercentHeld：1.08%（institutionsCount 5）
- 警示：法人持股 1.08% 對台股上市公司明顯偏低，疑為資料來源缺漏或單位定義差異，本次不採用其絕對值做結論。
- 補充：WebSearch 找到 3 月法人買超約 2,808 張（外資買超約 2,994 張，自營商賣超約 186 張），屬早期數據，不代表近況。

## Price context（用於解讀，非情緒指標）
- 2026-03-13：單日漲停至 187 元。
- 2026-09-14：收盤 167 元。2026-09-23：收盤 185 元。
- 2026 年 10 月：連續 3 日下跌，累計 -16 元（-8.38%）。
- 現金增資規模：115 年約 3.38 億元，占當年股本形成 37.19%。稀釋效應與增資後籌碼消化是近期可觀察的主要變數。

## Net sentiment score
Composite：**neutral（信心：低）**
- 分析師面：無有效樣本（單一分析師中立，且資料日期不明）。
- 散戶面：無樣本。
- 內部人面：無資料。
- 股價面（間接）：自 9 月後偏弱，10 月連跌，但這是價格行為，不是情緒量測。

Divergence flag：**無法判定**。缺乏分析師或散戶任一側的有效傾向，無法確認兩者是否背離。

SENTIMENT REPORT COMPLETE
