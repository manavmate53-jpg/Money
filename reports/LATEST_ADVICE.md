# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 11:22:49 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 15/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `38` W+L trades (`22W / 16L / 7BE`)
- **Rolling Win Rate**: **57.9%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.88**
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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [3066.65-3077.84] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [3088.99-3126.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3083.27; Pure PA: Support-to-Resistance polarity flip @ 3122.42; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 26.44 (3-candle hold); POI: H1 BULLISH_FVG [26.72-26.80] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [28.26-29.18] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 27.26; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 968745.06; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [964019.23-966158.07] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [968522.00-976499.52] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 968380.38; Pure PA: Support-to-Resistance polarity flip @ 968423.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 236270.50 (3-candle hold); POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [236659.39-236769.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require an explicit M15 candle close below the inducement level prior to filling limit pullback orders on synthetic jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [3066.65-3077.84] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [3088.99-3126.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3083.27; Pure PA: Support-to-Resistance polarity flip @ 3122.42; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 26.44 (3-candle hold); POI: H1 BULLISH_FVG [26.72-26.80] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [28.26-29.18] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 27.26; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 968745.06; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [964019.23-966158.07] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [968522.00-976499.52] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 968380.38; Pure PA: Support-to-Resistance polarity flip @ 968423.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 236270.50 (3-candle hold); POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [236659.39-236769.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 9718.66; POI: H1 BULLISH_OB [9691.94-9716.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9715.67-9716.15] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9702.33; Pure PA: Support-to-Resistance polarity flip @ 9705.37; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2816.67 (4-candle hold); POI: H4 BEARISH_FVG [2916.87-2984.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2866.02
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: PDL swept at 2133.18 (3-candle hold); POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2198.81; MACRO_INVALIDATED: BULLISH SL 2111.57 sits beyond H4 invalidation 2133.18
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 88614.47 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [89602.66-89750.15] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 116535.73 (2-candle hold); POI: H4 BULLISH_IFVG [116277.15-116436.74] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 115750.83; Pure PA: Support-to-Resistance polarity flip @ 116436.74; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 68563.56 (4-candle hold); POI: M15 BULLISH_IFVG [68585.69-68810.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [69300.87-70123.99] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 69107.69; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDH swept at 42460.77 (3-candle hold); POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42459.83-42813.70] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 41754.24; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 498.96 (4-candle hold); POI: H4 BULLISH_FVG [488.74-492.05] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [498.26-498.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 489.79; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 37.05 pt SL risks $7.41 (7.4%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5500.05; Pure PA: Support-to-Resistance polarity flip @ 5523.05; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

