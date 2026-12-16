# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-16 09:47:35 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 25/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `68` W+L trades (`41W / 27L / 7BE`)
- **Rolling Win Rate**: **60.3%**
- **Profit Factor**: **0.66** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.80**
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
- JD75: MACRO_INVALIDATED: Liquidity: P4HL swept at 2895.75 (4-candle hold); POI: H1 BULLISH_IFVG [2933.87-2943.25] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2962.94-2969.88] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2972.28; Candlestick Trigger: BULLISH_ENGULFING; MACRO_INVALIDATED: BULLISH entry zone [2945.39-2957.13] reaches/falls below H4 invalidation 2963.62
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 24.84; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [24.09-24.61] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [24.97-25.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 24.85; Pure PA: Support-to-Resistance polarity flip @ 25.27; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: MACRO_INVALIDATED: Liquidity: SSL swept at 1012245.49 (4-candle hold); POI: H4 BULLISH_OB [997634.61-1003359.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 1017887.50; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [1001577.32-1002278.61] reaches/falls below H4 invalidation 1037387.71
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 266329.97 (4-candle hold); POI: H4 BULLISH_IFVG [261923.61-261978.21] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [265273.56-265885.03] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 264941.48; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory post-IDM sweep confirmation candles and widen M15 pullback ATR spacing on Jump indices to absorb micro-spikes.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: P4HL swept at 2895.75 (4-candle hold); POI: H1 BULLISH_IFVG [2933.87-2943.25] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2962.94-2969.88] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2972.28; Candlestick Trigger: BULLISH_ENGULFING; MACRO_INVALIDATED: BULLISH entry zone [2945.39-2957.13] reaches/falls below H4 invalidation 2963.62
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 24.84; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [24.09-24.61] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [24.97-25.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 24.85; Pure PA: Support-to-Resistance polarity flip @ 25.27; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: SSL swept at 1012245.49 (4-candle hold); POI: H4 BULLISH_OB [997634.61-1003359.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 1017887.50; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [1001577.32-1002278.61] reaches/falls below H4 invalidation 1037387.71
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 266329.97 (4-candle hold); POI: H4 BULLISH_IFVG [261923.61-261978.21] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [265273.56-265885.03] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 264941.48; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9825.90 (2-candle hold); POI: H4 BULLISH_OB [9773.82-9812.33] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9818.40-9834.29] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9819.01; Pure PA: Support-to-Resistance polarity flip @ 9812.31; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 2533.87 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [2914.84-2925.03] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2891.23
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [2261.89-2350.90] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2349.37-2461.38] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 87683.27 resting in front of Bearish POI; Price Action: Strict Bearish One-Time Framing (LL+LH+LC)
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 118123.33 (3-candle hold); POI: H4 BULLISH_IFVG [117618.30-118744.81] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [118744.81-120320.59] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 118625.99; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_BREAKER [62294.19-63413.58] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 42287.24 (2-candle hold); M15 MSS: Bullish body close shift above 43034.89; POI: H1 BULLISH_OB [42381.66-42861.10] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [43361.29-43989.67] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43396.64; Pure PA: Support-to-Resistance polarity flip @ 43211.23; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [420.81-425.24] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [429.47-430.32] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 432.68; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 15965.47; awaiting 2-candle hold; POI: M15 BULLISH_IFVG [15953.27-15967.32] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [16011.21-16085.67] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 15996.24; Candlestick Trigger: BULLISH_ENGULFING
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5486.56-5488.83] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5521.40-5538.27] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5520.55; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

