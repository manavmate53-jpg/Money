# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 23:47:23 UTC***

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
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.01 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.99`** | **0.99%** of $100 equity |
| **Required Margin** | `$0.04` | Leverage 1:1000 |
| **Entry Zone** | **`3813.16 - 3822.41`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3879.25`** | 66.09 points distance |
| **Take Profit 1 (TP1)** | **`3647.93`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3548.80`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3747.07 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.6 hours (3 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 3855.86 (3-candle hold)
- POI: H4 BULLISH_IFVG [3775.07-3802.25] (NO_IDM_NEEDED)
- POI: H4 BEARISH_OB [3889.73-3997.39] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 3807.09
- Pure PA: Support-to-Resistance polarity flip @ 3802.25
- k-NN Analogs (k=20): 65.0% win rate, +1.27R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD10.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 951914.49 (2-candle hold); Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [951622.32-952428.12] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 951914.49; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 235505.46 (4-candle hold); POI: H4 BULLISH_IFVG [230959.97-231809.32] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [234775.63-234990.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9748.60 (4-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9738.59; Pure PA: Support-to-Resistance polarity flip @ 9758.04; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [3116.48-3124.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3154.29-3155.31] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3136.43
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2020.86 (4-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1964.01-2018.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1997.82; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDL swept at 88925.55 (2-candle hold); POI: H4 BULLISH_FVG [88559.96-88692.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [89331.57-89639.30] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 89202.20; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 122039.15 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 119923.31; Candlestick Trigger: BEARISH_PIN_BAR
- **JD50**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [78798.85-79453.24] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 79996.38
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42526.52; Pure PA: Support-to-Resistance polarity flip @ 42517.65; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 352.31; POI: M15 BULLISH_OB [348.23-351.04] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 356.86; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15736.48; Pure PA: Support-to-Resistance polarity flip @ 15728.39; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5667.62 (2-candle hold); Liquidity: BSL swept at 5691.50 (4-candle hold); POI: H4 BULLISH_IFVG [5654.07-5674.35] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [5669.34-5688.19] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

