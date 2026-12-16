# Conservative risk view — 2344.TW

## Where trader is too aggressive
- trade_proposal.md 已採 AVOID／HOLD、不設任何價位，方向正確；但「既有持股可考慮降至中性權重」這句仍留有模糊空間。保守立場認為：在 market.md 明確標註 PRICE_DATA_UNAVAILABLE——最後一根 K 線（2026-12-16）Volume 為 0、Open=High=Close=102.5、Low=88.8，結構不完整，且 Yahoo Finance、TWSE、cnyes 即時來源全數連線被拒——任何規模的部位調整（無論新倉或既有倉）都缺乏可驗證的參考價，連「降一級」這種相對判斷都站不住腳，因為分母（現價）本身不可信。
- investment_plan.md Crux 2 指出 Q1'26–Q3'26 權益增加約 395億 TWD 無法由同期淨利（約 698.5億 vs 權益增加 1,093.8億）解釋，且 news.md 以 Q3 淨利反推股數約 46.7億股，高於 info 的 45億股，暗示可能已有可轉債轉換或增資稀釋。這是尚未經季報權益變動表核實的財報品質紅旗，任何以目前 EPS／P/E（6.4x trailing、2.0x forward）支持的「便宜」論述，在股數分母可能被低估的情況下都可能高估每股價值。
- fundamentals.md 另列多項口徑不一致（info freeCashflow 374.1億 vs 季度加總 603.8億；payoutRatio 3.1% vs 計算約 16%；trailingEps 16.0 vs 季度加總 15.65），顯示資料來源本身品質不穩，疊加價格資料不可用，形成雙重不確定性。

## Tail scenarios
- Scenario A：395億 權益缺口經季報證實為大幅可轉債轉換或增資稀釋 → EPS 與每股淨值需重新計算，目前以 trailing EPS 15.65–16.0 算出的 6.4–6.6x P/E 及淨值可能同步下修，估值吸引力錯覺破滅（investment_plan.md Downside trigger 已列此情境，但未給出具體跌幅，依規則不推測價位）。
- Scenario B：TrendForce 將 1Q27 DRAM 合約價下修至持平或下跌，疊加 Q3'26 EPS 已未達 consensus（7.49 vs 7.74，−3.2%）、董事長 2026-11-07 表態「漲價已達極限」→ Q4'26 consensus EPS 10.38（較 Q3 高 39%）落空風險高，循環頂部提前確認（fundamentals.md 已示警 FY2022→FY2023 淨利可自 129.3億 翻轉為 −11.5億 的先例）。
- Scenario C：價格資料來源持續無法連線，2026-12-17 實際收盤與快取 bar 的落差若顯著大於預期，現有「快取參考數值」（ATR14≈9.70、20 日年化波動率 110.6%）可能嚴重低估或高估真實波動，任何依此估算的停損或倉位規模都會失真。

## Recommended adjustments
- Size：不論現有規模為何，皆應降至「觀察倉／近乎零」，而非僅「中性權重」。investment_plan.md 已建議「遠低於半倉」，保守立場要求更明確：在 Crux 2（395億 缺口）與價格資料完整性兩項前提皆未解決前，不應持有任何方向性曝險。
- Stop：無法設定，亦不應設定——任何基於快取價 102.5 或 MA 數值算出的停損，等同在不存在的價格基礎上建立假性安全感。
- Entry：等待（1）2026-12-17 收盤後取得官方 TWSE OHLCV 並重新執行 ta snapshot／levels；（2）Q3'26 完整季報權益變動表與 MOPS 流通股數確認稀釋情況，兩者缺一不可。
- Consider：若持有既有部位，可評估以台股指數期貨或同業（如旺宏）空頭部位作臨時對沖，降低在資料空窗期的方向性曝險，而非等待「價位恢復」才動作。

## Position-level $ risk
無法計算。entry、stop 與 shares 數均未提供（trade_proposal.md 明確表示「不適用（無新倉）」且不設價位）。在現價本身被標註不可驗證的情況下，任何 $ 損失試算都只是對不存在資料的幻覺運算，不具參考價值。此為可接受的風險揭露方式——寧可不給數字，也不要給錯誤的假確定性。

## What I'd push for
堅決支持 AVOID／不建倉的結論，並進一步主張既有持股應視為「資料空窗期的強制去風險」情境，優先降至接近零曝險而非僅「中性權重」，因為 395億 權益缺口與 PRICE_DATA_UNAVAILABLE 是兩個獨立但同樣致命的不確定性來源，任何疊加其上的部位規模（即使很小）都是在對兩個未知數同時下注；唯有等 TWSE 官方價格與 Q3'26 季報權益變動表／MOPS 股數雙重確認後，才具備重新評估的最低前提。

CONSERVATIVE VIEW COMPLETE
