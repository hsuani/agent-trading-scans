# Sentiment — ALB as of 2026-12-11

## Analyst consensus
22 家覆蓋：2 strongBuy / 12 buy / 8 hold / 0 sell / 0 strongSell（買進系 14 家，約 64%；持有 8 家，約 36%；無賣出評等）。
近 3 個月走勢：-3m 為 3 SB / 10 B / 9 H，目前為 2 SB / 12 B / 8 H，買進系家數持平至略增（10+3=13 → 12+2=14），強買評等減少 1 家、一般買進增加 2 家，持有減少 1 家，整體偏向略微樂觀，但變動幅度小。
近期個別升降評（upgrade / downgrade）與目標價變動：DATA_UNAVAILABLE（recommendations 工具僅回傳月度彙總計數，無逐筆評等紀錄）。
網路搜尋補充（非當日工具輸出，僅作參考，日期不明）：近期提及 RBC Buy 與 Citi Hold 的目標價，但無法對應到 2026-12-11 當日資料，本報告不採用其數字。

## Retail social
- Reddit：DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 公開 JSON 端點在本沙盒被阻擋，依規定未重試；WebSearch 亦未找到相關討論串。
- StockTwits / X：StockTwits API 本次未取得（主機封鎖，依規定不重試）。WebSearch 找到一則 StockTwits 新聞稿，描述某次 Deutsche Bank 升評後散戶情緒曾短暫「極度樂觀」，但該文日期不明，無法計入本日訊號。
- 網路評論區（Seeking Alpha、Investing.com）片段：偏空與謹慎的舊帖居多，例如質疑鋰價復甦與資金轉向稀土題材，時間點多為 2025 至 2026 年前期，代表性有限。
- 聲量（buzz volume）：無法量化，依現有來源判定為「低可見度」，不能推論為熱度高或低。
- 散戶傾向：無法定論（mixed / 資料不足）。
- 主要主題（僅依可取得片段）：鋰價是否觸底回升、儲能需求、資本支出調整、大宗鋰價波動風險。

## Insider activity
統計窗口：2026-06-11 至 2026-12-11。
- 6mo 買入：$0（窗口內無公開市場買進）。
- 6mo 賣出：約 $3.01M，共 1 筆。CEO Jerry Kent Masters 於 2026-05-15 賣出 16,393 股，價位 183.12–184.52（該筆日期位於窗口起點附近，依 yf 資料計入）。
- 其他窗口內交易皆為 0 成本的股票獎勵（Stock Award），包括 COO Mark Mummert、Eric Norris、Autumn Gagarinas、Max Hood 等 officer，以及多位 director 的年度或季度授予。這些屬於薪酬性質，不視為買入訊號。
- 2026-03-12 CEO 有 $5.0M 贈與（Gift）與 2026-03-10 的 $2.0M 賣出，均在窗口之外，僅供背景參考。
- 注意：yf 內最新一筆內部人交易為 2026-09-14 的獎勵，資料時效可能落後，窗口內無法確認 2026 年 9 月後是否有其他申報。

Notable: Jerry Kent Masters（CEO）、2026-05-15、賣出約 $3.01M。

## Ownership shifts
- 機構持股：yf 回傳 institutionsPercentHeld 約 102.2%，數值超過 100%，屬資料來源重複計算問題，不能直接解讀為機構持股過半以上；機構家數約 1,244 家。
- 內部人持股：約 0.2%。
- 機構持股趨勢（季度變化）：DATA_UNAVAILABLE，僅有單一時點快照。
- 結論：集中度無法判斷趨勢，僅知機構覆蓋廣、內部人持股低。

## Net sentiment score
Composite：**偏中性（neutral），信心低**。
- 分析師面：偏多（14 買進系 / 8 持有 / 0 賣出），且近期略微增加買進家數。
- 內部人面：偏空或中性（6 個月內無買入，唯一公開市場交易為 CEO 賣出）。
- 散戶面：資料不足，無法評分。
- 綜合理由：分析師偏多與內部人無買入抵消後，整體落在中性；缺少散戶與逐筆評等資料，信心只能列為低。

Divergence flag: **否（無法判定）**。散戶資料缺失，無法確認散戶傾向是否與分析師傾向相反。若日後取得散戶資料，可再以此欄重新評估。

## 資料限制
- Yahoo 相關端點（fc / query2 / guce）與 cnyes 在本沙盒被 proxy 阻擋，yf 皆以 repo cache 回傳，屬正常情況。
- 價格資料本報告不採用：網路搜尋結果之間的 ALB 價位差異很大（例如約 US$81.50 與約 US$93.27 並存），來源日期不一致，無法判定當日價格，故本報告不引用任何股價數字。
- 本報告未給出交易建議。

SENTIMENT REPORT COMPLETE
