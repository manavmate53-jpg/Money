# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-13 11:17:39 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 22/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `62` W+L trades (`38W / 24L / 7BE`)
- **Rolling Win Rate**: **61.3%**
- **Profit Factor**: **0.58** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.50**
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
| **Recommended Lot Size** | **`0.06 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.35`** | **1.35%** of $100 equity |
| **Required Margin** | `$0.16` | Leverage 1:1000 |
| **Entry Zone** | **`2732.15 - 2738.15`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2712.65`** | 22.50 points distance |
| **Take Profit 1 (TP1)** | **`2791.40`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2825.15`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2763.65 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.4 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bullish HH/HL structure progression
- POI: H4 BULLISH_BREAKER [2623.41-2692.43] (NO_IDM_NEEDED)
- POI: H4 BEARISH_IFVG [2727.16-2741.20] (IDM_SWEPT_CONFIRMED)
- Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=4.00, H4 conf=0.71)
- k-NN Analogs (k=20): 65.0% win rate, +1.16R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the trailing profit-lock mechanism on synthetic indices to delay break-even activation until price crosses 1.25R, preventing premature truncation of high-probability SMC limit pullback setups.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_BREAKER [3021.82-3052.56] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [3046.96-3097.86] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 3030.55; Pure PA: Support-to-Resistance polarity flip @ 3088.58; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 25.10; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 25.07; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 25.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [993857.77-994866.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 993819.28; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 251111.54 (4-candle hold); POI: H4 BULLISH_FVG [247644.35-250038.21] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [250567.31-250968.38] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 251111.54; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9717.29-9751.23] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [9776.29-9782.37] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9781.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2271.87; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2274.95-2340.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2269.64; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [87686.34-87897.32] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 117353.62 (4-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [117168.36-118061.30] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 117596.14; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [62917.65-63044.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [63935.54-64580.19] (NO_IDM_NEEDED)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 41968.67 (4-candle hold); POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [42427.35-43547.78] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42415.01; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [490.50-491.94] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 501.02 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 486.37; Pure PA: Support-to-Resistance polarity flip @ 493.03
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 16153.15 (3-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16131.93; Pure PA: Support-to-Resistance polarity flip @ 16222.13; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 5591.53; awaiting 2-candle hold; Liquidity: BSL swept at 5594.12 (2-candle hold); POI: H4 BULLISH_IFVG [5564.32-5581.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5610.70-5621.07] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5591.05; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

