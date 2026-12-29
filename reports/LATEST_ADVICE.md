# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-29 19:48:25 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 39/30)`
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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 2733.14; POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2745.86; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 29.37 resting in front of Bullish POI; Inducement Warning: Unswept IDM at 46.53 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 45.29; Pure PA: Support-to-Resistance polarity flip @ 45.87
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [993202.28-995298.08] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 990481.71; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.07R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [268309.37-270481.24] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 2733.14; POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2745.86; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 29.37 resting in front of Bullish POI; Inducement Warning: Unswept IDM at 46.53 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 45.29; Pure PA: Support-to-Resistance polarity flip @ 45.87
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [993202.28-995298.08] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 990481.71; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.07R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [268309.37-270481.24] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [9853.91-9859.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [9896.49-9917.36] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9853.04; Pure PA: Support-to-Resistance polarity flip @ 9869.34; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2716.74-2785.09] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2818.85-2857.49] (IDM_SWEPT_CONFIRMED)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2683.58; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [2617.57-2645.60] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2682.87-2687.59] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2641.22; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 85348.29; awaiting 3-candle hold; POI: H4 BULLISH_OB [84539.00-84821.06] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [85330.03-85514.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85310.34; Pure PA: Support-to-Resistance polarity flip @ 85231.52; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDL swept at 120846.11 (2-candle hold); POI: H4 BULLISH_OB [118529.42-119571.44] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [120927.61-122086.06] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 120846.11; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 58318.56 resting in front of Bullish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 62683.96; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 42809.12 (4-candle hold); POI: H4 BULLISH_OB [42279.73-43759.91] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43416.54; Pure PA: Support-to-Resistance polarity flip @ 44126.36; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **R_100**: MACRO_INVALIDATED: Liquidity: P4HL swept at 325.21 (3-candle hold); POI: H1 BULLISH_IFVG [324.52-325.21] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [328.67-335.42] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 331.88; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [322.73-323.56] reaches/falls below H4 invalidation 335.42
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [15923.34-15937.91] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15997.33-16022.20] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 5440.94; awaiting 3-candle hold; POI: M15 BULLISH_IFVG [5424.37-5432.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [5438.57-5474.80] (CLEAR_DIRECT_POI)

