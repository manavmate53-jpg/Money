# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 13:52:43 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `50` W+L trades (`29W / 21L / 7BE`)
- **Rolling Win Rate**: **58.0%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.65**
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
- JD75: H1_M15_UNALIGNED: Liquidity: EQH swept at 3326.42 (3-candle hold); POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [3304.08-3379.03] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3304.01; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 24.73; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [24.44-24.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 24.31; Pure PA: Support-to-Resistance polarity flip @ 24.55
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [1001451.71-1002799.96] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1006010.77-1006277.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1002220.07; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 247837.50; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [247836.66-248657.76] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247837.50; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the break-even and profit-lock trailing stop logic to require at least a 1.0R displacement before clamping the stop loss, preventing premature exits on high-probability setups.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQH swept at 3326.42 (3-candle hold); POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [3304.08-3379.03] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3304.01; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 24.73; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [24.44-24.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 24.31; Pure PA: Support-to-Resistance polarity flip @ 24.55
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [1001451.71-1002799.96] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1006010.77-1006277.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1002220.07; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 247837.50; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [247836.66-248657.76] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247837.50; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 9772.37; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [9738.72-9747.28] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9754.54; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: RISK_CAP_EXCEEDED: Risk $1.95 exceeds live advisor $1.50 (1.5%) ceiling
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2387.58 (5-candle hold); POI: H4 BULLISH_BREAKER [2236.01-2373.90] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2355.52-2383.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2317.83; Pure PA: Support-to-Resistance polarity flip @ 2339.66; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: MACRO_INVALIDATED: Liquidity: PDL swept at 88406.98 (3-candle hold); POI: M15 BULLISH_FVG [88410.61-88412.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [88764.96-88891.97] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88599.84; MACRO_INVALIDATED: BULLISH entry zone [88389.98-88433.43] reaches/falls below H4 invalidation 88960.57
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [120604.88-121091.20] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 66924.06 (2-candle hold); POI: H1 BULLISH_FVG [66864.19-67076.92] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [67991.97-69879.56] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 67239.79; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 39732.34 (4-candle hold); POI: H1 BULLISH_IFVG [40115.19-40252.45] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [40478.71-40587.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 40680.05; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 488.21 (4-candle hold); POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [488.74-492.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 484.74; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 16453.22 (5-candle hold); POI: H1 BULLISH_OB [16269.00-16300.26] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [16328.79-16345.23] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16362.52; MACRO_INVALIDATED: BEARISH entry zone [16326.02-16331.67] reaches/exceeds H4 invalidation 16269.00
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5542.90-5545.91] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5544.98; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

