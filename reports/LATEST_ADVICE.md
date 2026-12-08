# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 02:42:58 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3339.90; awaiting 3-candle hold; POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3304.01; Candlestick Trigger: BEARISH_PIN_BAR
- JD100: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [23.52-23.54] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [24.41-24.95] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 23.96
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 1001797.98; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [991533.51-994166.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1002718.51-1005078.75] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1002609.35; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [241810.13-241983.42] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [246147.43-246356.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 244685.87; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict maximum position sizing parameters and mandate M15 inducement sweep confirmation prior to POI limit execution.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3339.90; awaiting 3-candle hold; POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3304.01; Candlestick Trigger: BEARISH_PIN_BAR
- **JD100**: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [23.52-23.54] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [24.41-24.95] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 23.96
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 1001797.98; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [991533.51-994166.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1002718.51-1005078.75] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1002609.35; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [241810.13-241983.42] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [246147.43-246356.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 244685.87; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 9759.03; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 9748.82; POI: H4 BULLISH_IFVG [9738.72-9747.28] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9754.54; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2692.86; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2644.29-2651.40] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2718.28-2756.85] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2692.86; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 25.30 pt SL risks $5.06 (5.1%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 88900.53; awaiting 3-candle hold; POI: H1 BULLISH_OB [88634.42-88725.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [89007.31-89510.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88794.07
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 120579.57 (4-candle hold); POI: H4 BULLISH_IFVG [119064.99-120080.23] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [120080.23-120994.06] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 120154.24; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 67991.97 (4-candle hold); POI: H1 BULLISH_IFVG [67546.07-67561.01] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [67991.97-69879.56] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 40809.06 (5-candle hold); POI: M15 BULLISH_OB [40687.79-41012.13] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [41754.24-42126.69] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 41245.71; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 5.16 pt SL risks $2.58 (2.6%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 16397.74 (4-candle hold); POI: H1 BULLISH_IFVG [16300.26-16340.61] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [16422.99-16494.06] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16368.38; Pure PA: Support-to-Resistance polarity flip @ 16409.40; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 5510.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

