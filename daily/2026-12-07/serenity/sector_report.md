# Watchlist digest — serenity as of 2026-12-07

來源說明: 這 8 檔標的並非同業群組,而是今日被 Serenity(@aleabitoreddit)在社群貼文中提及的名單 —— 4 檔因提及次數達 force_full 門檻被強制跑完整流程(SIVE.ST、AXTI、NBIS、JBL),另外 4 檔則是當日出現在貼文 cashtag 中、但 Phase-1 正向評分未達 ≥3/5 門檻而僅留在 Phase-1 階段(CRWV、AMZN 之外的 IREN、ANT;AMZN 則以 3/5 通過進入完整流程)。經以 `pipeline/tools/universe.py --group` 查詢,8 檔皆未落在任何既有 PEER_GROUPS 之中(primary group = none),彼此之間不是同業,互相比較沒有意義。
本表**不排名**,標的之間不是同業。

| Ticker | 入選原因 / 訊號 | 我方結論 | Conviction | 關鍵催化劑 | 關鍵風險 | 既有 primary group |
|--------|----------------|----------|-----------|-----------|---------|-------------------|
| SIVE.ST | Serenity 12 次提及;CEO 增持 463,930 股申報、CW 雷射短缺敘事 | HOLD/AVOID(0% NAV,條件觸發後僅 0.4% NAV 試探性 LONG) | L | 2027-01-15 條件單截止;2027-02-25 Q4 財報 | 技術面三線死叉未解,內線調查、增資稀釋風險未定量 | none |
| AXTI | Serenity 6 次提及;CIG/Casela 擴大雷射供應承諾、估值 $1.275B 敘事 | HOLD(條件式 LONG,觸發前僅 call spread,保費上限 0.25% NAV) | M | 12/16 Northland 投資會議;2027-02-18(估)財報 | MOFCOM InP 出口許可 2026-08 後無新公告;56.1% 毛利率僅一季達標 | none |
| NBIS | Serenity 轉述 Musk 談大型 GPU 集群租金上漲,列為 GPU 雲服務商利好對象 | HOLD/AVOID(現股 0%;僅限 ≤0.5% NAV 條件式 put spread) | L(避免新多單為 M) | 12/8-9 FOMC;12/10 Oracle 財報;12/11 Nasdaq-100 成分調整;2027-02-11 財報 | TTM FCF -12.4B、應收帳款 9 個月暴增至 4,039.9M,2027 融資缺口約 $30B | none |
| JBL | Serenity 同一篇提及 JBL 為雷射短缺情境下的 pluggable engagement 夥伴之一 | BUY(1.0% NAV,分兩批進場) | L | 12/15 進場期限;12/16 盤前 FY27 Q1 財報 | FY27 指引(EPS 17.55、營收 44.5B)待驗證;毛利率已季減至 9.4% | none |
| CRWV | Serenity 討論 CW 雷射供應動態時,CoreWeave 作為下游大型需求方被提及 | Phase-1-only,正向評分 1/5,未進入完整流程,無交易建議 | — | 無(stub,未產出) | TTM FCF 約 -20B、淨負債/EBITDA 約 8.2x、空單佔 float 27.5% | none |
| AMZN | Serenity 轉述 Google 鎖定 DSP 產能的評論中,點名 Amazon 為受影響的大型客戶之一 | BUY(0.75% NAV,分兩批,第二批待 FOMC 後確認) | M | 12/8-9 FOMC;12/11 避險 put 到期;2027-02-04 財報 | TTM FCF -34.7B,capex 轉現金流時程未給出 | none |
| IREN | Serenity 轉述 Musk 談 GPU 租金評論時列為算力雲服務商之一 | Phase-1-only,正向評分 1/5,未進入完整流程,無交易建議 | — | 無(stub,未產出) | TTM FCF 深度為負、總負債 9 個月增約 958%、空單佔 28.3% | none |
| ANT | Serenity 名單中出現,屬 AI 前沿模型敘事脈絡下的關注標的 | Phase-1-only,正向評分 1/5,未進入完整流程,無交易建議 | — | 無(stub,未產出) | 股東權益為負 -149.87B、12/15 首次大規模股票解鎖(最多 303M 股) | none |

## 逐檔摘要

### SIVE.ST
- 為何入選: Serenity 12 次提及為全組最高,近日貼文提到 CEO 增持公司股份,並把 SIVE.ST 放進 CW 雷射短缺的受益名單中;force_full 覆寫入選,Phase-1 正向評分僅 0/5。
- 我方 final_decision 要點: 第一行 HOLD 等於今日 0% NAV,不建倉。僅保留條件式交易卡:收盤站上 MA20 SEK 13.46 且 RSI14 突破 50、MACD 轉正(三項訊號)兩項同步成立才建第一批 50%(0.4% NAV 的一半),停損 SEK 10.84(收盤確認)、Target 1 SEK 14.40、Target 2 SEK 16.20。論點失效條件之一:若至 2027-01-15 進場條件仍未觸發,條件單作廢,維持 0%。
- 未在任何既有 primary group,僅加旗標,不跑同業比較。

