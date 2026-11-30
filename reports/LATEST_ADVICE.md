# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 04:42:19 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 9/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `13` W+L trades (`5W / 8L / 7BE`)
- **Rolling Win Rate**: **38.5%**
- **Profit Factor**: **0.33** (Target: $\ge 1.50$)
- **Max Drawdown**: **5.2%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.82**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: SSL Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`1.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.04` | Leverage 1:1000 |
| **Entry Zone** | **`37.08 - 37.26`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`36.22`** | 0.95 points distance |
| **Take Profit 1 (TP1)** | **`39.55`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`40.97`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`38.30 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.9 hours (3 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: SSL swept at 36.45 (4-candle hold)
- POI: H4 BULLISH_IFVG [36.35-36.45] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI)
- Price Action: Strict Bullish One-Time Framing (HH+HL+HC)
- Pure PA: Resistance-to-Support polarity flip @ 36.35
- Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.00, H4 conf=0.70)
- k-NN Analogs (k=20): 50.0% win rate, +0.66R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD100.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: EQL swept at 3904.68 (2-candle hold); POI: H4 BULLISH_IFVG [3834.36-3905.50] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [3967.72-3969.02] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3921.13; MACRO_INVALIDATED: BULLISH entry zone [3817.81-3828.81] reaches/falls below H4 invalidation 3835.31
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [934300.03-936555.56] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [941672.02-945528.88] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 937975.04; Pure PA: Support-to-Resistance polarity flip @ 938953.58; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 225659.47 (3-candle hold); POI: H4 BULLISH_IFVG [224747.76-225299.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [227582.43-228080.97] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 228486.75; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 11.58 pt SL risks $2.32 (2.3%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [3228.68-3293.53] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3290.51-3363.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3231.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [1958.47-1995.78] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [2019.03-2031.92] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1971.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 89508.44 (2-candle hold); POI: H4 BULLISH_IFVG [89336.80-89415.55] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [89567.26-89621.49] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 89508.44; Pure PA: Support-to-Resistance polarity flip @ 89602.19; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [120064.99-120844.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [121116.75-121118.46] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 121175.21; Pure PA: Support-to-Resistance polarity flip @ 121118.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 520.85 pt SL (x1.50 Jump gap buffer=781.27 pt) risks $7.81 (7.8%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 43507.71 (2-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43358.45; Pure PA: Support-to-Resistance polarity flip @ 43394.08; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_100**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [356.49-357.06] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 364.32; Pure PA: Support-to-Resistance polarity flip @ 370.64; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 15763.75 (2-candle hold); POI: H4 BULLISH_FVG [15660.82-15668.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15763.75; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 5643.20 (4-candle hold); POI: H4 BULLISH_IFVG [5627.82-5644.09] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5671.94-5689.63] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

