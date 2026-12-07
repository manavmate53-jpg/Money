# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 20:43:21 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `46` W+L trades (`26W / 20L / 7BE`)
- **Rolling Win Rate**: **56.5%**
- **Profit Factor**: **0.53** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.1%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.96**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: H1_SSL Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.01 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.85`** | **0.85%** of $100 equity |
| **Required Margin** | `$0.03` | Leverage 1:1000 |
| **Entry Zone** | **`3305.62 - 3317.01`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3260.11`** | 56.90 points distance |
| **Take Profit 1 (TP1)** | **`3459.26`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3544.61`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3373.91 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.7 hours (3 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: H1_SSL swept at 3253.71 (4-candle hold)
- POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI)
- Inducement Warning: Unswept IDM at 3369.25 resting in front of Bearish POI
- Pure PA: Resistance-to-Support polarity flip @ 3309.17
- k-NN Analogs (k=20): 60.0% win rate, +1.10R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict maximum position sizing parameters and mandate M15 inducement sweep confirmation prior to POI limit execution.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: POI: M15 BULLISH_OB [23.77-24.73] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.34-24.95] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 25.00; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 3428.98 pt SL risks $17.14 (17.1%), exceeding $2.00 hard cap.
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 2318.46 pt SL risks $11.59 (11.6%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 9742.42; awaiting 2-candle hold; POI: H4 BULLISH_OB [9682.88-9711.58] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9751.15-9752.04] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9732.77; Candlestick Trigger: BEARISH_ENGULFING
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2626.53; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 2756.85 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2626.53; Candlestick Trigger: BULLISH_ENGULFING
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 28.14 pt SL risks $5.63 (5.6%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [88504.00-88624.40] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [88721.17-88799.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88669.23; Pure PA: Support-to-Resistance polarity flip @ 88715.89; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [117168.36-118061.30] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [120080.23-120994.06] (IDM_SWEPT_CONFIRMED)
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 966.43 pt SL (x1.50 Jump gap buffer=1449.65 pt) risks $14.50 (14.5%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 41245.71 (2-candle hold); POI: H4 BEARISH_IFVG [41754.24-42126.69] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 41973.11; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [469.78-476.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [502.18-514.55] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 16358.18; POI: H1 BULLISH_IFVG [16337.91-16353.34] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [16397.74-16409.40] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16361.97; Pure PA: Support-to-Resistance polarity flip @ 16388.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5503.44 (2-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5510.56; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

