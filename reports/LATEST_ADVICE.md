# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-22 05:22:23 UTC***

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
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.34`** | **1.34%** of $100 equity |
| **Required Margin** | `$0.14` | Leverage 1:1000 |
| **Entry Zone** | **`2893.70 - 2902.65`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2920.55`** | 26.85 points distance |
| **Take Profit 1 (TP1)** | **`2813.15`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`2772.87`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2866.85 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.9 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: P4HL wicked at 2880.60; awaiting 3-candle hold
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_IFVG [2988.98-2997.44] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 2880.60
- Candlestick Trigger: BULLISH_PIN_BAR
- k-NN Analogs (k=20): 65.0% win rate, +0.27R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Maintain strict adherence to the profit-lock stop-loss ratcheting mechanism on synthetic indices when initial expansion velocity stalls below 1.0R.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2900.82; awaiting 3-candle hold; POI: H4 BULLISH_OB [2746.65-2843.03] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2950.34-2958.79] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2864.36; Pure PA: Support-to-Resistance polarity flip @ 2958.79; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 26.18; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 26.69; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [27.18-28.44] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 27.08; Pure PA: Support-to-Resistance polarity flip @ 27.40; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 1016902.24; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1020928.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 244087.36; awaiting 2-candle hold; POI: H4 BEARISH_IFVG [245209.95-246817.17] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 245951.68
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 9888.07 (2-candle hold); M15 MSS: Bullish body close shift above 9882.22; POI: H4 BULLISH_OB [9847.79-9877.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9884.97-9891.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9882.12; Pure PA: Support-to-Resistance polarity flip @ 9897.55; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [2038.43-2100.75] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2107.42-2121.52] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2083.96; Pure PA: Support-to-Resistance polarity flip @ 2112.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 85921.78 (3-candle hold); POI: H4 BULLISH_BREAKER [85569.19-85844.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [86097.93-86413.25] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85815.69; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [123328.32-123467.34] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 123258.18; Pure PA: Support-to-Resistance polarity flip @ 123638.32; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 57305.35 (2-candle hold); POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56958.03-57284.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 56902.58; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 42902.15 (2-candle hold); POI: H4 BULLISH_IFVG [42488.98-42616.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [43095.98-43400.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42850.16; Pure PA: Support-to-Resistance polarity flip @ 43046.61; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [399.51-408.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 384.56
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 29.42 pt SL risks $5.88 (5.9%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 5681.02; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5645.92-5658.67] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [5690.60-5701.98] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5677.56; Pure PA: Support-to-Resistance polarity flip @ 5700.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

