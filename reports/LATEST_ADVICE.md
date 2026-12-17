# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-17 09:48:12 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 26/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `69` W+L trades (`41W / 28L / 7BE`)
- **Rolling Win Rate**: **59.4%**
- **Profit Factor**: **0.63** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.66**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`CRASH1000`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *Emir Gams: Strict Bullish One-Time Framing (HH+HL+HC)*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.2 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.44`** | **1.44%** of $100 equity |
| **Required Margin** | `$1.13` | Leverage 1:1000 |
| **Entry Zone** | **`5631.66 - 5633.58`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`5625.41`** | 7.21 points distance |
| **Take Profit 1 (TP1)** | **`5650.65`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`5661.46`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`5641.75 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.0 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bullish HH/HL structure progression
- M15 MSS: Bullish body close shift above 5613.91
- POI: H4 BULLISH_IFVG [5581.01-5612.78] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_OB [5612.78-5635.60] (IDM_SWEPT_CONFIRMED)
- Price Action: Strict Bullish One-Time Framing (HH+HL+HC)
- Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.97, H4 conf=0.71)
- k-NN Analogs (k=20): 55.0% win rate, +0.81R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce a mandatory M15 candle close confirmation past the inducement level and require a minimum ATR buffer of 0.50 on stop-loss placements for all Jump indices to prevent noise stop-outs.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 2955.55 (4-candle hold); M15 MSS: Bearish body close shift below 2927.26; POI: H4 BULLISH_IFVG [2862.50-2890.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2905.54; Pure PA: Support-to-Resistance polarity flip @ 2926.38; MACRO_INVALIDATED: BEARISH entry zone [2932.77-2943.70] reaches/exceeds H4 invalidation 2795.40
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.97-25.40] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 25.83 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 25.27; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: SSL swept at 1017887.50 (2-candle hold); M15 MSS: Bearish body close shift below 1021392.95; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1022391.42; MACRO_INVALIDATED: BULLISH entry zone [1009991.80-1010711.69] reaches/falls below H4 invalidation 1012214.56
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [247644.35-250038.21] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [253128.08-256711.60] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9865.58; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.21R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2996.26; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [2989.29-2991.52] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [2991.49-3002.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2968.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2472.95 (3-candle hold); POI: H4 BULLISH_IFVG [2415.95-2464.90] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2464.90-2600.04] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: MACRO_INVALIDATED: Liquidity: P4HH swept at 86446.68 (3-candle hold); POI: H1 BULLISH_IFVG [86299.83-86316.84] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [86515.95-86835.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 86276.84; Pure PA: Support-to-Resistance polarity flip @ 86513.42; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH SL 86486.21 sits beyond H4 invalidation 86480.69
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [122029.76-122319.42] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [121695.84-123424.13] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- **JD50**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [60333.54-60362.81] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [60938.47-61566.60] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [60124.53-60221.08] reaches/falls below H4 invalidation 62143.79
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [43048.93-43216.43] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [43989.67-44422.07] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 43316.85; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: MACRO_INVALIDATED: Liquidity: P4HH swept at 436.45 (2-candle hold); POI: H4 BULLISH_IFVG [431.31-435.60] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [448.15-448.84] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 430.27; Pure PA: Support-to-Resistance polarity flip @ 435.60; MACRO_INVALIDATED: BEARISH entry zone [447.78-448.87] reaches/exceeds H4 invalidation 444.51
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [16091.06-16111.00] (CLEAR_DIRECT_POI); Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

