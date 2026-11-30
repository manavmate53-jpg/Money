# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 10:22:47 UTC***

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
| **Dollar Risk ($)** | **`$1.48`** | **1.48%** of $100 equity |
| **Required Margin** | `$0.16` | Leverage 1:1000 |
| **Entry Zone** | **`3206.75 - 3213.65`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3236.34`** | 29.59 points distance |
| **Take Profit 1 (TP1)** | **`3132.77`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3088.39`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3177.16 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H1 BULLISH_IFVG [3199.87-3228.35] (IDM_SWEPT_CONFIRMED)
- POI: H4 BEARISH_IFVG [3228.68-3293.53] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 3227.20
- k-NN Analogs (k=20): 45.0% win rate, +0.57R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD100.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 3752.01 (3-candle hold); POI: H1 BULLISH_OB [3687.89-3796.54] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [3885.80-3889.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3800.12; Pure PA: Support-to-Resistance polarity flip @ 3836.69; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 36.47 (2-candle hold); POI: H4 BULLISH_IFVG [36.35-36.45] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.35; Pure PA: Support-to-Resistance polarity flip @ 36.65; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 946846.43; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [943731.50-944751.26] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [946740.97-947501.75] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 945964.61; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 229994.82; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231413.99-231753.47] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228788.38; Pure PA: Support-to-Resistance polarity flip @ 231809.32; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9720.87-9732.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9723.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: EQL swept at 1930.32 (3-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [1943.46-1971.75] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1935.52; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [1906.07-1911.21] reaches/falls below H4 invalidation 1931.45
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [88704.11-88909.41] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89075.92-89376.70] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 88925.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 120684.27 (4-candle hold); POI: H4 BULLISH_IFVG [121116.75-121118.46] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [121312.04-121985.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 121116.75; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 80244.51; awaiting 2-candle hold; Liquidity Watch: P4HH wicked at 80389.53; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [79648.63-80088.58] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 80389.53; Candlestick Trigger: BEARISH_ENGULFING
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 42000.77; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [40024.52-40766.98] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [42248.93-42999.85] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42040.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 351.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 15768.83 (3-candle hold); POI: H1 BULLISH_IFVG [15688.18-15730.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15763.75; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [5654.07-5674.35] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5671.94-5689.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5662.01; Pure PA: Support-to-Resistance polarity flip @ 5686.42

