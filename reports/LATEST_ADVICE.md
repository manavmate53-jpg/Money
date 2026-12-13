# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-13 16:20:44 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 22/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `64` W+L trades (`38W / 26L / 7BE`)
- **Rolling Win Rate**: **59.4%**
- **Profit Factor**: **0.52** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.05**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD10`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.01 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.47`** | **1.47%** of $100 equity |
| **Required Margin** | `$0.87` | Leverage 1:1000 |
| **Entry Zone** | **`87427.67 - 87457.09`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`87525.72`** | 98.05 points distance |
| **Take Profit 1 (TP1)** | **`87182.54`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`87168.13`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`87329.62 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.3 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: H1_SSL wicked at 87310.40; awaiting 3-candle hold
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_FVG [87271.14-87294.96] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [87404.40-87610.48] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 70.0% win rate, +1.00R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Mandate a minimum of 3 confirmation candles following an inducement sweep before entering on M15 POI, and enforce wider ATR buffers on volatile synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3072.24-3088.58] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BEARISH entry zone [3209.67-3220.90] reaches/exceeds H4 invalidation 2856.06
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 25.10; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.07; Pure PA: Support-to-Resistance polarity flip @ 25.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 985303.05
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 252977.24 (4-candle hold); POI: H4 BULLISH_FVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 251947.98; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [9742.01-9787.63] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9788.39-9800.76] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9799.33
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2692.43-2748.70] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [2794.93-2808.30] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.21R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2314.30 (3-candle hold); POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2274.95-2340.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2270.62; Pure PA: Support-to-Resistance polarity flip @ 2338.28; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 118536.97; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [118190.94-118388.49] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [118921.70-119688.20] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 118190.94; Pure PA: Support-to-Resistance polarity flip @ 118985.84; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: MACRO_INVALIDATED: Liquidity Watch: SSL wicked at 62721.28; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [62675.53-62739.73] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [63935.54-64580.19] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BEARISH entry zone [62996.72-63111.58] reaches/exceeds H4 invalidation 62721.28
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [42728.29-42793.41] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43123.19-43357.62] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42759.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 496.97 (4-candle hold); POI: H1 BULLISH_IFVG [490.48-492.12] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [492.12-498.71] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 490.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16131.93; Pure PA: Support-to-Resistance polarity flip @ 16180.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5566.28 (4-candle hold); POI: H4 BULLISH_IFVG [5564.32-5581.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5610.70-5621.07] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5594.12; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)

