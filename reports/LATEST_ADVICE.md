# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-20 06:07:30 UTC***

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
- JD75: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [2972.92-2991.85] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2962.99
- JD100: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [27.55-27.93] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 28.02; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1037944.99 (4-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1040022.59; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 253456.49 (3-candle hold); Liquidity: BSL swept at 255634.23 (2-candle hold); POI: H1 BULLISH_OB [250881.19-252991.82] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [255505.82-258920.62] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 255492.09; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.51R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Require M15 structural displacement confirmation prior to ratcheting break-even stop past 0.5R, allowing trades to breathe through initial volatility noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [2972.92-2991.85] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2962.99
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [27.55-27.93] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 28.02; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1037944.99 (4-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1040022.59; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 253456.49 (3-candle hold); Liquidity: BSL swept at 255634.23 (2-candle hold); POI: H1 BULLISH_OB [250881.19-252991.82] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [255505.82-258920.62] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 255492.09; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.51R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 9834.47 resting in front of Bullish POI; POI: M15 BEARISH_OB [9946.81-9960.76] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9939.17
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2962.97; awaiting 3-candle hold; Liquidity: BSL swept at 2989.52 (3-candle hold); POI: M15 BULLISH_OB [2949.83-2964.19] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [3057.36-3117.35] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3002.54; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_BREAKER [2104.06-2192.08] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2090.02; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 85247.97; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 85107.12; POI: H1 BULLISH_OB [84917.04-85073.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [85250.35-85421.06] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 85054.03; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [121998.02-123551.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [123159.80-123559.53] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 122574.81; Pure PA: Support-to-Resistance polarity flip @ 123363.17
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [55837.60-56294.18] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [58200.68-59118.04] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 56212.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [39790.82-40699.22] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [41135.95-41817.70] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40601.66; Pure PA: Support-to-Resistance polarity flip @ 41202.75; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [439.84-440.24] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [448.15-448.84] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 435.98
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 16063.25 (2-candle hold); POI: H1 BULLISH_IFVG [16018.67-16061.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16104.75-16181.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16063.25; Pure PA: Support-to-Resistance polarity flip @ 16060.13; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 5611.45; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5615.70-5628.83] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5611.45; Pure PA: Support-to-Resistance polarity flip @ 5615.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

