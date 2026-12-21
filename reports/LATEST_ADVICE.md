# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-21 23:09:34 UTC***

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
- JD75: MACRO_INVALIDATED: Liquidity Watch: P4HL wicked at 2815.31; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [2788.02-2792.75] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2950.34-2958.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2815.31; MACRO_INVALIDATED: BULLISH entry zone [2777.04-2788.97] reaches/falls below H4 invalidation 3017.57
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 26.77; awaiting 3-candle hold; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [26.51-27.01] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 26.75; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQL swept at 1016410.13 (3-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: SSL swept at 247691.78 (4-candle hold); Liquidity Watch: BSL wicked at 248118.32; awaiting 2-candle hold; POI: M15 BULLISH_FVG [246982.81-247774.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248118.32; Pure PA: Support-to-Resistance polarity flip @ 247691.78; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce strict M15 candle close confirmation and minimum sweep candle count before allowing any limit pullback execution on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity Watch: P4HL wicked at 2815.31; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [2788.02-2792.75] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2950.34-2958.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2815.31; MACRO_INVALIDATED: BULLISH entry zone [2777.04-2788.97] reaches/falls below H4 invalidation 3017.57
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 26.77; awaiting 3-candle hold; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [26.51-27.01] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 26.75; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 1016410.13 (3-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 247691.78 (4-candle hold); Liquidity Watch: BSL wicked at 248118.32; awaiting 2-candle hold; POI: M15 BULLISH_FVG [246982.81-247774.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248118.32; Pure PA: Support-to-Resistance polarity flip @ 247691.78; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [9847.79-9877.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9884.97-9891.15] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9888.07
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [2988.98-2997.44] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2930.79
- **1HZ100V**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [2104.92-2106.01] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2167.50-2213.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2083.96; Pure PA: Support-to-Resistance polarity flip @ 2112.93; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 85736.35 (4-candle hold); POI: H4 BULLISH_IFVG [85331.61-85375.84] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85402.90; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQH swept at 124479.26 (4-candle hold); POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 124201.50; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56958.03-57284.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 56902.58
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 42735.41 (4-candle hold); POI: H4 BULLISH_IFVG [42787.04-43226.36] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [43095.98-43400.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42850.16; Pure PA: Support-to-Resistance polarity flip @ 43046.61; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 388.95 (4-candle hold); POI: M15 BULLISH_OB [386.49-388.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [402.06-408.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 390.06; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 16298.18; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [16258.44-16294.12] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16312.98-16331.62] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16241.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5706.21 (2-candle hold); POI: H4 BULLISH_FVG [5677.56-5686.31] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [5708.36-5712.64] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5692.89; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

