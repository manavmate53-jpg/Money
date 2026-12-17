# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-17 17:38:10 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 26/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `70` W+L trades (`41W / 29L / 7BE`)
- **Rolling Win Rate**: **58.6%**
- **Profit Factor**: **0.59** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.22**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2843.82 (4-candle hold); M15 MSS: Bullish body close shift above 2899.95; POI: H4 BULLISH_IFVG [2862.50-2890.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2962.94-2969.88] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2955.55; Pure PA: Support-to-Resistance polarity flip @ 2972.28; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [24.24-25.02] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [25.34-25.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 25.14; Pure PA: Support-to-Resistance polarity flip @ 25.15; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1016854.00 (3-candle hold); M15 MSS: Bearish body close shift below 1017720.85; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1020119.05; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 255246.38; POI: H4 BULLISH_FVG [253483.89-253575.93] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [253128.08-256711.60] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 256847.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Mandate a verified sweep of internal inducement lows and a minimum of 3 confirmation candles closing in the direction of the HTF bias before triggering entries on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2843.82 (4-candle hold); M15 MSS: Bullish body close shift above 2899.95; POI: H4 BULLISH_IFVG [2862.50-2890.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2962.94-2969.88] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2955.55; Pure PA: Support-to-Resistance polarity flip @ 2972.28; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [24.24-25.02] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [25.34-25.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 25.14; Pure PA: Support-to-Resistance polarity flip @ 25.15; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1016854.00 (3-candle hold); M15 MSS: Bearish body close shift below 1017720.85; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1020119.05; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 255246.38; POI: H4 BULLISH_FVG [253483.89-253575.93] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [253128.08-256711.60] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 256847.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [9883.65-9893.95] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [3016.78-3018.83] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3012.39
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 2397.88; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2315.33-2369.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2464.90-2600.04] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2369.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 86095.23; awaiting 3-candle hold; POI: M15 BULLISH_FVG [86161.96-86162.49] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 87683.27 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 86238.70; Pure PA: Support-to-Resistance polarity flip @ 86203.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 450.83 pt SL (x1.50 Jump gap buffer=676.25 pt) risks $6.76 (6.8%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [59244.80-59538.66] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [59930.52-59964.03] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 59699.97; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 43843.58; POI: H4 BULLISH_IFVG [44073.49-44177.08] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 44063.91; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [419.01-427.47] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [438.27-444.43] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 430.27; Pure PA: Support-to-Resistance polarity flip @ 432.68; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQH swept at 16183.09 (2-candle hold); POI: H4 BULLISH_IFVG [16091.06-16111.00] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [16173.71-16183.23] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16178.95; Pure PA: Support-to-Resistance polarity flip @ 16198.54; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5614.03 (4-candle hold); POI: H4 BULLISH_IFVG [5581.01-5612.78] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [5636.64-5638.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5613.91; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

