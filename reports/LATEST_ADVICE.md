# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-22 09:07:26 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 31/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `78` W+L trades (`46W / 32L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.59** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$87.97**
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
- JD75: H1_M15_UNALIGNED: Liquidity: PDL swept at 2911.22 (4-candle hold); M15 MSS: Bullish body close shift above 2919.60; POI: H4 BULLISH_OB [2746.65-2843.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2950.34-2958.79] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2958.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [27.07-27.40] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [27.18-28.44] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.89; Pure PA: Support-to-Resistance polarity flip @ 27.40; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [242891.54-243380.96] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [243403.44-243725.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 243614.44

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce a mandatory minimum ATR-based buffer and require at least one confirmed internal range liquidity sweep before engaging limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2911.22 (4-candle hold); M15 MSS: Bullish body close shift above 2919.60; POI: H4 BULLISH_OB [2746.65-2843.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2950.34-2958.79] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2958.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [27.07-27.40] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [27.18-28.44] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.89; Pure PA: Support-to-Resistance polarity flip @ 27.40; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [242891.54-243380.96] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [243403.44-243725.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 243614.44
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 9920.07; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9847.79-9877.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [9907.56-9939.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9922.78; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 2865.47; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2858.49-2865.34] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2988.98-2997.44] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2880.60; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2117.34 (4-candle hold); POI: H1 BULLISH_OB [2020.92-2071.69] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [2098.83-2159.24] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2104.93; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 85718.03; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [85569.19-85844.60] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [85844.60-86052.50] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85815.69; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.03R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 123261.71; awaiting 2-candle hold; Liquidity: EQH swept at 123741.12 (4-candle hold); POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [123599.31-123958.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123464.04; Pure PA: Support-to-Resistance polarity flip @ 123638.32; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 57673.40 (3-candle hold); POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [57042.02-57607.16] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 56902.58; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 43152.27 (2-candle hold); POI: H4 BULLISH_IFVG [42488.98-42616.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [43400.08-43681.00] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 43143.60; Pure PA: Support-to-Resistance polarity flip @ 43156.81; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=15.0% < 55% or avg_r=-0.47R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [376.00-376.37] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [378.20-381.93] (NO_IDM_NEEDED)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [16512.34-16551.36] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [16558.83-16575.95] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16547.45; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [5667.43-5684.61] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [5690.60-5701.98] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5692.89; Pure PA: Support-to-Resistance polarity flip @ 5700.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

