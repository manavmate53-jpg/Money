# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-16 18:43:09 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2810.44; awaiting 3-candle hold; POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI)
- JD100: H1_M15_UNALIGNED: Liquidity: BSL swept at 25.14 (4-candle hold); POI: H1 BULLISH_OB [24.05-24.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.97-25.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 24.84; Pure PA: Support-to-Resistance polarity flip @ 25.40; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1018878.06; Pure PA: Support-to-Resistance polarity flip @ 1020845.08; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [255505.82-258920.62] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [263074.72-267008.63] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 259854.03; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory post-IDM sweep confirmation candles and widen M15 pullback ATR spacing on Jump indices to absorb micro-spikes.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2810.44; awaiting 3-candle hold; POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI)
- **JD100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 25.14 (4-candle hold); POI: H1 BULLISH_OB [24.05-24.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.97-25.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 24.84; Pure PA: Support-to-Resistance polarity flip @ 25.40; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1018878.06; Pure PA: Support-to-Resistance polarity flip @ 1020845.08; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [255505.82-258920.62] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [263074.72-267008.63] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 259854.03; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9861.45 (4-candle hold); POI: H4 BULLISH_IFVG [9833.52-9848.90] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [9863.71-9878.20] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9856.67; Pure PA: Support-to-Resistance polarity flip @ 9867.50; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2955.53; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_BREAKER [2927.37-2946.33] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_BREAKER [2947.30-2969.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2955.53; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2272.33 (4-candle hold); POI: H4 BULLISH_IFVG [2248.14-2261.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2336.75; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 136.66 pt SL (x1.50 Jump gap buffer=204.99 pt) risks $2.05 (2.0%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 119344.43; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [117618.30-118744.81] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [119636.08-119891.71] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 119314.73; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 395.19 pt SL (x1.50 Jump gap buffer=592.78 pt) risks $5.93 (5.9%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 42192.79 (4-candle hold); POI: H1 BEARISH_BREAKER [42381.66-42861.10] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42886.21; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 416.52 (2-candle hold); M15 MSS: Bullish body close shift above 416.35; POI: M15 BULLISH_IFVG [416.17-417.83] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [431.31-435.60] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 420.03; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: P4HH swept at 16175.99 (2-candle hold); POI: H4 BULLISH_IFVG [16091.06-16111.00] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16158.37-16196.02] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16136.57; MACRO_INVALIDATED: BEARISH entry zone [16160.75-16169.24] reaches/exceeds H4 invalidation 15931.70
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 5565.71 (2-candle hold); Liquidity: P4HH swept at 5573.62 (3-candle hold); POI: H4 BULLISH_FVG [5549.96-5558.56] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5612.78-5635.60] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

