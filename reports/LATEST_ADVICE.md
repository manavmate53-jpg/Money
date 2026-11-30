# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 17:07:30 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 9/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `15` W+L trades (`6W / 9L / 7BE`)
- **Rolling Win Rate**: **40.0%**
- **Profit Factor**: **0.32** (Target: $\ge 1.50$)
- **Max Drawdown**: **5.6%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.38**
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
- JD75: H1_M15_UNALIGNED: Liquidity: SSL swept at 3776.25 (2-candle hold); M15 MSS: Bullish body close shift above 3748.15; POI: H4 BULLISH_IFVG [3775.07-3802.25] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3889.73-3997.39] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3800.12; Pure PA: Support-to-Resistance polarity flip @ 3802.25; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=20.0% < 42% or avg_r=-0.41R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 35.06 (5-candle hold); POI: H1 BULLISH_FVG [34.58-35.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [36.35-36.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 34.92; Pure PA: Support-to-Resistance polarity flip @ 35.60; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: MACRO_INVALIDATED: Liquidity: P4HL swept at 945702.05 (3-candle hold); POI: H4 BULLISH_FVG [943731.50-944751.26] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [948361.32-950155.25] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 945964.61; MACRO_INVALIDATED: BULLISH SL 939503.29 sits beyond H4 invalidation 940214.35
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [230959.97-231809.32] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [234263.21-234820.81] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 233137.82; Pure PA: Support-to-Resistance polarity flip @ 234660.90; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD75.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 3776.25 (2-candle hold); M15 MSS: Bullish body close shift above 3748.15; POI: H4 BULLISH_IFVG [3775.07-3802.25] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3889.73-3997.39] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3800.12; Pure PA: Support-to-Resistance polarity flip @ 3802.25; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=20.0% < 42% or avg_r=-0.41R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 35.06 (5-candle hold); POI: H1 BULLISH_FVG [34.58-35.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [36.35-36.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 34.92; Pure PA: Support-to-Resistance polarity flip @ 35.60; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 945702.05 (3-candle hold); POI: H4 BULLISH_FVG [943731.50-944751.26] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [948361.32-950155.25] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 945964.61; MACRO_INVALIDATED: BULLISH SL 939503.29 sits beyond H4 invalidation 940214.35
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [230959.97-231809.32] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [234263.21-234820.81] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 233137.82; Pure PA: Support-to-Resistance polarity flip @ 234660.90; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [9752.77-9759.64] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9748.37; Pure PA: Support-to-Resistance polarity flip @ 9758.04; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3155.31 (2-candle hold); POI: H4 BEARISH_IFVG [3228.68-3293.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3165.62
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 1980.07; awaiting 2-candle hold; POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1964.01-2018.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1972.47; Candlestick Trigger: BEARISH_PIN_BAR
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [88704.11-88909.41] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89075.92-89376.70] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88835.05; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_BREAKER [120064.99-120844.58] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [120634.19-120782.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 120603.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 1037.72 pt SL (x1.50 Jump gap buffer=1556.58 pt) risks $15.57 (15.6%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 42517.65 (2-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42690.30; Pure PA: Support-to-Resistance polarity flip @ 43001.11; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 353.59 (4-candle hold); POI: H1 BULLISH_FVG [352.03-352.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 353.87; Pure PA: Support-to-Resistance polarity flip @ 356.86; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 15814.87 (2-candle hold); POI: H4 BULLISH_IFVG [15752.81-15816.75] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15879.87-16042.01] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 15791.38; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 5707.23 (4-candle hold); POI: H4 BULLISH_IFVG [5682.91-5686.42] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [5709.28-5716.59] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5691.50; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

