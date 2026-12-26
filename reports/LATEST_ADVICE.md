# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-26 16:22:50 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 35/30)`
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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2945.27; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 29.37 resting in front of Bullish POI; POI: M15 BEARISH_OB [39.35-39.90] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 38.83; Pure PA: Support-to-Resistance polarity flip @ 39.23
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: BSL swept at 1019290.60 (2-candle hold); POI: H1 BULLISH_IFVG [1013491.95-1014580.63] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1019179.88; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [257777.62-263272.57] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [266353.78-266357.47] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2945.27; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 29.37 resting in front of Bullish POI; POI: M15 BEARISH_OB [39.35-39.90] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 38.83; Pure PA: Support-to-Resistance polarity flip @ 39.23
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 1019290.60 (2-candle hold); POI: H1 BULLISH_IFVG [1013491.95-1014580.63] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1019179.88; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [257777.62-263272.57] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [266353.78-266357.47] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9912.38 (3-candle hold); Liquidity Watch: BSL wicked at 9920.49; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 9912.29; POI: H4 BULLISH_OB [9847.79-9877.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [9948.88-9970.26] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9930.44; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [2709.00-2721.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2746.54-2772.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2746.54; Pure PA: Support-to-Resistance polarity flip @ 2777.91
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [2555.37-2560.26] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2556.86-2558.05] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2554.88; Pure PA: Support-to-Resistance polarity flip @ 2552.20; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [85105.59-85253.44] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [85303.99-85421.20] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85282.90; Pure PA: Support-to-Resistance polarity flip @ 85309.10; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQL swept at 123032.29 (4-candle hold); POI: H4 BULLISH_IFVG [122705.46-123187.83] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [123838.63-124159.12] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123903.48; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 59235.09; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [58408.15-59377.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [59150.33-59831.54] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 59132.69; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [39790.82-40699.22] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [41856.20-43192.61] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 355.10 (2-candle hold); Liquidity: BSL swept at 360.08 (4-candle hold); POI: H4 BULLISH_IFVG [345.00-345.62] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [358.67-359.60] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 356.58; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 16074.60; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15948.11-16032.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16107.85-16142.78] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 5503.01; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5438.57-5474.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5521.69-5545.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5479.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

