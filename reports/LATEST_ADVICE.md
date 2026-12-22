# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-22 06:07:10 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 31/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `77` W+L trades (`46W / 31L / 7BE`)
- **Rolling Win Rate**: **59.7%**
- **Profit Factor**: **0.61** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.00**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *Emir Gams: Strict Bearish One-Time Framing (LL+LH+LC)*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.27`** | **1.27%** of $100 equity |
| **Required Margin** | `$0.14` | Leverage 1:1000 |
| **Entry Zone** | **`2887.35 - 2895.84`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2912.83`** | 25.48 points distance |
| **Take Profit 1 (TP1)** | **`2810.91`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`2772.69`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2861.87 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.8 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- M15 MSS: Bearish body close shift below 2880.60
- POI: H4 BEARISH_IFVG [2988.98-2997.44] (CLEAR_DIRECT_POI)
- Price Action: Strict Bearish One-Time Framing (LL+LH+LC)
- Pure PA: Support-to-Resistance polarity flip @ 2880.60
- k-NN Analogs (k=20): 65.0% win rate, +0.27R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Maintain strict adherence to the profit-lock stop-loss ratcheting mechanism on synthetic indices when initial expansion velocity stalls below 1.0R.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2900.70; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2843.03-2857.46] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2950.34-2958.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2864.36; Pure PA: Support-to-Resistance polarity flip @ 2911.22; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: EQL swept at 27.04 (3-candle hold); POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [27.18-28.44] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 27.08; Pure PA: Support-to-Resistance polarity flip @ 27.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 1010726.03 (4-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 244087.36 (4-candle hold); POI: H4 BEARISH_IFVG [245209.95-246817.17] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 245951.68
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 9888.07 (4-candle hold); M15 MSS: Bullish body close shift above 9882.22; POI: H4 BULLISH_OB [9847.79-9877.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [9907.56-9939.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9885.24; Pure PA: Support-to-Resistance polarity flip @ 9911.02; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [2074.86-2087.69] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [2098.83-2159.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2083.96; Pure PA: Support-to-Resistance polarity flip @ 2112.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [85569.19-85844.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [86097.93-86413.25] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85815.69; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.03R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 123284.37; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [123599.31-123958.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123464.04; Pure PA: Support-to-Resistance polarity flip @ 123638.32; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 57305.35 (2-candle hold); POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56958.03-57284.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 56902.58; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 42902.15 (4-candle hold); Liquidity: P4HH swept at 43143.60 (2-candle hold); POI: H4 BULLISH_IFVG [42488.98-42616.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [43095.98-43400.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42850.16; Pure PA: Support-to-Resistance polarity flip @ 43046.61; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 381.93; awaiting 2-candle hold; POI: H4 BEARISH_FVG [399.51-408.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 384.56
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 16052.411 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [16504.44-16525.13] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16477.54
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 13.34 pt SL risks $2.67 (2.7%), exceeding $2.00 hard cap.

