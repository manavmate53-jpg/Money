# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-26 10:33:35 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [2775.36-2849.99] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2813.73-2859.97] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2830.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [35.93-37.36] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [38.83-39.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 38.83; Pure PA: Support-to-Resistance polarity flip @ 39.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 1010907.37 (5-candle hold); POI: M15 BULLISH_IFVG [1017236.22-1018767.31] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1018412.14; Pure PA: Support-to-Resistance polarity flip @ 1022556.41; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [257777.62-263272.57] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=503.28, H4 conf=0.80); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [2775.36-2849.99] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2813.73-2859.97] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2830.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [35.93-37.36] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [38.83-39.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 38.83; Pure PA: Support-to-Resistance polarity flip @ 39.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 1010907.37 (5-candle hold); POI: M15 BULLISH_IFVG [1017236.22-1018767.31] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1018412.14; Pure PA: Support-to-Resistance polarity flip @ 1022556.41; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [257777.62-263272.57] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=503.28, H4 conf=0.80); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9900.85 (5-candle hold); POI: H4 BULLISH_OB [9865.83-9885.24] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [9948.88-9970.26] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9912.38; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_IFVG [2746.54-2772.66] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2730.82; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2610.36 (2-candle hold); M15 MSS: Bullish body close shift above 2553.38; Inducement Warning: Unswept IDM at 2391.7 resting in front of Bullish POI; POI: M15 BEARISH_FVG [2608.24-2610.28] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2610.36; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 85027.48 (3-candle hold); POI: M15 BULLISH_IFVG [84883.80-84891.90] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [84897.89-85053.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 84873.24; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 122982.53 (4-candle hold); POI: H4 BULLISH_IFVG [121436.03-122479.33] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [122950.37-123094.14] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 122982.53; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 59831.54 (2-candle hold); M15 MSS: Bullish body close shift above 59427.19; POI: H4 BULLISH_IFVG [59952.83-60038.84] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [60736.06-61295.42] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 60038.84; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [41135.95-41817.70] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [41856.20-43192.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41856.20; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 359.21 (5-candle hold); M15 MSS: Bullish body close shift above 356.58; POI: H4 BULLISH_IFVG [345.00-345.62] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [356.42-360.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 351.85; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (1 H1 bars): Single-candle range spike 3.52x > 3.0x ATR_14
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 5442.88; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 5456.56; POI: H1 BULLISH_OB [5438.51-5457.55] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [5496.63-5519.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5467.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

