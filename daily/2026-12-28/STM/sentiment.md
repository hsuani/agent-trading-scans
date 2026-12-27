# Sentiment — STM as of 2026-12-28

資料來源狀態：Yahoo 系列端點 (yf insider、major_holders 更新) 連線遭 proxy 403，Reddit 與 StockTwits 直接抓取失敗 (Reddit 拒絕存取；api.stocktwits.com DNS 無法解析)，因此散戶社群面以 serenity 推文與 WebSearch 聚合結果替代，信心偏低。

## Analyst consensus

依 `yf STM rec_summary` 回傳 (14 位分析師)：**11 buy (含 2 strongBuy) / 3 hold / 0 sell**。

| 期間 | strongBuy | buy | hold | sell | 買進類合計 |
|---|---|---|---|---|---|
| 0m (當期) | 2 | 9 | 3 | 0 | 11 |
| -1m | 2 | 9 | 3 | 0 | 11 |
| -2m | 2 | 7 | 5 | 0 | 9 |
| -3m | 1 | 7 | 6 | 0 | 8 |

- 近 3 個月買進類由 8 增至 11，持有由 6 降至 3，無任何賣出評等，趨勢為評等轉強。
- `yf STM recommendations` 回傳內容與 rec_summary 相同，未提供個別升降評等明細 (upgrade/downgrade 逐筆紀錄) → DATA_UNAVAILABLE。
- 目標價：WebSearch 彙整 MarketBeat (2026-12-11) 12 個月平均目標價約 **70 USD**，較當時約 41 USD 股價有約 70% 上行空間 (19 筆評等，Moderate Buy)。個別券商調整幅度 → DATA_UNAVAILABLE。
- 數據衝突：Investing.com 同期彙整為 8 buy / 7 hold / 0 sell (14 位)，與 yf 的 11/3/0 不一致，原因可能是各平台評等映射與更新時點不同。本報告以 yf 為主，衝突於此註記。

## Retail social

- **Reddit (r/wallstreetbets、r/stocks)**: DATA_UNAVAILABLE。兩個 search.json 端點皆拒絕存取，無法取得貼文樣本、分數與情緒傾向。
- **StockTwits**: DATA_UNAVAILABLE。api.stocktwits.com 無法解析，依規則不重試。
- **X / serenity 推文 (@aleabitoreddit, serenity/serenity.json, 產生於 2026-12-27 13:06)**:
  - 帶 $STM cashtag 的推文在 tweets 清單中僅 1 則 (2026-12-27 04:48)，內容引述 STM 總裁對中國雷射競爭的看法，強調西方超大規模資料中心 (hyperscaler) 的光學連接供應安全為首要任務；主旨其實是 SIVE.ST 作為西方雷射來源的論述，STM 屬於引述與佐證角色。
  - sentiment 欄位：近期 4 次提及 (pos 1 / neg 1 / neu 2)，timeline [1, -1, 0, 0]，最新標記 neutral。負面那則不在目前 tweets 清單內，無法核對內容。
  - 該帳號同時被列為 force_full 與 new_picks，代表其對 STM 的關注度上升，但提及次數低 (4 次)，不屬高頻討論。
- **WebSearch 聚合 (2026-12-14 至 12-28 前後)**：多數來源描述情緒「分歧」：分析師仍偏多，但股價於 2026 年 11 月下旬大跌 (Fox Business 顯示 11/24 單日 -8.67%)，RSI(14) 約 43 偏弱，Simply Wall St 稱 2026 年波動很大；Benzinga 選擇權情緒於 2026-09 偏負面 (資料較舊)。
- **Buzz 量級**：無法取得與基準期的提及數比較，僅能描述 serenity 對 STM 的 4 次提及，屬低量級。 → 量化比較 DATA_UNAVAILABLE。

- **Themes**
  1. 光學/雷射供應鏈：西方光源來源稀缺，STM 被視為受惠的一環 (serenity 推文論述)。
  2. 股價修正與技術面偏弱：大跌後是否反彈為主要爭論 (WebSearch 來源)。
  3. 分析師目標價大幅高於市價：多方以估值空間論述。

## Insider activity

Net 6mo: DATA_UNAVAILABLE (`yf STM insider` 回傳空清單，且 Yahoo 端點被 proxy 擋下，無法判斷是「無交易」還是「抓取失敗」，故不以 0 計)。
Notable: DATA_UNAVAILABLE

Ownership snapshot (`yf STM major_holders`)：
- 內部人持股約 0.017%
- 機構持股約 15.7%，機構數 668 家
- 僅為單一時點快照，無歷史序列，無法判斷集中度趨勢 → 機構持股變化趨勢 DATA_UNAVAILABLE。

## Net sentiment score

Composite: **偏多 (信心：低至中)**
- 分析師面偏多且近 3 個月持續轉強 (無賣出評等，持有減少)，為主要多方依據。
- 散戶面無法完整量測。serenity 樣本偏少且多為光學供應鏈的側面引述，不足以代表散戶整體情緒。
- 技術面與近期股價表現偏弱，與分析師評等形成張力，但這屬於價格面而非情緒面資料，僅作背景註記。

Divergence flag: **否 (無法判定)** — 因散戶社群 (Reddit、StockTwits) 皆無資料，無法確認散戶傾向是否與分析師相反。serenity 的 STM 提及整體與分析師偏多方向一致，但樣本量太小，不作為分歧或一致的確認依據。

SENTIMENT REPORT COMPLETE
