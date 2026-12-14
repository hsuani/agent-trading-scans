# Sentiment — 6830.TW (汎銓) as of 2026-12-14

資料狀態摘要: 分析師評等僅 1 筆 (覆蓋極低); 內部人交易 DATA_UNAVAILABLE; Reddit 與 StockTwits 無法取得 (見各節); 散戶語料以新聞與行情網站替代, 置信度低。

## Analyst consensus
1 strongBuy / 0 buy / 0 hold / 0 sell (yfinance rec_summary, period 0m, 無日期欄位)。
歷史評等變動 (recommendations): 工具回傳僅當期一筆, 無歷史升降評等紀錄, 無法判斷近期 upgrade/downgrade。目標價 (target price) 資料: DATA_UNAVAILABLE。
解讀: 樣本數 1 家, 不足以代表市場共識; 此欄位只能作為「幾乎無覆蓋」的訊號, 不宜當作機構多頭共識。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE。WebFetch 對 www.reddit.com 回報無法存取, 本次未取得任何貼文樣本、分數或多空傾向。
- StockTwits: DATA_UNAVAILABLE。api.stocktwits.com 在本環境無法解析 (DNS 失敗), 需於 session 網路設定中允許該網域後才能重試。
- PTT 股票版 / 股吧: WebSearch 未找到 2026-12 的相關討論串, 無法引用網友原文。
- X / 新聞鏈: WebSearch 僅回傳新聞與行情頁面, 未見具代表性的社群貼文。
- 聲量 (buzz volume): 無直接計數。以新聞密度判斷, 11 月營收創高與 12 月初大漲後曾有多篇財經報導, 聲量屬「相對升高但未達爆量」的定性判斷, 置信度低。
- 行情側訊號 (非社群, 僅供參考): 12/3 盤中成交價 NT$398.5, 單日 +9.93%, 外資當日買超, 10 日累計約 +14.7% (來源為 nstock / Goodinfo 快照)。另一 Goodinfo 快照顯示連 5 跌、累計 -33.76%, 但該快照日期不明, 無法確定時序, 不採信為 12/14 狀態。Wantgoo 紀錄 2026/11/23 因第 1 款注意股, 最近六個營業日累積跌幅 40.71%。兩組價格快照時序不一致, 需以行情終端為準。
- Themes (從新聞與公司揭露歸納, 非社群原文):
  1. AI 晶片 / 先進封裝 / 先進製程故障分析需求 (公司稱 11 月營收 NT$2.76 億, 年增 33%)。
  2. 矽光子 (silicon photonics) 與 CPO 業務商業化, 被視為新成長動能。
  3. 注意股與現金增資 / 可轉債帶來的稀釋與波動疑慮。
  4. 獲利波動: 2025 全年稅後淨損 NT$3,667 萬 (EPS -0.71), 2026 Q3 EPS 1.56 (nstock 資料), 財報評分偏低 (Goodinfo 34/100 vs 平均 50)。

## Insider activity
Net 6mo: DATA_UNAVAILABLE。yfinance insider 工具回傳空陣列, 無法判定 CEO/CFO 或其他董監的買賣金額。
補充說明 (非內部人市場交易): 2026 現金增資 6,000 千股、每股定價 NT$500, 募資總額約 NT$30 億 (約 30 億 = 6,000 千股 × NT$500), 其中 75% 由原股東按持股比例認購、15% 保留員工、10% 公開申購。此為增資認購, 不應與二級市場內部人買賣混為同一訊號。董監事申報轉讓明細需至公開資訊觀測站 (MOPS) 確認。

## Ownership shifts
- insidersPercentHeld: 21.2%
- institutionsPercentHeld: 9.7% (float 口徑 12.3%)
- institutionsCount: 9
- 趨勢 (時間序列): DATA_UNAVAILABLE。工具僅回傳當期快照, 無季度變化。
- 解讀: 機構持股比例低、家數少, 籌碼以內部人與散戶為主, 股價對少數資金流向敏感度可能較高。

## Net sentiment score
Composite: **neutral** (置信度 低)。
- 分析師側: 偏多但樣本僅 1 家, 權重極低。
- 內部人側: 無資料, 不計入。
- 散戶側: Reddit / StockTwits 無資料; 新聞與行情呈現營運面正向 (營收創高、矽光子題材), 但伴隨注意股、增資稀釋與財報評分偏低, 情緒分歧明顯。
- 綜合: 營運敘事偏多, 籌碼與風險面偏空或謹慎, 缺乏可量化的社群樣本, 因此綜合判定為中性, 置信度低。

Divergence flag: **無法判定 (DATA_UNAVAILABLE)**。無散戶樣本可與分析師 (1 家偏多) 比對傾向。若日後取得 Reddit / StockTwits 資料, 再重新評估。

## 資料來源與限制
- yfinance (pipeline/tools/yf): recommendations, rec_summary, insider, major_holders。Yahoo 端點出現 403 (query2.finance.yahoo.com, guce.yahoo.com, fc.yahoo.com), cookie/crumb 失敗, 但工具仍回傳快取資料。
- WebSearch 新聞來源: money.udn.com, ec.ltn.com.tw, ctee.com.tw, nstock.tw, goodinfo.tw, wantgoo.com, uanalyze.com.tw, wantrich.chinatimes.com, fubon-ebrokerdj 公告頁。
- 本報告所有金額以 NT$ 表示: 營收以億元計 (NT$2.76 億), 增資以億元計 (NT$30 億); 未與 B / M 混用。

SENTIMENT REPORT COMPLETE
