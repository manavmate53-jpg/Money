# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 05:52:10 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 9/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `13` W+L trades (`5W / 8L / 7BE`)
- **Rolling Win Rate**: **38.5%**
- **Profit Factor**: **0.33** (Target: $\ge 1.50$)
- **Max Drawdown**: **5.2%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.82**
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
- JD75: H1_M15_UNALIGNED: Liquidity: PDH swept at 3916.55 (3-candle hold); POI: H4 BULLISH_IFVG [3834.36-3905.50] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [3904.83-3965.52] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3847.33; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [36.35-36.45] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.35; Pure PA: Support-to-Resistance polarity flip @ 36.65; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 943731.50; POI: H4 BULLISH_FVG [934300.03-936555.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 943338.23; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: SSL swept at 225145.56 (2-candle hold); POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [227582.43-228080.97] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD100.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: PDH swept at 3916.55 (3-candle hold); POI: H4 BULLISH_IFVG [3834.36-3905.50] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [3904.83-3965.52] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3847.33; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [36.35-36.45] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.35; Pure PA: Support-to-Resistance polarity flip @ 36.65; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 943731.50; POI: H4 BULLISH_FVG [934300.03-936555.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 943338.23; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 225145.56 (2-candle hold); POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [227582.43-228080.97] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 11.59 pt SL risks $2.32 (2.3%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 3236.02 (2-candle hold); M15 MSS: Bullish body close shift above 3263.70; POI: H4 BULLISH_IFVG [3251.34-3278.59] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3290.51-3363.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3274.76; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [1958.47-1995.78] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [1998.34-2018.67] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1971.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 89311.12; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 89408.19; POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89567.26-89621.49] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 89229.62; Pure PA: Support-to-Resistance polarity flip @ 89396.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 121116.75 (3-candle hold); POI: H1 BULLISH_BREAKER [120064.99-120844.58] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 120877.78; Pure PA: Support-to-Resistance polarity flip @ 121118.46; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 79522.38 (3-candle hold); POI: H4 BULLISH_IFVG [77705.63-78159.92] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: MACRO_INVALIDATED: Liquidity: BSL swept at 43277.12 (4-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BEARISH entry zone [42669.74-42776.09] reaches/exceeds H4 invalidation 42196.63
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 356.93; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 359.29; POI: H1 BULLISH_IFVG [356.49-357.06] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 360.54; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [15660.82-15668.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15645.93; Pure PA: Support-to-Resistance polarity flip @ 15714.40; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [5627.82-5644.09] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5671.94-5689.63] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5662.01; Pure PA: Support-to-Resistance polarity flip @ 5686.42; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

