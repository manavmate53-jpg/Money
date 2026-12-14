# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-14 07:42:47 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 3239.99; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3212.31-3262.75] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3286.73-3357.81] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 25.64; awaiting 3-candle hold; Liquidity Watch: P4HH wicked at 25.88; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 25.71; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.65; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [993857.77-994866.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 995267.58; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 261852.39 (2-candle hold); POI: H4 BULLISH_FVG [257064.60-260228.47] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 3239.99; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3212.31-3262.75] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3286.73-3357.81] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 25.64; awaiting 3-candle hold; Liquidity Watch: P4HH wicked at 25.88; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 25.71; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.65; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [993857.77-994866.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 995267.58; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 261852.39 (2-candle hold); POI: H4 BULLISH_FVG [257064.60-260228.47] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 9782.45; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9742.01-9787.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9799.58-9800.61] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9776.94; Pure PA: Support-to-Resistance polarity flip @ 9798.34; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2692.43-2748.70] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 2917.98 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2803.31; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: PDL swept at 2210.51 (2-candle hold); POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2261.89-2350.90] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2261.89; MACRO_INVALIDATED: BULLISH SL 2190.54 sits beyond H4 invalidation 2210.51
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 87610.48; awaiting 3-candle hold; Liquidity Watch: EQH wicked at 87678.85; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 87448.08; POI: H4 BULLISH_IFVG [87404.40-87610.48] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 88909.61 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 87610.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQL swept at 118980.98 (2-candle hold); POI: H4 BEARISH_IFVG [118921.70-119688.20] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [61600.21-62273.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [62867.59-63653.78] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 62721.28
- **R_75**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [42866.56-42948.69] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43023.94-43058.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42759.59; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 484.43; POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [469.78-476.15] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 16153.15 (2-candle hold); Liquidity Watch: EQH wicked at 16158.51; awaiting 2-candle hold; POI: H1 BULLISH_FVG [16093.87-16100.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16158.37-16196.02] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16127.48; Pure PA: Support-to-Resistance polarity flip @ 16180.28; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [5486.81-5487.41] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5501.32-5501.38] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

