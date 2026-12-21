# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-21 17:37:47 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 30/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `76` W+L trades (`45W / 31L / 7BE`)
- **Rolling Win Rate**: **59.2%**
- **Profit Factor**: **0.60** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.73**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HL Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.03 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.41`** | **1.41%** of $100 equity |
| **Required Margin** | `$0.09` | Leverage 1:1000 |
| **Entry Zone** | **`2850.54 - 2860.32`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2829.09`** | 31.23 points distance |
| **Take Profit 1 (TP1)** | **`2954.01`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`2962.99`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2891.55 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.8 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HL swept at 2837.60 (3-candle hold)
- POI: H4 BEARISH_FVG [2875.89-2987.86] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 2911.22
- k-NN Analogs (k=20): 60.0% win rate, +0.29R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce strict M15 candle close confirmation and minimum sweep candle count before allowing any limit pullback execution on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 26.38; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [26.51-27.01] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 26.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: SSL swept at 247691.78 (3-candle hold); POI: M15 BULLISH_OB [245951.68-247107.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248118.32; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [247401.76-247750.88] reaches/falls below H4 invalidation 248118.32
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [9914.11-9915.15] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [9907.56-9939.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9914.11; Pure PA: Support-to-Resistance polarity flip @ 9931.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2934.88 (4-candle hold); Liquidity Watch: EQH wicked at 2991.03; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 2962.65; POI: M15 BULLISH_IFVG [2975.83-2980.73] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2988.98-2997.44] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2967.86; Pure PA: Support-to-Resistance polarity flip @ 2997.44; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [2020.92-2071.69] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2038.43-2100.75] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2063.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_BREAKER [85128.96-85331.61] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [85375.84-85614.95] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85329.49; Pure PA: Support-to-Resistance polarity flip @ 85375.84; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 123447.54 (3-candle hold); Liquidity: P4HH swept at 123929.20 (2-candle hold); POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [123603.84-124182.49] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123464.04; Pure PA: Support-to-Resistance polarity flip @ 123733.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56958.03-57284.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 56567.57; Pure PA: Support-to-Resistance polarity flip @ 56693.39; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [42787.04-43226.36] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 44150.3527 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 43666.87
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [393.84-393.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [402.06-408.49] (NO_IDM_NEEDED)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 16364.15 (4-candle hold); POI: H4 BULLISH_BREAKER [16104.75-16181.64] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16245.73-16302.01] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16183.90; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.84 exceeds live advisor $1.50 (1.5%) ceiling