### AXTI
- 為何入選: Serenity 提到中國私營雷射供應商 Casela(向 AXTI 採購)擴大 2027/2028 年供應承諾,並一併提及 COHR、LITE;force_full + Phase-1 正向評分 4/5。
- 我方 final_decision 要點: HOLD,觸發前不建現股,僅允許 2027-02 到期 $40/$50 call spread(保費上限 0.25% NAV)。現股觸發條件:收盤站回 MA20 $38.09 且突破 $42.72、MACD 轉正、量能達 20 日均量 1.5 倍,觸發後 Entry $42.72–$43.10、Stop $38.09、Target 1 $50.57、Target 2 $53.63。
- 未在任何既有 primary group,僅加旗標,不跑同業比較。

### NBIS
- 為何入選: Serenity 轉述 Musk 的 GPU 集群租金評論,將 NBIS 與 Sharon AI、IREN、CoreWeave 並列為 GPU 雲服務商利好對象;force_full 覆寫入選,Phase-1 正向評分僅 1/5。
- 我方 final_decision 要點: 第一行 HOLD 代表現股 0%(不做多也不裸空)。唯一放行曝險是 long $90 / short $75 put spread,限價 ≤$3.50,僅於 12/9 FOMC 公布後至 12/10 Oracle 財報前掛單,未成交即放棄;Target 1 $84.30、Target 2 $75.60,無價格停損(最大損失=已付權利金)。
- 未在任何既有 primary group,僅加旗標,不跑同業比較。

### JBL
- 為何入選: 同一篇提到 CEO 增持的貼文中,Serenity 把 JBL 列為雷射短缺情境下可能驅動產能利用率的夥伴之一;force_full + Phase-1 正向評分 4/5。
- 我方 final_decision 要點: BUY,Entry $243.00–$246.50(分兩筆,12/15 收盤前完成)、Stop $233.00、Target 1 $258.00、Target 2 $267.38,部位 1.0% NAV,R:R to T1 約 1.1。另可建 $250/$270 call spread 作為財報後衛星倉位(權利金上限 0.2% NAV,不計入主倉停損預算)。
- 未在任何既有 primary group,僅加旗標,不跑同業比較。

### CRWV
- 為何入選: Serenity 討論 CW(連續波)雷射供應緊俏時,把 CoreWeave 列為下游 GPU 算力需求方之一;屬 Phase-1-only,正向評分 1/5(Sentiment 唯一 PASS,其餘四項皆 FAIL),未進入完整流程。
- 我方 final_decision 要點: 無交易建議,無 entry/stop/target。基本面:TTM FCF 約 -20B、capex 為 OCF 的 3.8 倍;技術面已死亡交叉;內部人六個月淨賣出 631.7M、零買入。

### AMZN
- 為何入選: Serenity 在討論 Google 鎖定光學 DSP 產能、造成下游客戶瓶頸的貼文中點名 Amazon 為可能受影響的大型客戶;Phase-1 正向評分 3/5,進入完整流程。
- 我方 final_decision 要點: BUY,Entry $248.00–$254.50、Stop $244.30(收盤基準)、Target 1 $265.34、Target 2 $275.34,部位上限 0.75% NAV(第一批 0.5% 立即進場,第二批 0.25% 待 12/9 FOMC 後確認守住 $244.30),另對第一批買入 12/11 到期、履約價約 $245 的 put 作為 FOMC 事件避險。
- 未在任何既有 primary group,僅加旗標,不跑同業比較。

### IREN
- 為何入選: 與 NBIS 同一則 Musk GPU 租金評論中被列為算力雲服務商之一;屬 Phase-1-only,正向評分 1/5(僅 Sentiment PASS),未進入完整流程。
- 我方 final_decision 要點: 無交易建議。FY26 淨損 702.6M,總負債 9 個月增約 958%,技術面死亡交叉且空單佔 float 28.3%,分析師評等偏多但與基本面惡化方向背離。

### ANT
- 為何入選: Serenity 名單提及(12/4 貼文),屬 AI 前沿模型敘事脈絡下的關注標的;屬 Phase-1-only,正向評分 1/5,2026-11-19 剛上市僅約 11 個交易日,資料深度有限。
- 我方 final_decision 要點: 無交易建議。普通股股東權益為負 -149.87B,Q3 單季淨損 -23.29B,12/15 面臨首次大規模股票解鎖(最多 303M 股、約 26.9B USD),技術面因上市時間過短僅供參考(RSI14 達 80.98,MA50/MA200 無效)。

## 觀察
- 共同敘事曝險: 這批標的多數掛在同一條「光通訊 CW 雷射 / 光學元件短缺」與「AI 算力租賃緊俏」敘事線上(SIVE.ST、AXTI、JBL 屬前者;NBIS、CRWV、AMZN、IREN 屬後者的雲端/GPU 承租方或供應鏈受益者),這是 Serenity 貼文本身的主題聚類,不構成任何跨標的的交易邏輯或排序依據。
- 需要人工確認的資料缺口: SIVE.ST 與 AXTI 的 trade card 皆依賴選擇權/技術面觸發條件,目前流程無即時報價可驗證(NBIS 的 put spread 限價亦同);CRWV、IREN、ANT 三檔因未過 Phase-1 門檻,沒有 Phase 2-4 的多空辯論與 trade card,僅供觀察,不應被解讀為「看空」結論;ANT 上市僅約 11 個交易日,技術面與機構持股資料仍不完整,需待更長的交易歷史與下一次財報揭露後再評估。

WATCHLIST DIGEST COMPLETE
