# Sentiment — MOD (Modine Manufacturing) as of 2026-12-16

資料可信度提示：本次 Reddit、StockTwits 幾乎無可用內容；分析師評等的結構化資料（pipeline yf）與網路彙整頁面互相矛盾；Yahoo 相關端點在沙盒內被 403 阻擋，走快取。下列結論信心偏低，請把數字當作方向性參考。截止日 2026-12-16，之後的資訊一律視為未知。

## Analyst consensus

結構化快取（pipeline `rec_summary`，無逐家券商明細）：

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 當期 (0m) | 0 | 1 | 8 | 0 | 0 | 9 |
| -1m | 1 | 9 | 0 | 0 | 0 | 10 |
| -2m | 1 | 9 | 0 | 0 | 0 | 10 |
| -3m | 1 | 7 | 0 | 0 | 0 | 8 |

目前快取顯示 9 家中 8 家為 Hold，前一個月還是 10 家中 10 家偏多。一個月內從偏多翻成幾乎全 Hold，幅度很大，可能是真實評等下修潮，也可能是資料源分類或更新時點不一致。`recommendations` 指令回傳內容與 `rec_summary` 相同，沒有逐筆評等變動明細，因此無法確認是哪幾家券商下修。

網路資料（undated 彙整頁，互相衝突）：
- MarketBeat：「Moderate Buy」，平均目標價約 $314.29。
- Benzinga：平均目標價約 $263（12 家）。
- Wall Street Zen 於 2026-07-25 由 buy 降為 hold。
- Zacks 於 2026-04 降為 hold。Weiss Ratings 為 C（Hold）。

近期目標價變動：
- KeyCorp 2026-07-30：目標價由 $370 降至 $280，維持 Overweight。
- B. Riley 2026-07-30：目標價由 $340 降至 $305，維持 Buy，理由為毛利壓力與估值倍數收縮。
- Simply Wall St（時間為 2026-11）：稱分析師目標價下修 27% 至 $211 並伴隨降評，同時下修營收預估。此數字與上方其他目標價差距很大，未能向券商原報告核實。

小結：目標價在 7 月大幅下修，之後的評等資料方向偏負，但各來源對「目前評等分布」說法不一。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：本次以 WebSearch 查詢，未取得任何 MOD 相關討論串內容。無法評估 tilt。
- StockTwits：情緒儀表頁面未顯示實際多空比例，僅有登入提示。無法評估。
- X / 網路聊天：Quiver Quant 的 AI 摘要指出 MOD 在 X 上是熱門話題，語氣為「興奮與謹慎並存」，並提及過去股價波動大。此摘要非原始貼文統計，樣本量不明。
- TipRanks 顯示 investor sentiment 為 Very Positive，但其基礎是投資組合持有者而非社群貼文，不應視為散戶情緒。
- 聲量（buzz volume）：無法與歷史基準比較。以網路可見度判斷屬中低，主要討論集中在財經新聞彙整站。
- 主要主題（由 WebSearch 摘要歸納，非原始貼文）：
  1. 資料中心（data center）題材：冷卻設備擴產、資產出售後的「純資料中心」重新評價敘事。
  2. 估值與股價波動：股價自 2026 年中高點明顯回落，市場在意是否已反映利空。
  3. 公司更名：2026-11-16 新聞稿提及公司改名為 Modexus Solutions（完整內容被截斷，未能核實，也可能影響後續以 MOD 代號查詢的連續性）。

## Insider activity

查詢區間：2026-06-16 至 2026-12-16（近 6 個月）。

| 日期 | 內部人 | 職位 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-06-01 | Eric S. McGinnis | Officer | 賣出 | 38,082 | 10.86 |
| 2026-06-01 | Arthur Laszlo Jr | Officer | 賣出 | 900 | 0.27 |
| 2026-06-16 | Eric D. Ashleman | Director | 賣出 | 15,000 | 4.33 |
| 2026-06-18 | Brian Jon Agen | Officer | 賣出 | 38,282 | 11.30 |
| 2026-06-18 | Eric S. McGinnis | Officer | 賣出 | 1,020 | 0.30 |
| 2026-09-10 | Brian Jon Agen | Officer | 行權後賣出 | 4,306 | 0.78 |

6 個月淨額：買入 $0.0M（0 筆）；賣出約 $27.8M（6 筆）。淨額為 -$27.8M。

說明：
- 區間內無任何公開市場買進。
- CEO Neil Brinker 在區間內無公開市場賣出；快取中其最近一筆大額賣出為 2025-12-02（約 $5.1M），已超出 6 個月窗口。
- CFO Michael Lucareli 最近一筆大額賣出為 2026-02-17（約 $4.3M），也在窗口之外。
- 2026-05-20 與 2026-05-26 的股票獎勵（grants）屬於無現金流的薪酬發放，已排除於淨額之外。
- 賣出價格區間約 $280–300（6 月），9 月一筆約 $180。若價格數據正確，代表 6 月至 9 月股價有顯著回落。
- 是否屬於 10b5-1 預定計畫無法從本次資料判定。
- 解讀：內部人賣出集中在 6 月，且金額相對集中於 Agen 與 McGinnis。方向明確偏空，但缺乏交易計畫資訊，強度應打折。

## Ownership shifts

- insidersPercentHeld：約 1.96%。
- institutionsPercentHeld：快取值為 100.7%，超過 100%，明顯是資料計算或重複計算問題，不可直接使用。
- institutionsCount：約 750 家。
- 無歷史季度持股變化，無法判斷機構集中度趨勢。

## Net sentiment score

- 分析師面：偏中性，方向轉弱。結構化快取顯示 7 至 10 月間評等明顯由偏多轉向 Hold，目標價 7 月大降。網路彙整仍有 Moderate Buy 標籤，兩者衝突。
- 散戶面：無可用數據，無法評分。
- 內部人面：偏空。6 個月內 0 筆買進、6 筆賣出、約 $27.8M，集中在高階與董事。
- 綜合：**偏空（bearish-leaning）**，信心 **低**。主要依據為內部人淨賣出與目標價下修趨勢，分析師資料衝突限制了信心。

Divergence flag: **無法判定**。散戶 tilt 缺失，無法比較與分析師 tilt 是否反向。若後續補到可靠散戶數據，應重新評估。

資料缺口與後續建議：
1. 取得逐家券商評等變動（upgrade/downgrade 明細），確認 0m 的 1 buy / 8 hold 是否為真實下修。
2. 核實 Modexus Solutions 更名與 MOD 代號的關係。
3. Reddit 與 StockTwits 在此沙盒內無法存取，需於可連線環境補充散戶數據。
4. 確認 Agen、McGinnis 的交易是否屬於 10b5-1 計畫。

SENTIMENT REPORT COMPLETE
