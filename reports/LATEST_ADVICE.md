# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-14 15:37:38 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 23/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3297.08; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3212.31-3262.75] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [3300.25-3316.19] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [25.23-26.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_PIN_BAR
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1002165.97 (4-candle hold); POI: H4 BULLISH_IFVG [993857.77-994866.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 998726.68; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [257064.60-260228.47] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [258709.84-258904.65] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 260716.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3297.08; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3212.31-3262.75] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [3300.25-3316.19] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [25.23-26.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_PIN_BAR
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1002165.97 (4-candle hold); POI: H4 BULLISH_IFVG [993857.77-994866.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 998726.68; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [257064.60-260228.47] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [258709.84-258904.65] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 260716.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9773.82-9812.33] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9830.39; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2875.66 (5-candle hold); POI: M15 BULLISH_IFVG [2792.10-2795.62] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2811.20-2821.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2803.31; Pure PA: Support-to-Resistance polarity flip @ 2790.67; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 2175.50 (2-candle hold); POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2261.89-2350.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2192.60; MACRO_INVALIDATED: BULLISH entry zone [2185.32-2190.97] reaches/falls below H4 invalidation 2192.60
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDL swept at 87168.13 (3-candle hold); POI: M15 BULLISH_BREAKER [87219.67-87282.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [87404.40-87439.27] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 87242.46; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQL swept at 118980.98 (4-candle hold); POI: H4 BULLISH_FVG [118320.78-118854.17] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [118921.70-119688.20] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 118320.78; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.06R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 64089.23; POI: H4 BULLISH_IFVG [63413.58-63653.78] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [63935.54-64580.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 64151.40; Pure PA: Support-to-Resistance polarity flip @ 64835.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [42427.35-43547.78] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43781.26
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [460.83-461.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [469.78-476.15] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 472.56; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 16047.80 (3-candle hold); POI: H1 BULLISH_OB [16017.26-16059.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16093.87-16112.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16083.61; Pure PA: Support-to-Resistance polarity flip @ 16099.85; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 5597.303 resting in front of Bearish POI; Price Action: Strict Bearish One-Time Framing (LL+LH+LC)

