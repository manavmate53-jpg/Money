# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 17:32:51 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `21` W+L trades (`10W / 11L / 7BE`)
- **Rolling Win Rate**: **47.6%**
- **Profit Factor**: **0.33** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.88**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 3855.86; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3801.39; Pure PA: Support-to-Resistance polarity flip @ 3889.73; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 30.27 (4-candle hold); POI: H4 BEARISH_OB [32.42-33.52] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2680.41 pt SL risks $13.40 (13.4%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: PDH swept at 234775.63 (2-candle hold); POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [235845.86-236898.97] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 3855.86; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3801.39; Pure PA: Support-to-Resistance polarity flip @ 3889.73; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 30.27 (4-candle hold); POI: H4 BEARISH_OB [32.42-33.52] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2680.41 pt SL risks $13.40 (13.4%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 234775.63 (2-candle hold); POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [235845.86-236898.97] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [9712.27-9713.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9737.88
- **1HZ75V**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [3043.54-3056.68] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2978.20; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BEARISH SL 3050.71 sits beyond H4 invalidation 3049.70
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [1935.52-2028.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2017.92; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 89609.67 (2-candle hold); POI: H4 BULLISH_IFVG [89192.77-89331.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89331.57-89639.30] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89395.73; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BEARISH_OB [119564.36-122852.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 119746.57
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 72849.59 (2-candle hold); POI: M15 BULLISH_IFVG [72655.17-73051.15] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [73352.80-73553.06] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 42753.80 (3-candle hold); POI: M15 BULLISH_IFVG [42640.04-42715.79] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 42753.80
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 358.59; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [356.75-359.43] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [364.32-370.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 356.88; Pure PA: Support-to-Resistance polarity flip @ 356.86; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 15702.81 (2-candle hold); Liquidity: P4HH swept at 15713.30 (2-candle hold); POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15752.54; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5594.32 (4-candle hold); POI: H1 BULLISH_IFVG [5577.47-5594.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5609.08; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

