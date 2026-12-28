# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-28 02:07:16 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 37/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `83` W+L trades (`49W / 34L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.70** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.72**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`STANDBY`** *(0/15 instruments passed all $100 execution gates)*
- **Directional Bias**: **NEUTRAL_NO_TRADE**
- **Market Regime**: `STANDBY_NO_ACTIONABLE_SETUP`
- **Primary Strategy**: `NONE`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.0 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.00`** | **0.0%** of $100 equity |
| **Required Margin** | `$0.00` | Leverage 1:1000 |
| **Entry Zone** | **`STANDBY (0/15 Actionable Setups)`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`N/A (Standby)`** | 0.00 points distance |
| **Take Profit 1 (TP1)** | **`N/A (Standby)`** | Planned R:R: **N/A (No Active Setup)** |
| **Take Profit 2 (TP2)** | **`N/A (Standby)`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`N/A (Standby)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **N/A (Awaiting Valid Entry)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- STEPINDEX: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- JD75: H1_M15_UNALIGNED: Liquidity: EQH swept at 2882.19 (4-candle hold); POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2886.34-2928.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2848.92; Pure PA: Support-to-Resistance polarity flip @ 2838.20; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [46.79-46.91] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [47.99-48.35] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 47.68; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.18, H4 conf=0.88); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- 1HZ25V: MACRO_INVALIDATED: Liquidity: BSL swept at 1004231.39 (3-candle hold); Inducement Warning: Unswept IDM at 1000070.37 resting in front of Bullish POI; POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 998192.81; Pure PA: Support-to-Resistance polarity flip @ 1003454.01; MACRO_INVALIDATED: BEARISH entry zone [1001692.82-1002461.49] reaches/exceeds H4 invalidation 993251.51
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 254431.04 (4-candle hold); POI: H4 BULLISH_BREAKER [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 257087.25; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2882.19 (4-candle hold); POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2886.34-2928.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2848.92; Pure PA: Support-to-Resistance polarity flip @ 2838.20; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [46.79-46.91] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [47.99-48.35] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 47.68; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.18, H4 conf=0.88); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: BSL swept at 1004231.39 (3-candle hold); Inducement Warning: Unswept IDM at 1000070.37 resting in front of Bullish POI; POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 998192.81; Pure PA: Support-to-Resistance polarity flip @ 1003454.01; MACRO_INVALIDATED: BEARISH entry zone [1001692.82-1002461.49] reaches/exceeds H4 invalidation 993251.51
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 254431.04 (4-candle hold); POI: H4 BULLISH_BREAKER [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 257087.25; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9863.01 (2-candle hold); POI: H4 BEARISH_OB [9896.49-9917.36] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 9866.87; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2705.14-2795.90] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2818.85-2857.49] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2805.86; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 2391.7 resting in front of Bullish POI; POI: H4 BEARISH_OB [2487.84-2573.94] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2426.19; Candlestick Trigger: BULLISH_PIN_BAR
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 85378.59; POI: H4 BULLISH_FVG [84821.06-85173.04] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 85779.68 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 85342.48; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 123629.29 (4-candle hold); POI: H4 BULLISH_IFVG [121436.03-122479.33] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [123503.17-123702.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 122982.53; Pure PA: Support-to-Resistance polarity flip @ 123199.72; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 61457.99; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [60806.02-61183.20] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [61459.39-61550.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 61457.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 401.09 pt SL risks $4.01 (4.0%), exceeding $2.00 hard cap.
- **R_100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 341.96 (2-candle hold); Liquidity: EQH swept at 345.47 (3-candle hold); POI: H1 BULLISH_OB [340.03-347.47] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [350.80-357.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 343.11; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [16134.03-16186.27] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16125.73; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [5479.75-5511.20] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 5520.447 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 5508.60; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

