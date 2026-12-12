# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-12 16:03:20 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 21/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `60` W+L trades (`36W / 24L / 7BE`)
- **Rolling Win Rate**: **60.0%**
- **Profit Factor**: **0.56** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.02**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2953.14; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 2991.23; POI: H1 BULLISH_OB [2916.87-2951.05] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2991.64-3037.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2990.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [25.45-25.86] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.17; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [988755.34-991064.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 988755.34
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 240862.70; awaiting 2-candle hold; Liquidity Watch: PDH wicked at 241070.11; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [237837.92-238059.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [241494.16-241541.62] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 238870.13; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine the break-even and profit-lock ratchet to require a full M15 candle close beyond the +1.0R threshold before engaging tight trailing protections, ensuring trades capture expansion targets.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2953.14; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 2991.23; POI: H1 BULLISH_OB [2916.87-2951.05] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2991.64-3037.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2990.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [25.45-25.86] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.17; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [988755.34-991064.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 988755.34
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 240862.70; awaiting 2-candle hold; Liquidity Watch: PDH wicked at 241070.11; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [237837.92-238059.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [241494.16-241541.62] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 238870.13; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 9795.48; Inducement Warning: Unswept IDM at 9717.29 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [9801.40-9807.23] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9799.33; Pure PA: Support-to-Resistance polarity flip @ 9796.96; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 2603.19 (4-candle hold); POI: H4 BULLISH_OB [2451.02-2505.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2623.41-2692.43] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2569.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2329.83-2337.54] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2349.37-2461.38] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2331.42; Pure PA: Support-to-Resistance polarity flip @ 2337.54; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 88155.48; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 88334.77; POI: H4 BEARISH_FVG [88182.69-88300.34] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88300.34; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [117168.36-118061.30] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [118061.30-118357.93] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [66963.45-67277.68] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 71356.53 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 67782.68; Pure PA: Support-to-Resistance polarity flip @ 67888.70; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 41338.15 (4-candle hold); POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [42427.35-43547.78] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41964.23; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 488.21 (4-candle hold); Liquidity Watch: P4HH wicked at 494.17; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 493.03; POI: M15 BULLISH_OB [484.74-493.45] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [492.46-496.13] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 490.16; Pure PA: Support-to-Resistance polarity flip @ 493.03; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 16072.30 (2-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16089.30; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5564.32-5581.73] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5581.32; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

