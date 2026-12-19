# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-19 20:47:01 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 29/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `74` W+L trades (`44W / 30L / 7BE`)
- **Rolling Win Rate**: **59.5%**
- **Profit Factor**: **0.60** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.95**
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
- JD75: MACRO_INVALIDATED: Liquidity: P4HH swept at 2934.76 (4-candle hold); POI: H4 BULLISH_FVG [2891.67-2902.91] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2891.67; MACRO_INVALIDATED: BEARISH entry zone [2966.03-2976.47] reaches/exceeds H4 invalidation 2781.51
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 28.08 (3-candle hold); POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.37; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQH swept at 1036909.78 (3-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [1036728.55-1037097.24] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1036453.89; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQH swept at 255340.11 (4-candle hold); POI: H4 BULLISH_IFVG [247511.95-251268.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Require M15 structural displacement confirmation prior to ratcheting break-even stop past 0.5R, allowing trades to breathe through initial volatility noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: P4HH swept at 2934.76 (4-candle hold); POI: H4 BULLISH_FVG [2891.67-2902.91] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2891.67; MACRO_INVALIDATED: BEARISH entry zone [2966.03-2976.47] reaches/exceeds H4 invalidation 2781.51
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 28.08 (3-candle hold); POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.37; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 1036909.78 (3-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [1036728.55-1037097.24] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1036453.89; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 255340.11 (4-candle hold); POI: H4 BULLISH_IFVG [247511.95-251268.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9931.33 (2-candle hold); Inducement Warning: Unswept IDM at 9834.47 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 9929.98; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: MACRO_INVALIDATED: Liquidity: PDL swept at 2987.34 (4-candle hold); POI: H4 BULLISH_IFVG [2989.52-2990.31] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3057.36-3117.35] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3050.10; MACRO_INVALIDATED: BULLISH entry zone [2994.47-3002.86] reaches/falls below H4 invalidation 3073.74
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2104.06-2192.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2192.08-2214.28] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2152.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 85494.25; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [85275.53-85352.37] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85206.31; Pure PA: Support-to-Resistance polarity flip @ 85569.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 123598.33 (4-candle hold); M15 MSS: Bullish body close shift above 123898.62; POI: H4 BULLISH_IFVG [121998.02-123551.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123741.50; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.46R <= +0.15R)
- **JD50**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [56059.70-56059.92] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [58200.68-59118.04] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 56212.59; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH SL 56963.49 sits beyond H4 invalidation 56961.37
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 41201.45 (3-candle hold); POI: H4 BULLISH_OB [38445.32-39773.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [41430.18-41461.85] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40601.66; Pure PA: Support-to-Resistance polarity flip @ 41202.75; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 438.57 (4-candle hold); M15 MSS: Bearish body close shift below 425.24; POI: H4 BULLISH_IFVG [417.82-421.50] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [426.92-431.67] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 425.95; Pure PA: Support-to-Resistance polarity flip @ 423.58; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 16062.38 (2-candle hold); POI: H4 BULLISH_IFVG [15962.32-15975.17] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16005.99-16062.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15990.23; Pure PA: Support-to-Resistance polarity flip @ 16060.13; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [5652.42-5652.56] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

