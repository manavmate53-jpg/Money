# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-22 03:27:11 UTC***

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
| **Dollar Risk ($)** | **`$1.36`** | **1.36%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`2946.96 - 2956.04`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2974.19`** | 27.23 points distance |
| **Take Profit 1 (TP1)** | **`2865.27`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`2824.43`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2919.73 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.0 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H1 BULLISH_FVG [2921.52-2922.05] (NO_IDM_NEEDED)
- POI: H4 BEARISH_IFVG [2988.98-2997.44] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 2930.79
- k-NN Analogs (k=20): 60.0% win rate, +0.20R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Maintain strict adherence to the profit-lock stop-loss ratcheting mechanism on synthetic indices when initial expansion velocity stalls below 1.0R.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2818.70 (4-candle hold); POI: H1 BULLISH_FVG [2815.01-2818.20] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2875.89-2987.86] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2837.60; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 26.18 (4-candle hold); POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [27.18-28.44] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.77; Pure PA: Support-to-Resistance polarity flip @ 26.75; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [997634.61-1003359.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 1011077.26; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [9847.79-9877.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9884.97-9891.15] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9888.07; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [2020.92-2071.69] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2083.42-2096.69] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2083.96; Pure PA: Support-to-Resistance polarity flip @ 2112.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [85331.61-85375.84] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85634.45; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 123447.54; awaiting 2-candle hold; Liquidity Watch: EQH wicked at 123741.12; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [123959.00-124281.22] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123464.04; Pure PA: Support-to-Resistance polarity flip @ 123733.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56958.03-57284.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 56567.57; Pure PA: Support-to-Resistance polarity flip @ 56749.17
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 42360.36 (2-candle hold); POI: H4 BULLISH_IFVG [42488.98-42616.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [43095.98-43400.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42850.16; Pure PA: Support-to-Resistance polarity flip @ 43046.61; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 384.56 (3-candle hold); POI: H4 BEARISH_IFVG [402.06-408.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 390.06; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 41.72 pt SL risks $8.34 (8.3%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5692.89-5700.24] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [5721.50-5721.54] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5717.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

