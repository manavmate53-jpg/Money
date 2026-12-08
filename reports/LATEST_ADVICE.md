# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 13:07:39 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 3369.25; awaiting 3-candle hold; POI: H4 BULLISH_FVG [3297.70-3348.05] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 3399.55 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 3359.98
- JD100: MACRO_INVALIDATED: Liquidity: BSL swept at 24.57 (3-candle hold); POI: H1 BULLISH_IFVG [23.59-24.00] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.41-24.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 24.31; Pure PA: Support-to-Resistance polarity flip @ 24.55; MACRO_INVALIDATED: BEARISH entry zone [24.62-24.73] reaches/exceeds H4 invalidation 24.57
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [1001451.71-1005290.74] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1006010.77-1006277.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1002220.07; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: BSL swept at 247837.50 (2-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [246876.63-247617.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 247320.24; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the break-even and profit-lock trailing stop logic to require at least a 1.0R displacement before clamping the stop loss, preventing premature exits on high-probability setups.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 3369.25; awaiting 3-candle hold; POI: H4 BULLISH_FVG [3297.70-3348.05] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 3399.55 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 3359.98
- **JD100**: MACRO_INVALIDATED: Liquidity: BSL swept at 24.57 (3-candle hold); POI: H1 BULLISH_IFVG [23.59-24.00] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.41-24.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 24.31; Pure PA: Support-to-Resistance polarity flip @ 24.55; MACRO_INVALIDATED: BEARISH entry zone [24.62-24.73] reaches/exceeds H4 invalidation 24.57
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [1001451.71-1005290.74] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1006010.77-1006277.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1002220.07; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 247837.50 (2-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [246876.63-247617.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 247320.24; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [9738.72-9747.28] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [9760.58-9769.12] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9754.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 2727.16 (3-candle hold); POI: H4 BULLISH_FVG [2644.29-2651.40] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2718.28-2756.85] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2720.92; Pure PA: Support-to-Resistance polarity flip @ 2737.10; MACRO_INVALIDATED: BEARISH SL 2758.33 sits beyond H4 invalidation 2756.85
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2327.98 (3-candle hold); POI: H4 BULLISH_BREAKER [2236.01-2373.90] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2355.52-2383.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2317.83; Pure PA: Support-to-Resistance polarity flip @ 2344.96; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_IFVG [88764.96-88891.97] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 88599.84; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 121657.40 (5-candle hold); POI: H4 BULLISH_IFVG [120604.88-121091.20] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 120785.90; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 66924.06 (2-candle hold); POI: H1 BULLISH_FVG [66864.19-67076.92] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [67991.97-69879.56] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 67239.79; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 39732.34 (4-candle hold); POI: H1 BULLISH_IFVG [40115.19-40252.45] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [40478.71-40587.87] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 40383.04; Pure PA: Support-to-Resistance polarity flip @ 40680.05; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 488.21; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [488.74-492.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 488.21; Pure PA: Support-to-Resistance polarity flip @ 495.08; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 16453.22 (5-candle hold); M15 MSS: Bearish body close shift below 16399.10; POI: H1 BULLISH_OB [16269.00-16300.26] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [16300.26-16353.62] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 16334.93; MACRO_INVALIDATED: BEARISH entry zone [16306.74-16311.69] reaches/exceeds H4 invalidation 16269.00
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5542.90-5545.91] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5544.98; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

