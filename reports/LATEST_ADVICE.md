# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-09 20:25:12 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 19/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `54` W+L trades (`31W / 23L / 7BE`)
- **Rolling Win Rate**: **57.4%**
- **Profit Factor**: **0.52** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.66**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: PDH Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.43`** | **1.43%** of $100 equity |
| **Required Margin** | `$0.14` | Leverage 1:1000 |
| **Entry Zone** | **`2802.85 - 2809.51`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2831.37`** | 28.52 points distance |
| **Take Profit 1 (TP1)** | **`2731.55`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2676.74`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2774.33 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.8 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: PDH swept at 2787.33 (2-candle hold)
- POI: H1 BULLISH_FVG [2727.12-2750.23] (IDM_SWEPT_CONFIRMED)
- POI: H1 BEARISH_BREAKER [2754.74-2788.56] (NO_IDM_NEEDED)
- Pure PA: Resistance-to-Support polarity flip @ 2729.42
- Pure PA: Support-to-Resistance polarity flip @ 2749.88
- k-NN Analogs (k=20): 70.0% win rate, +1.45R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory M15 candle close confirmation and a minimum of 3 sweep candles prior to entering limit pullbacks on Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 3185.06 (4-candle hold); POI: M15 BULLISH_IFVG [3199.23-3199.71] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3219.10-3253.71] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3239.24; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 25.41; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 24.91; Pure PA: Support-to-Resistance polarity flip @ 24.83; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 991182.07; awaiting 2-candle hold; POI: H4 BULLISH_FVG [987192.90-988392.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 995804.34
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 242438.15 (4-candle hold); Liquidity Watch: P4HH wicked at 243828.85; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [240808.41-242910.22] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [242910.22-245513.13] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 242438.15; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 9808.54; Inducement Warning: Unswept IDM at 9717.29 resting in front of Bullish POI
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2274.95-2340.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2340.89-2354.26] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2340.89; Pure PA: Support-to-Resistance polarity flip @ 2366.94; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: RISK_CAP_EXCEEDED: Risk $1.66 exceeds live advisor $1.50 (1.5%) ceiling
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [121695.84-123424.13] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [122384.04-122601.53] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 121885.02; Pure PA: Support-to-Resistance polarity flip @ 122601.53; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [67804.24-68055.75] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 67804.24; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 42746.16; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [41695.87-41790.49] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42937.13-43893.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42746.16; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 504.60; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 510.80; POI: H4 BULLISH_OB [478.26-493.13] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [506.92-514.60] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 511.27; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 16281.22 (4-candle hold); POI: H4 BULLISH_IFVG [16233.39-16252.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16217.84; Pure PA: Support-to-Resistance polarity flip @ 16252.48; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; MACRO_INVALIDATED: BEARISH SL 16316.23 sits beyond H4 invalidation 16307.22
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5526.58 (2-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5581.73-5615.19] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5529.96; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

