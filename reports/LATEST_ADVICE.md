# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-21 12:48:07 UTC***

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
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: PDH Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.01 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.84`** | **0.84%** of $100 equity |
| **Required Margin** | `$0.03` | Leverage 1:1000 |
| **Entry Zone** | **`2928.93 - 2941.45`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2984.62`** | 55.69 points distance |
| **Take Profit 1 (TP1)** | **`2761.86`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`2678.32`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2873.24 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **3.2 hours (3 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: PDH swept at 2998.12 (4-candle hold)
- Inducement Warning: Unswept IDM at 2911.22 resting in front of Bullish POI
- POI: H4 BEARISH_IFVG [2950.34-2958.79] (NO_IDM_NEEDED)
- Pure PA: Resistance-to-Support polarity flip @ 2930.81
- Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT
- k-NN Analogs (k=20): 65.0% win rate, +0.58R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce strict M15 candle close confirmation and minimum sweep candle count before allowing any limit pullback execution on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 26.01 (3-candle hold); M15 MSS: Bullish body close shift above 25.99; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [27.18-28.44] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 27.07; Pure PA: Support-to-Resistance polarity flip @ 27.40; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.05R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1020336.31 (4-candle hold); M15 MSS: Bearish body close shift below 1015975.30; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1020928.32; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ50V**: MACRO_INVALIDATED: Liquidity Watch: H1_SSL wicked at 247310.24; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [246755.04-246863.36] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 247691.78; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; MACRO_INVALIDATED: BEARISH entry zone [248493.03-248776.75] reaches/exceeds H4 invalidation 247691.78
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 9834.47 resting in front of Bullish POI; POI: H4 BEARISH_BREAKER [9907.56-9939.17] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9905.46; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2937.44; awaiting 3-candle hold; Inducement Warning: Unswept IDM at 2766.46 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [2988.98-2997.44] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2967.86; Pure PA: Support-to-Resistance polarity flip @ 2997.44; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ100V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [2063.21-2102.04] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2091.08-2112.93] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2112.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 84862.16 (4-candle hold); POI: H1 BULLISH_FVG [85125.87-85216.33] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85227.44; Pure PA: Support-to-Resistance polarity flip @ 85375.84; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 123733.21 (2-candle hold); POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 124117.68 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 123464.04; Pure PA: Support-to-Resistance polarity flip @ 123881.14; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 56693.39 (4-candle hold); POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [58200.68-59118.04] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 57628.20; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 375.50 pt SL risks $3.75 (3.8%), exceeding $2.00 hard cap.
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 392.55; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [402.06-408.49] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 392.68; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 16183.90; POI: H4 BULLISH_FVG [16214.81-16302.01] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5699.63 (5-candle hold); POI: H4 BULLISH_FVG [5645.92-5658.67] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [5675.11-5681.64] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5648.40; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

