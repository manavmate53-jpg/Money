# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 09:07:16 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: BSL swept at 3847.33 (4-candle hold); POI: H4 BULLISH_IFVG [3834.36-3905.50] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3885.80-3889.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3847.33; Pure PA: Support-to-Resistance polarity flip @ 3889.73; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 36.47 (4-candle hold); POI: H4 BULLISH_IFVG [36.35-36.45] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.35; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 946846.43; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [943731.50-945045.02] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [947501.75-948878.38] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 943731.50; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- 1HZ50V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 2314.88 pt SL risks $11.57 (11.6%), exceeding $2.00 hard cap.

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD100.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 3847.33 (4-candle hold); POI: H4 BULLISH_IFVG [3834.36-3905.50] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3885.80-3889.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3847.33; Pure PA: Support-to-Resistance polarity flip @ 3889.73; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 36.47 (4-candle hold); POI: H4 BULLISH_IFVG [36.35-36.45] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.35; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 946846.43; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [943731.50-945045.02] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [947501.75-948878.38] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 943731.50; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 2314.88 pt SL risks $11.57 (11.6%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9708.74 (2-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9720.87-9732.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9723.71; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: RISK_CAP_EXCEEDED: Risk $1.51 exceeds live advisor $1.50 (1.5%) ceiling
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: BSL swept at 1958.80 (2-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [1931.45-1964.01] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1919.18; MACRO_INVALIDATED: BEARISH entry zone [1939.91-1946.20] reaches/exceeds H4 invalidation 1931.45
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89075.92-89376.70] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 89151.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 617.71 pt SL (x1.50 Jump gap buffer=926.57 pt) risks $9.27 (9.3%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 80357.39 (3-candle hold); POI: H4 BULLISH_IFVG [79648.63-80088.58] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 80389.53; Pure PA: Support-to-Resistance polarity flip @ 81176.92; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 42241.66; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [42248.93-42999.85] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42517.65; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 356.93; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 15810.37; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 15768.83; POI: H1 BULLISH_IFVG [15780.25-15784.93] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15763.75; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [5654.07-5674.35] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5671.94-5689.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5662.01; Pure PA: Support-to-Resistance polarity flip @ 5686.42

