# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-16 13:33:49 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 25/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `68` W+L trades (`41W / 27L / 7BE`)
- **Rolling Win Rate**: **60.3%**
- **Profit Factor**: **0.66** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.80**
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
- JD75: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2916.30; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 23.91 (4-candle hold); POI: H1 BULLISH_IFVG [24.10-24.18] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [24.97-25.40] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 4601.45 pt SL risks $23.01 (23.0%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: BSL swept at 264941.48 (4-candle hold); M15 MSS: Bearish body close shift below 263154.19; POI: H4 BULLISH_IFVG [261923.61-261978.21] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [263461.86-264443.71] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 260633.12; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory post-IDM sweep confirmation candles and widen M15 pullback ATR spacing on Jump indices to absorb micro-spikes.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2916.30; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 23.91 (4-candle hold); POI: H1 BULLISH_IFVG [24.10-24.18] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [24.97-25.40] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 4601.45 pt SL risks $23.01 (23.0%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 264941.48 (4-candle hold); M15 MSS: Bearish body close shift below 263154.19; POI: H4 BULLISH_IFVG [261923.61-261978.21] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [263461.86-264443.71] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 260633.12; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [9833.52-9848.90] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [9863.71-9878.20] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9833.52; Pure PA: Support-to-Resistance polarity flip @ 9867.50
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2955.53; awaiting 3-candle hold; POI: H1 BULLISH_OB [2889.97-2920.94] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2955.53
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2381.72 (4-candle hold); POI: H1 BULLISH_IFVG [2286.04-2322.87] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2323.80; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_FVG [86515.95-86835.68] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 86513.42
- **JD25**: MACRO_INVALIDATED: Liquidity: PDH swept at 120320.59 (4-candle hold); POI: H4 BULLISH_FVG [119160.02-119774.98] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 119314.73; MACRO_INVALIDATED: BEARISH entry zone [119995.31-120104.51] reaches/exceeds H4 invalidation 118044.69
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 63151.07 (4-candle hold); POI: H1 BULLISH_FVG [62365.69-62826.61] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [63716.90-65209.04] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 63671.31; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [42381.66-42861.10] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [42861.10-43193.76] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42886.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [419.70-421.98] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [431.31-435.60] (CLEAR_DIRECT_POI); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [16091.06-16111.00] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16158.37-16196.02] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16091.06; Pure PA: Support-to-Resistance polarity flip @ 16119.81; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5486.56-5488.83] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5561.70-5566.91] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5536.98; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

