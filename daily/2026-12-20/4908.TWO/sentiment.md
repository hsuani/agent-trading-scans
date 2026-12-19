# Sentiment — 4908.TWO (前鼎) as of 2026-12-20

> 資料可得性總結：分析師評等與內部人交易的 yf 查詢回傳空值（Yahoo 相關網域遭 proxy 403 阻擋）；Reddit 與 StockTwits 無法連線；僅能取得公開網頁搜尋的零星資訊。本報告信心偏低，結論以「資料不足，暫列中性」為主。

## Analyst consensus
資料不可得。`rec_summary` 與 `recommendations` 皆回傳空陣列，無法統計 buy / hold / sell 分布，也無法確認近期升降評等與目標價變動。WebSearch 未找到任何券商或分析師對 4908 的目標價或評等資料（搜尋結果只有股價、財報與籌碼頁面）。

## Retail social
- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的 search.json 皆無法連線，無法抽樣討論串，也無法判斷散戶語調。
- StockTwits / X: StockTwits 因網域無法解析（api.stocktwits.com 不在本次 session 允許網域內）而未能讀取；X 無直接資料。
- PTT / Mobile01: 搜尋未找到 2026 年 12 月的股版討論串，無法判斷討論量與語調。
- 聲量（定性）: 無法量化。僅有的背景是 9/1 櫃買中心將 4908 列為注意股（最近六個營業日累積漲幅 46.52%），顯示該股在 2026 年下半年有過劇烈價格波動，此類期間通常伴隨較高討論量，但本次未能實際驗證。
- Themes: 公開財經頁面將前鼎題材描述為受惠 CPO 外置光源，但此為題材說明而非散戶語調，不計入 tilt。
- Retail tilt: 無法判定（mixed / 資料不足）。

## Insider activity
Net 6mo: 資料不可得。`insider` 工具回傳空陣列，Yahoo 內部人交易頁亦無法讀取。WebSearch 找到 Goodinfo「申報轉讓」與「董監持股」頁面的連結，但摘要中沒有具體申報明細，無法計算 6 個月淨買賣金額，也無法辨識 CEO / CFO 或其他董監的交易。

持股結構（yf `major_holders`，資料日期未標示）:
- 內部人持股比例 insidersPercentHeld: 44.18%（內部人持股比例偏高，屬於股權集中）
- 機構持股比例 institutionsPercentHeld: 0.82%
- 機構持股占浮動股數 institutionsFloatPercentHeld: 1.47%
- 機構家數 institutionsCount: 3

解讀: 機構持股比例極低，且只有 3 家機構，代表籌碼以內部人與散戶為主。流通股比例小，價格易受少數資金影響。以上數值來源不明確、日期未知，需以後續資料核對。

## Ownership shifts
無法判斷趨勢。只有單一時點快照（見上），沒有季度機構持股變化資料，無法確認集中度是增加或減少。

## 價格與資料一致性備註
各來源的近期股價差異很大，無法確認當前價位：
- nstock 頁面：2026-12-08 收盤附近 139.0 元（單日上漲 6.92%）
- Yahoo 股市搜尋摘要：2026/07/17 約 138 元
- Investing.com 搜尋摘要：2026-10-25 約 197.00 元，52 週區間約 68.70 至 312.50 元

上述日期與數字彼此不一致，本報告不以任何單一價格作為結論依據。
營收與獲利（僅供背景，未經交叉驗證）：2026 年 10 月營收約 0.93 億元（TWD，年增約 47.42%）；2026 年第三季 EPS 約 0.79 元（TWD）。

## Net sentiment score
Composite: **neutral（信心：低）**

依據：
- 分析師面：無資料，無法給出傾向。
- 散戶面：Reddit、StockTwits、PTT 皆無法取得有效樣本，無法判斷語調。
- 內部人面：無交易資料，無法判斷淨買賣方向。
- 籌碼面：機構參與極低，內部人持股高，屬於結構性特徵，本身不構成多空訊號。

唯一可確認的訊號是 2026 年下半年股價劇烈波動（含注意股處置），屬於高波動、高不確定性的背景，而非方向性情緒。

Divergence flag: **否（無法判定）**。因為分析師與散戶兩側皆無有效資料，無法判斷兩者是否反向。

## 後續補查建議
1. 於 session 網路設定允許 `query2.finance.yahoo.com` / `tw.stock.yahoo.com` 相關網域後，重跑 `rec_summary`、`recommendations`、`insider`。
2. 允許 `api.stocktwits.com` 與 `www.reddit.com` 後，補抓散戶樣本。
3. 直接查 公開資訊觀測站 的董監事持股申報，取得 6 個月內的實際買賣金額與申報人職稱。
4. 以 Mobile01 股版、PTT Stock 版搜尋「前鼎」或「4908」，補充台股散戶語調。

SENTIMENT REPORT COMPLETE
