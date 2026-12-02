# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 10:32:35 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 11/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `25` W+L trades (`14W / 11L / 7BE`)
- **Rolling Win Rate**: **56.0%**
- **Profit Factor**: **0.40** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.60**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.85 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`29.71 - 29.81`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`30.06`** | 0.35 points distance |
| **Take Profit 1 (TP1)** | **`28.84`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`28.51`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`29.36 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.2 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 29.56 (2-candle hold)
- POI: H1 BULLISH_FVG [28.99-29.16] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [29.56-29.89] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 29.89
- k-NN Analogs (k=20): 60.0% win rate, +0.97R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce minimum hold time before break-even activation on Jump Indices to prevent premature stopouts on minor retracements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [3889.73-3997.39] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [4200.12-4324.07] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2271.72 pt SL risks $11.36 (11.4%), exceeding $2.00 hard cap.
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1220.80 pt SL risks $6.10 (6.1%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9752.77-9759.64] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9742.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3154.29-3155.31] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3228.68-3293.53] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 3169.18; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [1935.52-2028.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2088.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: BSL swept at 90023.08 (2-candle hold); POI: H4 BULLISH_BREAKER [89331.57-89639.30] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 89844.08; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 117448.64 (4-candle hold); POI: M15 BULLISH_FVG [117639.25-117733.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: POI: H1 BULLISH_BREAKER [73235.75-73609.22] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [73871.31-75249.73] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 73077.95; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 41459.43 (4-candle hold); POI: H1 BEARISH_BREAKER [41878.34-42544.60] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41756.20; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 4.69 pt SL risks $2.34 (2.3%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15879.87-16042.01] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 15863.65; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 5588.27 (3-candle hold); POI: H4 BULLISH_IFVG [5571.18-5583.20] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5570.58; Pure PA: Support-to-Resistance polarity flip @ 5583.20; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)

