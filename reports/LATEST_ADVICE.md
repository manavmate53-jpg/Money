# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 00:07:19 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `17` W+L trades (`7W / 10L / 7BE`)
- **Rolling Win Rate**: **41.2%**
- **Profit Factor**: **0.31** (Target: $\ge 1.50$)
- **Max Drawdown**: **6.5%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.47**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: BSL Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.34`** | **1.34%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`3826.90 - 3836.32`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3871.67`** | 44.77 points distance |
| **Take Profit 1 (TP1)** | **`3714.98`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3691.89`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3782.13 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.8 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: BSL swept at 3855.86 (4-candle hold)
- POI: H4 BULLISH_IFVG [3775.07-3802.25] (NO_IDM_NEEDED)
- POI: H1 BEARISH_OB [3802.25-3883.63] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 3807.09
- Pure PA: Support-to-Resistance polarity flip @ 3802.25
- k-NN Analogs (k=20): 70.0% win rate, +1.45R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD10.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 951914.49 (3-candle hold); M15 MSS: Bearish body close shift below 949502.64; Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [951622.32-952428.12] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 949401.79; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [230959.97-231809.32] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [234775.63-234990.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 231347.76; MACRO_INVALIDATED: BULLISH entry zone [231272.24-231538.23] reaches/falls below H4 invalidation 231494.73
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 10.51 pt SL risks $2.10 (2.1%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [3116.48-3124.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3130.54-3136.43] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3136.43; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2018.62 (5-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1964.01-2018.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1997.82; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [88559.96-88692.00] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [88925.55-89229.62] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88925.55; MACRO_INVALIDATED: BEARISH entry zone [89063.08-89092.09] reaches/exceeds H4 invalidation 88998.14
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 119705.39; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [119760.26-119923.31] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 119923.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [78798.85-79453.24] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 79996.38
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_IFVG [42120.69-42290.34] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42000.77; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [347.44-349.59] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [352.04-352.31] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 351.97; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15736.48; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [5654.07-5674.35] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [5669.34-5688.19] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5667.62

