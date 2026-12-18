# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-18 06:13:14 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 27/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `70` W+L trades (`41W / 29L / 7BE`)
- **Rolling Win Rate**: **58.6%**
- **Profit Factor**: **0.59** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.22**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2862.50; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 2860.26; POI: H1 BULLISH_OB [2799.72-2856.02] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2836.03; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: PDH swept at 25.83 (4-candle hold); POI: H1 BULLISH_IFVG [25.02-25.50] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.50; Pure PA: Support-to-Resistance polarity flip @ 25.92; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1020119.05; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 247513.31 (4-candle hold); POI: M15 BULLISH_IFVG [246206.34-246526.70] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [251268.72-257167.42] (CLEAR_DIRECT_POI); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Mandate a verified sweep of internal inducement lows and a minimum of 3 confirmation candles closing in the direction of the HTF bias before triggering entries on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2862.50; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 2860.26; POI: H1 BULLISH_OB [2799.72-2856.02] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2836.03; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 25.83 (4-candle hold); POI: H1 BULLISH_IFVG [25.02-25.50] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.50; Pure PA: Support-to-Resistance polarity flip @ 25.92; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1020119.05; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 247513.31 (4-candle hold); POI: M15 BULLISH_IFVG [246206.34-246526.70] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [251268.72-257167.42] (CLEAR_DIRECT_POI); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 9845.69; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [9853.27-9864.10] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9843.60; Pure PA: Support-to-Resistance polarity flip @ 9861.52
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [2994.89-3026.70] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [3040.57-3056.22] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3061.22; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2312.92 (3-candle hold); Liquidity Watch: EQH wicked at 2321.16; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [2261.89-2350.90] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2369.43-2449.55] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2361.88; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 87683.27 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 86003.55
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 522.94 pt SL (x1.50 Jump gap buffer=784.41 pt) risks $7.84 (7.8%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 58836.99; POI: H1 BEARISH_FVG [58347.97-58640.47] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 58836.99; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: MACRO_INVALIDATED: Liquidity: PDL swept at 42047.33 (4-candle hold); POI: H4 BEARISH_IFVG [43048.93-43216.43] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42886.38; MACRO_INVALIDATED: BULLISH entry zone [42223.51-42306.50] reaches/falls below H4 invalidation 43147.74
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [426.92-431.67] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 410.03; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 16151.66 (3-candle hold); POI: M15 BULLISH_OB [16157.25-16171.75] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [16187.37-16215.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16178.95; Pure PA: Support-to-Resistance polarity flip @ 16172.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5523.40 (2-candle hold); Liquidity: BSL swept at 5536.98 (3-candle hold); M15 MSS: Bearish body close shift below 5536.77; POI: H4 BULLISH_IFVG [5486.56-5488.83] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5549.96-5558.56] (NO_IDM_NEEDED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

