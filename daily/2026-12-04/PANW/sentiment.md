# Sentiment — PANW as of 2026-12-04

> 今天系統日期為 2026-12-03，本報告以指定的 as-of 2026-12-04 撰寫。晚於 2026-12-04 的資料一律視為未知。

## Analyst consensus

- 評級分布（yfinance `rec_summary`，最新一期 0m）：Strong Buy 10 / Buy 33 / Hold 9 / Sell 1 / Strong Sell 1，共 54 家。合計 Buy 系 43 / Hold 9 / Sell 系 2。
- 近四期趨勢（0m → -3m）：Buy 系 43 → 43 → 42 → 42；Hold 9 → 10 → 12 → 11；Sell 系 2 → 1 → 1 → 2。Hold 在 -2m 達高點後回落，整體仍偏多。注意：yfinance 的 `rec_summary` 與 `recommendations` 回傳值相同，且無日期標記，期別對應日期無法精確確認。
- 目標價（yfinance `info`，51 家有目標價）：平均 412.12 USD，最高 510 USD，最低 190 USD。`info` 快照的現價為 404.58 USD，但快照日期未標示，與其他來源價位無法對齊，請勿用於時點判斷。
- 近期評級變動（網路搜尋，yfinance `recommendations` 工具沒有逐筆升降評等紀錄）：
  - KeyBanc 於 2026-11-13 升評至 Overweight，目標價 380 USD。該行表示股價近一個月下跌約 20%，並以約 322.66 USD 的水準計算約 18% 上行空間。
  - Phillip Securities 升評為 Buy，日期不明，時間點在 FQ1 2027 財報後。
  - 另有一則未標日期的報導，指 BofA 降至 Neutral，理由是帳單（billings）不如預期，並提到 billings 低於估計約 50M、全年 billings 指引下修約 200M。此項未能確認是否為 2026-11 的事件，列為待驗證。
  - 2025 年舊事件（HSBC 於 2025-11-20 降至 Reduce，後升至 Hold）不列入本期判斷。
- 財報日：XTB 報導指 2026-11-18 為季報公布日。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：WebFetch 遭拒（無法連線 www.reddit.com），本次無法取得貼文樣本與情緒傾向。軟性失敗，未取得資料。
- StockTwits：api.stocktwits.com 無法解析（DNS 失敗，屬於 session 網路白名單問題），本次無法取得訊息量與多空標籤。軟性失敗。
- X / 新聞聊天（網路搜尋，多為非當期資料）：
  - AltIndex 估計 Reddit 提及量約每日 20 則，高於近期平均。其 Reddit 單一平台情緒分數為 65/100（標示 neutral），混合情緒分數 78/100（標示 bullish）。這些為自動產生的數值，且日期不明。
  - StockTwits 歷史紀錄多為 2024 至 2025 年，曾多次出現「極度看多」，2025 年 6 月則曾為 bearish（42/100）。
  - 新聞標題反映的散戶敘事：「Retail Stays Upbeat」（即使遭降評，散戶仍樂觀）、「AI security bet」（AI 安全題材）、「Wall Street price-target hikes after earnings beat」（財報後目標價上調）。
- 主要主題（依可取得的新聞推估，信心低）：AI 安全題材、財報後目標價調整、billings 與指引是否下修、估值偏高的爭論。
- 散戶傾向：偏中性至偏多，樣本不足，信心低。

## Insider activity

6 個月窗口：2026-06-04 至 2026-12-04（yfinance `insider` 工具）。

- 公開市場買進：0 筆、$0M。
- 公開市場賣出：19 筆，合計約 $51.5M（已排除 Stock Award 與 Gift 等無現金流項目）。
- 依人員彙總賣出金額（USD）：
  - William D. Jenkins Jr.（President）約 $19.9M，主要集中於 2026-11-02 與 11-04。
  - James J. Goetz（Director）約 $13.1M，於 2026-06-12、09-17 兩次大額賣出。
  - Dipak Golechha（CFO）約 $12.2M，其中 2026-09-24 約 $10.8M。
  - John P. Key（Director）約 $3.0M。
  - Joshua D. Paul（Officer）約 $1.5M，多為小額定期賣出。
  - Aparna Bawa（Director）約 $1.5M。
  - Helle Thorning-Schmidt（Director）約 $0.2M。
- 最近一筆：Joshua Paul 於 2026-11-20 以約 358.67 USD 賣出 1,100 股（約 $0.39M）。
- 歷史參照（窗口外）：CEO Nikesh Arora 於 2026-03-27 以約 147 USD 公開買進，金額約 $10.0M，為近期少數的內部人買進。
- 10b5-1 計畫與否：資料未標示，無法判斷。
- 解讀：窗口內以核心高管與董事賣出為主，無買進，淨賣出約 $51.5M，偏空，但多數屬於既有持股的獲利了結，無法單從金額判斷看法。

## Ownership shifts

- 機構持股比例 84.4%，機構數 4,093 家（yfinance `major_holders`）。內部人持股 0.66%，空單占流通股 2.46%（`info`）。
- 機構持股（yfinance `inst_holders`，報告期 2026-09-30）：FMR 持股增加約 58.9%（季增），Invesco 增約 6.3%，Vanguard 增約 0.4%，State Street 增約 0.2%，Morgan Stanley 減約 5.8%。
- 數據疑慮：`inst_holders` 的 pctHeld 欄位（如 BlackRock 80.3%）與一般 13F 比例不符，疑為工具欄位定義差異，未經驗證前不宜作為集中度依據。

## Net sentiment score

- 綜合：中性偏多（neutral-to-bullish），信心低至中。
  - 分析師面（權重高，資料較可靠）：偏多。43/54 買進、平均目標價高於 `info` 快照現價。但持有與賣出系家數有小幅上升。
  - 內部人面：偏空。6 個月淨賣出約 $51.5M，無買進。
  - 散戶面：中性偏多，證據薄弱（Reddit / StockTwits 無法取得，僅有自動產生的指標與過期文章）。
  - 機構面：持股穩定、部分機構加碼，中性偏多。
- 分歧旗標：
  - 散戶 vs 分析師：否（兩者方向大致相同，但散戶面證據不足，判斷信心低）。
  - 內部人 vs 分析師：是。分析師偏多，內部人持續淨賣出，兩者方向相反。
- 資料缺口與未確認事項：
  1. 近一個月價格走勢（約 -20%）與 `info` 快照價 404.58 不一致，需確認快照日期。
  2. BofA 降評與 billings 指引下修的日期未確認，可能與 2026-11-18 財報相關。
  3. Reddit 與 StockTwits 未取得即時資料。
  4. 缺少逐筆評級升降歷史（`recommendations` 僅回傳彙總計數）。
