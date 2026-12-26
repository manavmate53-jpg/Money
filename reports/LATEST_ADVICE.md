# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-26 01:22:49 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2880.77; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_BREAKER [2830.08-2869.73] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [2892.83-2896.61] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2830.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [37.36-37.44] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [38.16-38.22] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 37.50; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- 1HZ25V: MACRO_INVALIDATED: Liquidity: EQH swept at 1021246.41 (4-candle hold); M15 MSS: Bearish body close shift below 1023928.60; POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 1018412.14; Pure PA: Support-to-Resistance polarity flip @ 1020895.08; MACRO_INVALIDATED: BEARISH entry zone [1017876.53-1018681.79] reaches/exceeds H4 invalidation 1018412.14
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 258024.23; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [252828.96-256049.15] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [258030.61-258369.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 258024.23; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2880.77; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_BREAKER [2830.08-2869.73] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [2892.83-2896.61] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2830.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [37.36-37.44] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [38.16-38.22] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 37.50; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: EQH swept at 1021246.41 (4-candle hold); M15 MSS: Bearish body close shift below 1023928.60; POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 1018412.14; Pure PA: Support-to-Resistance polarity flip @ 1020895.08; MACRO_INVALIDATED: BEARISH entry zone [1017876.53-1018681.79] reaches/exceeds H4 invalidation 1018412.14
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 258024.23; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [252828.96-256049.15] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [258030.61-258369.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 258024.23; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 9932.31 (3-candle hold); POI: H4 BEARISH_BREAKER [9948.88-9970.26] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9943.01; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2784.05; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2755.41-2772.66] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2783.31-2842.95] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2746.54; Pure PA: Support-to-Resistance polarity flip @ 2777.91; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2591.49 (2-candle hold); POI: H4 BULLISH_IFVG [2449.92-2459.47] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2573.17-2587.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2554.88; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [84897.89-85053.72] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [85053.72-85069.24] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 85237.26; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [120928.87-120940.63] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [120835.43-123090.28] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 120375.02; Pure PA: Support-to-Resistance polarity flip @ 120940.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 60840.15; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [58408.15-59377.17] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [60840.15-60995.74] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 60679.77; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 42966.54; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43684.09-44008.33] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43047.07; Pure PA: Support-to-Resistance polarity flip @ 43149.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 345.47; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [345.00-345.62] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 418.06 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 340.77
- **BOOM1000**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 16052.411 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [16107.85-16142.78] (NO_IDM_NEEDED)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 5467.51; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [5463.44-5481.55] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [5496.63-5519.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5467.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

