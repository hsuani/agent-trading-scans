FINAL TRANSACTION PROPOSAL: **HOLD**

# Trade proposal — CRWD as of 2026-12-25

## Direction
AVOID（現價不進場）— 研究經理裁決為 NEUTRAL（略偏多），conviction LOW，現價 $257.07 的 R:R 約 0.84（上檔 $286.99 / +11.6% vs 下檔 $221.36 / -13.9%），低於 LONG 門檻 1.5，**不符合進場條件**。本提案不建立新倉，僅保留兩組條件觸發（conditional）劇本供後續追蹤；若投資組合已持有 CRWD，建議續抱不加碼。

## 觸發條件尚未滿足 — 現況說明
market.md 最新收盤（2026-12-23，cache）為 $257.07，位於 $242.25（MA20）與 $278.37（12-03 高點）之間的區間整理，量能僅 10 日均量 0.54x（量縮），尚無突破或跌破訊號。以下為 investment_plan.md 定義的兩個觀察中的條件單，**目前皆未觸發，不代表現在建議買進**。

### 劇本 A：上檔突破（LONG，LOW→MEDIUM conviction）
- Trigger: 收盤放量站上 **$278.37**（12-03 局部高點）
- Entry: $278.37 – $282.00（突破確認區）
- Stop: $272.29（前高/今日假設支撐，跌破視為假突破）
- Target 1: $286.99（52 週高點，10-06）
- Target 2: 無現成壓力位，站上 52 週高後以 ATR14（$14.17）移動停利管理，不預設固定價位，避免臆測
- R:R: 以 Entry $280 計，(286.99−280)/(280−272.29)=0.91，略低於門檻 → 入場後需緊盯量能擴大、分批操作，不宜一次性重倉

### 劇本 B：回檔確認（LONG，需重新評估 conviction/R:R）
- Trigger: 收盤回測 **$238.77–$242.25**（MA50/MA20/布林中軸）且守穩反彈
- Entry: $238.77 – $242.25
- Stop: $233.32（2026-12-10 日低，次一結構支撐，跌破視為趨勢轉弱）
- Target 1: $257.07（近期高點/區間上緣）
- Target 2: $278.37（12-03 局部高點）
- R:R: 以 Entry 中值 $240.51 計，T1=(257.07−240.51)/(240.51−233.32)=2.30；T2=(278.37−240.51)/(240.51−233.32)=5.27，兩者均達 LONG 門檻（≥1.5）

兩劇本皆以 LOW→MEDIUM conviction 看待，觸發後仍不宜超過半倉部位（依 investment_plan.md position-sizing guidance）。

## Sizing
現況（AVOID）：0% 新倉。
若劇本 A 或 B 觸發：Small（0.5% NAV），最多視放量確認後加碼至 Medium（1.5%），不建議 Large，理由：ATR14 $14.17（約價格 5.5%）、20 日年化波動率 76.2%，波動極高；conviction 僅 LOW，且估值（forward P/E ~155x、EV/Revenue ~45x）對成長延續假設高度敏感。

## Time horizon
技術觸發觀察窗 1–4 週；基本面驗證（YoY、FCF margin）待下次財報（估計 2027-03-02，未確認）約一季；Zscaler 併購論點為 3 個月以上的長線變數。

## Trigger
Enter now：否。
Wait for：劇本 A（放量站上 $278.37）或劇本 B（回測 $238.77–242.25 守穩反彈）二擇一觸發後，依上述 Entry/Stop/Target 執行，並先以更新後的即時報價（非 cache）與量能確認，再決定是否進場。

## Invalidation
- 若收盤跌破 $238.77（MA50），短期偏多傾向取消，轉回純 NEUTRAL。
- 若進一步跌破 $221.36（10-20 結構低點），轉為 SHORT_OR_AVOID（依 investment_plan.md downside trigger）。
- 若下次財報 YoY 降至 20% 以下或 SBC 後 FCF 持續貼近零，空方論點轉強，應重新評估整體方向。
- 內部人若由賣轉為公開市場買進，或賣出規模顯著擴大，均需重新檢視偏多假設。

## Catalyst calendar
- 2027-01-26/27 — FOMC 會議（利率對高估值成長股折現率敏感）
- 2027-03-02（估計，未確認）— CRWD FY27 Q4 財報，關注營收 YoY 與 FCF margin
- 未定日期 — Zscaler 併購 S-4 生效與股東投票日期（交割時程 FY2028 上/下半年說法不一，需一手文件確認）

TRADE PROPOSAL COMPLETE
