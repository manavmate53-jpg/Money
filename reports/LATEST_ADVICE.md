# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-19 18:17:39 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 28/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `73` W+L trades (`43W / 30L / 7BE`)
- **Rolling Win Rate**: **58.9%**
- **Profit Factor**: **0.59** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.67**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2891.67; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 2887.08; POI: H1 BULLISH_IFVG [2844.01-2889.12] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 2972.64 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2875.31; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [28.49-28.60] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1036453.89 (4-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1032281.29; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 255318.64 (4-candle hold); POI: H4 BULLISH_IFVG [247511.95-251268.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict position sizing caps limiting utilized risk to a maximum of 1.0 percent of total fund per trade to mitigate jump-index volatility blow-ups.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2891.67; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 2887.08; POI: H1 BULLISH_IFVG [2844.01-2889.12] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 2972.64 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2875.31; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [28.49-28.60] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1036453.89 (4-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1032281.29; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 255318.64 (4-candle hold); POI: H4 BULLISH_IFVG [247511.95-251268.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9910.05 (2-candle hold); Inducement Warning: Unswept IDM at 9834.47 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [9910.15-9912.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9908.88; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 2935.43; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [2957.57-2960.97] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3057.36-3117.35] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2987.34; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2130.79 (2-candle hold); POI: H4 BULLISH_OB [2104.06-2192.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2192.08-2214.28] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2155.48; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [85497.75-85569.19] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85537.71; Pure PA: Support-to-Resistance polarity flip @ 85652.32; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 123598.33 (4-candle hold); Liquidity Watch: BSL wicked at 123741.50; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [121998.02-123551.89] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 123915.34 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 123741.50; Pure PA: Support-to-Resistance polarity flip @ 123598.33; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 56212.59 (2-candle hold); POI: H1 BULLISH_IFVG [56164.51-56560.06] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [58200.68-59118.04] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 56661.78; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [38445.32-39773.61] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [40383.24-40953.69] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 41202.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 434.73 (3-candle hold); POI: H4 BULLISH_IFVG [417.82-421.50] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [448.15-448.84] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 429.91; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [15962.32-15975.17] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [15932.33-16005.99] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 15975.17; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [5577.10-5615.70] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [5650.39-5655.39] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

