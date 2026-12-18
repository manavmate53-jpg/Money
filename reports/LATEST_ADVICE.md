# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-18 12:03:00 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 27/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `72` W+L trades (`42W / 30L / 7BE`)
- **Rolling Win Rate**: **58.3%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.23**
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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2847.03-2860.26] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2972.64 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2862.50; Pure PA: Support-to-Resistance polarity flip @ 2889.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 24.56 (5-candle hold); POI: H1 BULLISH_OB [24.24-25.02] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [25.22-25.60] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 25.27; Pure PA: Support-to-Resistance polarity flip @ 25.60; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: PDH swept at 1030425.42 (2-candle hold); M15 MSS: Bullish body close shift above 1018912.36; POI: H4 BULLISH_FVG [1027308.83-1028324.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1027308.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [245060.55-246206.34] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248169.56; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.64R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce mandatory wider ATR stop-loss cushioning on 1HZ75V synthetic index trades to prevent normal structural noise and rapid wick retests from prematurely triggering stop-losses.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2847.03-2860.26] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2972.64 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2862.50; Pure PA: Support-to-Resistance polarity flip @ 2889.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 24.56 (5-candle hold); POI: H1 BULLISH_OB [24.24-25.02] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [25.22-25.60] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 25.27; Pure PA: Support-to-Resistance polarity flip @ 25.60; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 1030425.42 (2-candle hold); M15 MSS: Bullish body close shift above 1018912.36; POI: H4 BULLISH_FVG [1027308.83-1028324.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1027308.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [245060.55-246206.34] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248169.56; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.64R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9874.04-9880.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9865.58; Pure PA: Support-to-Resistance polarity flip @ 9889.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 3086.85; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [3043.40-3059.37] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [3068.00-3097.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3058.31
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2321.16 (4-candle hold); POI: H4 BULLISH_IFVG [2248.14-2261.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2304.92; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 85652.32; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_FVG [85660.47-85694.39] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [86097.93-86413.25] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85652.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 124283.31; POI: H4 BULLISH_OB [121733.22-122952.89] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_FVG [57242.17-57391.19] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [57488.07-57974.79] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: MACRO_INVALIDATED: Liquidity: EQL swept at 40680.10 (2-candle hold); POI: H4 BULLISH_OB [40383.24-40953.69] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [41430.18-41461.85] (NO_IDM_NEEDED); MACRO_INVALIDATED: BULLISH entry zone [40619.72-40717.21] reaches/falls below H4 invalidation 43147.74
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [417.82-419.60] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [424.32-433.91] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 421.38; Pure PA: Support-to-Resistance polarity flip @ 423.58; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [16091.06-16111.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [16138.57-16145.32] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16171.70; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5504.11-5571.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5549.96-5558.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5542.22; Pure PA: Support-to-Resistance polarity flip @ 5558.56; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

