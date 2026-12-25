# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-25 17:10:09 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 34/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `82` W+L trades (`48W / 34L / 7BE`)
- **Rolling Win Rate**: **58.5%**
- **Profit Factor**: **0.69** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.33**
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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2764.21 (3-candle hold); M15 MSS: Bearish body close shift below 2775.36; POI: M15 BULLISH_OB [2754.12-2782.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2813.73-2859.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2778.94; Pure PA: Support-to-Resistance polarity flip @ 2793.13; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 36.60; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [36.00-36.32] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [36.60-36.92] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1026523.14 (4-candle hold); POI: H4 BULLISH_FVG [1018412.14-1020750.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1024978.95; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: MACRO_INVALIDATED: Liquidity: P4HL swept at 252982.14 (3-candle hold); Liquidity Watch: PDH wicked at 253762.87; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 255186.21; POI: H4 BULLISH_IFVG [251475.88-252828.96] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [253826.06-254356.39] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 252361.32; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [251170.82-251484.68] reaches/falls below H4 invalidation 253062.36

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD10.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2764.21 (3-candle hold); M15 MSS: Bearish body close shift below 2775.36; POI: M15 BULLISH_OB [2754.12-2782.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2813.73-2859.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2778.94; Pure PA: Support-to-Resistance polarity flip @ 2793.13; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 36.60; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [36.00-36.32] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [36.60-36.92] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1026523.14 (4-candle hold); POI: H4 BULLISH_FVG [1018412.14-1020750.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1024978.95; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 252982.14 (3-candle hold); Liquidity Watch: PDH wicked at 253762.87; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 255186.21; POI: H4 BULLISH_IFVG [251475.88-252828.96] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [253826.06-254356.39] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 252361.32; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [251170.82-251484.68] reaches/falls below H4 invalidation 253062.36
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9865.83-9885.24] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9920.07-9944.12] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9932.80; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 2706.18; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 2735.38; POI: H4 BEARISH_IFVG [2746.54-2772.66] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2716.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: PDH swept at 2504.31 (3-candle hold); POI: H4 BULLISH_IFVG [2449.92-2459.47] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [2499.94-2506.00] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2504.32; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [2510.05-2516.34] reaches/exceeds H4 invalidation 2456.92
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 84897.89 (4-candle hold); M15 MSS: Bullish body close shift above 85074.61; POI: H1 BULLISH_IFVG [85050.34-85066.14] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [85105.59-85253.44] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85237.26; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 119331.61; awaiting 2-candle hold; POI: M15 BULLISH_IFVG [119265.61-119277.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [120549.27-121074.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 119783.31
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 59831.54 (2-candle hold); M15 MSS: Bullish body close shift above 60022.62; POI: H4 BULLISH_BREAKER [58408.15-59377.17] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [60594.12-61199.74] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 42659.65 (3-candle hold); POI: H1 BULLISH_FVG [42759.85-43017.57] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43684.09-44008.33] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43082.91; Pure PA: Support-to-Resistance polarity flip @ 43149.43; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: EQH swept at 345.47 (4-candle hold); POI: H4 BULLISH_FVG [340.33-341.90] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [344.00-345.48] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 340.77; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [16201.21-16298.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16298.18-16315.54] (NO_IDM_NEEDED)
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.79 exceeds live advisor $1.50 (1.5%) ceiling

