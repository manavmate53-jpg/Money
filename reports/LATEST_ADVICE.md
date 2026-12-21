# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-21 23:47:50 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 31/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `76` W+L trades (`45W / 31L / 7BE`)
- **Rolling Win Rate**: **59.2%**
- **Profit Factor**: **0.60** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.73**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`STANDBY`** *(0/15 instruments passed all $100 execution gates)*
- **Directional Bias**: **NEUTRAL_NO_TRADE**
- **Market Regime**: `STANDBY_NO_ACTIONABLE_SETUP`
- **Primary Strategy**: `NONE`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.0 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.00`** | **0.0%** of $100 equity |
| **Required Margin** | `$0.00` | Leverage 1:1000 |
| **Entry Zone** | **`STANDBY (0/15 Actionable Setups)`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`N/A (Standby)`** | 0.00 points distance |
| **Take Profit 1 (TP1)** | **`N/A (Standby)`** | Planned R:R: **N/A (No Active Setup)** |
| **Take Profit 2 (TP2)** | **`N/A (Standby)`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`N/A (Standby)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **N/A (Awaiting Valid Entry)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- STEPINDEX: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- JD75: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [2746.65-2788.02] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3089.69 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2815.31; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [2760.41-2774.26] reaches/falls below H4 invalidation 3017.57
- JD100: H1_M15_UNALIGNED: Liquidity: EQL swept at 27.04 (3-candle hold); Liquidity Watch: BSL wicked at 27.30; awaiting 3-candle hold; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [27.18-28.44] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.77; Pure PA: Support-to-Resistance polarity flip @ 27.40; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 1013694.27; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: SSL swept at 247691.78 (4-candle hold); POI: M15 BULLISH_IFVG [248445.66-248658.04] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248118.32; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce strict M15 candle close confirmation and minimum sweep candle count before allowing any limit pullback execution on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [2746.65-2788.02] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3089.69 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2815.31; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [2760.41-2774.26] reaches/falls below H4 invalidation 3017.57
- **JD100**: H1_M15_UNALIGNED: Liquidity: EQL swept at 27.04 (3-candle hold); Liquidity Watch: BSL wicked at 27.30; awaiting 3-candle hold; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [27.18-28.44] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.77; Pure PA: Support-to-Resistance polarity flip @ 27.40; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 1013694.27; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 247691.78 (4-candle hold); POI: M15 BULLISH_IFVG [248445.66-248658.04] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248118.32; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [9847.79-9877.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9884.97-9891.15] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9888.07
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2907.93 (4-candle hold); POI: M15 BULLISH_IFVG [2918.89-2919.78] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2988.98-2997.44] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2930.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 2108.80 (2-candle hold); POI: H1 BULLISH_BREAKER [2038.43-2100.75] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [2098.83-2159.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2083.96; Pure PA: Support-to-Resistance polarity flip @ 2112.93; MACRO_INVALIDATED: BEARISH SL 2142.38 sits beyond H4 invalidation 2127.86
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 85736.35 (4-candle hold); POI: H4 BULLISH_IFVG [85331.61-85375.84] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85634.45; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 123913.69; awaiting 2-candle hold; POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [123959.00-124281.22] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 123464.04; Pure PA: Support-to-Resistance polarity flip @ 123733.21
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56958.03-57284.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 56902.58
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 42902.15 (2-candle hold); POI: H4 BULLISH_IFVG [42787.04-43226.36] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [43095.98-43400.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42850.16; Pure PA: Support-to-Resistance polarity flip @ 43046.61; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 388.95 (4-candle hold); M15 MSS: Bullish body close shift above 393.21; POI: H1 BULLISH_IFVG [392.86-393.08] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [402.06-408.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 403.04; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [16258.44-16294.12] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [16331.62-16384.59] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16241.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5677.56-5686.31] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5692.89; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

