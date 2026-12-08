# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 05:32:56 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `46` W+L trades (`26W / 20L / 7BE`)
- **Rolling Win Rate**: **56.5%**
- **Profit Factor**: **0.53** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.1%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.96**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3256.55; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [3310.02-3359.98] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3219.10; Pure PA: Support-to-Resistance polarity flip @ 3256.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: P4HH swept at 24.25 (3-candle hold); POI: H1 BULLISH_IFVG [23.59-24.00] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [24.41-24.95] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 23.96; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.35R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [991533.51-994166.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1000326.37-1001797.98] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 991533.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 247320.24 (3-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [246862.33-246881.84] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 244685.87; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict maximum position sizing parameters and mandate M15 inducement sweep confirmation prior to POI limit execution.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3256.55; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [3310.02-3359.98] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3219.10; Pure PA: Support-to-Resistance polarity flip @ 3256.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 24.25 (3-candle hold); POI: H1 BULLISH_IFVG [23.59-24.00] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [24.41-24.95] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 23.96; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.35R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [991533.51-994166.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1000326.37-1001797.98] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 991533.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 247320.24 (3-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [246862.33-246881.84] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 244685.87; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9759.03 (3-candle hold); POI: H4 BULLISH_IFVG [9738.72-9747.28] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [9754.16-9757.50] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9754.54; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2692.86; awaiting 2-candle hold; POI: H4 BULLISH_FVG [2644.29-2651.40] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2756.85 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2699.39; Pure PA: Support-to-Resistance polarity flip @ 2692.86; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2386.76 (5-candle hold); POI: H4 BULLISH_IFVG [2247.58-2304.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2299.26-2406.87] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2317.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [88863.50-88924.45] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [89007.31-89510.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88892.47; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 121411.67 (3-candle hold); POI: H4 BULLISH_IFVG [120604.88-121091.20] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [68264.20-68291.48] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [67991.97-69879.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 68264.20; Pure PA: Support-to-Resistance polarity flip @ 68447.31
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [41754.24-42126.69] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 40799.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 477.93 (3-candle hold); POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [502.18-514.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 496.39; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 16397.74 (2-candle hold); POI: H1 BULLISH_IFVG [16370.18-16389.14] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [16414.89-16512.70] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16397.74; Pure PA: Support-to-Resistance polarity flip @ 16409.40; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5491.53 (4-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 5521.13; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

