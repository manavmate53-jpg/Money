# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-13 10:48:23 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 22/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `61` W+L trades (`37W / 24L / 7BE`)
- **Rolling Win Rate**: **60.7%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.26**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.07 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.49`** | **1.49%** of $100 equity |
| **Required Margin** | `$0.19` | Leverage 1:1000 |
| **Entry Zone** | **`2689.93 - 2694.91`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2673.56`** | 21.35 points distance |
| **Take Profit 1 (TP1)** | **`2748.28`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2780.31`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2716.26 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.4 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bullish HH/HL structure progression
- POI: H4 BULLISH_BREAKER [2623.41-2692.43] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [2692.43-2748.70] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 2670.91
- Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT
- k-NN Analogs (k=20): 60.0% win rate, +1.10R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce strict M15 candle close confirmation and displacement prior to POI limit order execution to prevent premature entry traps.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2978.23-3015.15] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [3046.96-3097.86] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 3088.58; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: EQL swept at 24.48 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [25.07-25.28] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 25.28; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [993857.77-994866.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 993819.28; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 251111.54 (2-candle hold); POI: H4 BULLISH_FVG [247644.35-250038.21] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [250567.31-250968.38] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 251111.54; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9742.01-9787.63] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9788.39-9800.76] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9781.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2274.95-2340.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2269.64; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [87686.34-87897.32] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 117353.62 (2-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [117168.36-118061.30] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 117596.14; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- **JD50**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [63120.32-63219.66] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [63935.54-64580.19] (NO_IDM_NEEDED); MACRO_INVALIDATED: BULLISH entry zone [63031.08-63141.20] reaches/falls below H4 invalidation 66629.37
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 41968.67 (2-candle hold); POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [42427.35-43547.78] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 41772.83; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_BREAKER [488.57-492.94] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [491.58-493.52] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 486.37; Pure PA: Support-to-Resistance polarity flip @ 493.03
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQH swept at 16158.51 (2-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16131.93; Pure PA: Support-to-Resistance polarity flip @ 16133.67; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5591.53 (2-candle hold); Liquidity: P4HH swept at 5617.54 (4-candle hold); M15 MSS: Bearish body close shift below 5599.13; POI: H4 BULLISH_IFVG [5564.32-5581.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5610.70-5621.07] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5591.05; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

