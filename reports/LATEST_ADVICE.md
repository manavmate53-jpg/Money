# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-13 02:07:32 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 22/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `61` W+L trades (`37W / 24L / 7BE`)
- **Rolling Win Rate**: **60.7%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.26**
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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [2940.79-2972.18] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2953.65-3023.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2991.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Council Filter: Regime 'RANDOM_WALK_CHOP' blocked for JD100 by active_filters.json
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 977596.18 (4-candle hold); POI: M15 BULLISH_FVG [977509.33-977618.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [985081.73-993819.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 979492.56; Pure PA: Support-to-Resistance polarity flip @ 980306.33; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 245209.95 (2-candle hold); POI: H4 BULLISH_FVG [243403.44-243725.80] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [244809.23-245773.23] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 243403.44; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce strict M15 candle close confirmation and displacement prior to POI limit order execution to prevent premature entry traps.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [2940.79-2972.18] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2953.65-3023.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2991.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Council Filter: Regime 'RANDOM_WALK_CHOP' blocked for JD100 by active_filters.json
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 977596.18 (4-candle hold); POI: M15 BULLISH_FVG [977509.33-977618.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [985081.73-993819.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 979492.56; Pure PA: Support-to-Resistance polarity flip @ 980306.33; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 245209.95 (2-candle hold); POI: H4 BULLISH_FVG [243403.44-243725.80] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [244809.23-245773.23] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 243403.44; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: MACRO_INVALIDATED: Liquidity: PDL swept at 9757.00 (4-candle hold); Liquidity Watch: EQH wicked at 9772.37; awaiting 2-candle hold; POI: H4 BULLISH_OB [9717.29-9751.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [9781.63-9798.65] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9781.63; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [9764.68-9767.75] reaches/falls below H4 invalidation 9840.04
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2555.72-2586.54] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2623.41-2692.43] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2606.04; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2274.95-2340.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2269.64; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 88011.74 (3-candle hold); POI: H1 BULLISH_IFVG [88118.02-88129.72] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [88199.40-88417.52] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88107.42; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 116697.11; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [117168.36-118061.30] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 117596.14; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: MACRO_INVALIDATED: Liquidity: P4HL swept at 65065.16 (2-candle hold); POI: H4 BEARISH_IFVG [65872.82-66003.22] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 65294.37; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [65019.38-65134.87] reaches/falls below H4 invalidation 66629.37
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 624.91 pt SL risks $6.25 (6.2%), exceeding $2.00 hard cap.
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 479.48 (4-candle hold); POI: M15 BEARISH_BREAKER [483.19-487.39] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 483.19; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: BSL swept at 16240.33 (2-candle hold); M15 MSS: Bullish body close shift above 16131.93; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16192.91; MACRO_INVALIDATED: BEARISH entry zone [16205.19-16213.86] reaches/exceeds H4 invalidation 16045.66
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 5594.12; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5564.32-5581.73] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5591.05; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

