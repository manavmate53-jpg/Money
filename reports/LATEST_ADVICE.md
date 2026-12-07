# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 04:12:58 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `41` W+L trades (`24W / 17L / 7BE`)
- **Rolling Win Rate**: **58.5%**
- **Profit Factor**: **0.58** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.78**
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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3295.98-3330.80] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 3369.25 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 3282.63; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 26.79; awaiting 3-candle hold; POI: H4 BULLISH_FVG [26.41-26.67] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 34.5 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 26.89; Pure PA: Support-to-Resistance polarity flip @ 27.26
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2732.72 pt SL risks $13.66 (13.7%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 240650.05; POI: H4 BULLISH_FVG [239463.25-240310.19] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [241339.71-242311.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 238884.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce a strict requirement for at least 3 confirmation candles following an inducement sweep before allowing limit execution on JD10.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3295.98-3330.80] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 3369.25 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 3282.63; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 26.79; awaiting 3-candle hold; POI: H4 BULLISH_FVG [26.41-26.67] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 34.5 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 26.89; Pure PA: Support-to-Resistance polarity flip @ 27.26
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2732.72 pt SL risks $13.66 (13.7%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 240650.05; POI: H4 BULLISH_FVG [239463.25-240310.19] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [241339.71-242311.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 238884.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 9747.28; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [9732.77-9747.28] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9751.15-9752.04] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 9732.77; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2700.78 (5-candle hold); POI: H1 BULLISH_FVG [2722.19-2723.28] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2779.92-2859.10] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2737.10; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2133.18; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2123.33-2146.14] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2155.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 139.84 pt SL (x1.50 Jump gap buffer=209.76 pt) risks $2.10 (2.1%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [115451.19-116740.32] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 117751.88; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 69101.67; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [68795.39-68829.95] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 69200.43; Pure PA: Support-to-Resistance polarity flip @ 69107.69; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42459.83-42813.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 41754.24; Pure PA: Support-to-Resistance polarity flip @ 42501.06; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 517.20; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [510.95-514.25] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [508.15-522.35] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 510.95; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [16468.99-16489.57] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16421.25; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5520.09 (4-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5523.05; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

