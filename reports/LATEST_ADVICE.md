# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-21 01:03:42 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 30/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `75` W+L trades (`45W / 30L / 7BE`)
- **Rolling Win Rate**: **60.0%**
- **Profit Factor**: **0.61** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.16**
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
- JD75: H1_M15_UNALIGNED: Liquidity: BSL swept at 3061.12 (4-candle hold); POI: H4 BULLISH_FVG [3030.76-3039.44] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3015.11; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 27.02; awaiting 3-candle hold; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [27.07-27.40] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 27.15; Pure PA: Support-to-Resistance polarity flip @ 27.40
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [1020033.94-1030679.51] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [1028993.52-1036855.35] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1025457.66; Pure PA: Support-to-Resistance polarity flip @ 1031678.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 249386.12; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [247511.95-251268.72] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 258548.79 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 252219.46

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Refine the profit-lock trigger threshold to allow a minimum of 0.5R excursion before engaging break-even ratcheting to prevent premature truncation of winning trades.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 3061.12 (4-candle hold); POI: H4 BULLISH_FVG [3030.76-3039.44] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3015.11; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 27.02; awaiting 3-candle hold; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [27.07-27.40] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 27.15; Pure PA: Support-to-Resistance polarity flip @ 27.40
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [1020033.94-1030679.51] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [1028993.52-1036855.35] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1025457.66; Pure PA: Support-to-Resistance polarity flip @ 1031678.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 249386.12; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [247511.95-251268.72] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 258548.79 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 252219.46
- **1HZ10V**: MACRO_INVALIDATED: Liquidity: EQH swept at 9910.05 (4-candle hold); Inducement Warning: Unswept IDM at 9834.47 resting in front of Bullish POI; POI: H4 BEARISH_BREAKER [9907.56-9939.17] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9905.46; MACRO_INVALIDATED: BEARISH entry zone [9895.24-9898.10] reaches/exceeds H4 invalidation 9880.78
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2918.29 (5-candle hold); M15 MSS: Bullish body close shift above 2958.07; POI: H1 BULLISH_FVG [2988.98-3030.07] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3057.36-3117.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2999.64; Pure PA: Support-to-Resistance polarity flip @ 3050.10; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [2111.96-2163.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2192.08-2214.28] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2107.74; Pure PA: Support-to-Resistance polarity flip @ 2126.06; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 85255.81; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [85183.37-85239.54] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85247.97; Pure PA: Support-to-Resistance polarity flip @ 85375.84; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 124479.26; awaiting 2-candle hold; POI: H4 BULLISH_OB [122016.54-123465.69] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 123740.75
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [57592.08-58200.68] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [58200.68-59118.04] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 57846.70; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [42787.04-43226.36] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43666.87; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **R_100**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 389.37 (3-candle hold); POI: H1 BULLISH_FVG [394.47-395.14] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [410.92-414.07] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 403.04; MACRO_INVALIDATED: BULLISH entry zone [396.01-397.24] reaches/falls below H4 invalidation 424.21
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16230.70 (4-candle hold); POI: H4 BULLISH_BREAKER [16104.75-16181.64] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [16205.83-16211.46] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16164.45; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 5637.57; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5634.53-5648.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5637.57; Pure PA: Support-to-Resistance polarity flip @ 5641.81; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

