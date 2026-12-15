# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-15 21:47:37 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 25/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `66` W+L trades (`40W / 26L / 7BE`)
- **Rolling Win Rate**: **60.6%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.48**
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
- JD75: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [2962.94-2969.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3065.51
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 24.61; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [24.97-25.40] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 25.27; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1035057.51 (2-candle hold); POI: H4 BULLISH_FVG [1027001.08-1033488.77] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [1035004.53-1035892.05] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 263590.86; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [264261.13-265054.55] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 263942.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [2962.94-2969.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3065.51
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 24.61; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [24.97-25.40] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 25.27; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1035057.51 (2-candle hold); POI: H4 BULLISH_FVG [1027001.08-1033488.77] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [1035004.53-1035892.05] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 263590.86; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [264261.13-265054.55] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 263942.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9809.07 (3-candle hold); POI: H4 BULLISH_OB [9757.17-9798.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9818.40-9834.29] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9800.05; Pure PA: Support-to-Resistance polarity flip @ 9809.12; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2939.24 (4-candle hold); M15 MSS: Bearish body close shift below 2911.96; POI: H1 BULLISH_BREAKER [2840.54-2875.66] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [2922.22-2926.31] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2891.23; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2273.63 (4-candle hold); Liquidity: EQH swept at 2321.16 (2-candle hold); POI: H4 BULLISH_IFVG [2248.14-2261.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2261.89-2350.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2301.60; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 86897.15; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [86826.00-86830.35] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [86877.90-86911.65] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 86986.19
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQL swept at 118980.98 (3-candle hold); POI: H4 BULLISH_IFVG [117618.30-118744.81] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [118744.81-120320.59] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 118854.17; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 65209.04 (2-candle hold); POI: H1 BULLISH_OB [63280.65-63827.59] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [65484.46-65847.10] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 64925.14; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [42427.35-43547.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [43106.08-43961.33] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43396.64; Pure PA: Support-to-Resistance polarity flip @ 43934.26; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 438.37 (2-candle hold); POI: H4 BEARISH_FVG [441.66-448.84] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 16013.80 (3-candle hold); POI: H1 BULLISH_OB [15985.67-16011.19] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16085.67-16090.48] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16099.85; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5424.80-5469.81] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [5476.12-5495.69] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5469.81; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

