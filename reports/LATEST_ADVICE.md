# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-18 18:12:32 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 27/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `72` W+L trades (`42W / 30L / 7BE`)
- **Rolling Win Rate**: **58.3%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.23**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2890.80; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2891.74-2897.99] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2972.64 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2901.62
- JD100: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 25.85; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [24.76-25.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.83; Pure PA: Support-to-Resistance polarity flip @ 25.77; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 1028877.38; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [1025583.35-1028642.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1027308.83; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: PDL swept at 247403.52 (4-candle hold); POI: M15 BULLISH_FVG [248000.55-248107.63] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248169.56; Pure PA: Support-to-Resistance polarity flip @ 250588.76; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce mandatory wider ATR stop-loss cushioning on 1HZ75V synthetic index trades to prevent normal structural noise and rapid wick retests from prematurely triggering stop-losses.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2890.80; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2891.74-2897.99] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2972.64 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2901.62
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 25.85; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [24.76-25.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.83; Pure PA: Support-to-Resistance polarity flip @ 25.77; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 1028877.38; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [1025583.35-1028642.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1027308.83; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 247403.52 (4-candle hold); POI: M15 BULLISH_FVG [248000.55-248107.63] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248169.56; Pure PA: Support-to-Resistance polarity flip @ 250588.76; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: MACRO_INVALIDATED: Liquidity: PDL swept at 9846.74 (2-candle hold); POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [9854.14-9859.02] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9854.88; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH SL 9830.10 sits beyond H4 invalidation 9833.52
- **1HZ75V**: H1_M15_UNALIGNED: Council Filter: Regime 'RANDOM_WALK_CHOP' blocked for 1HZ75V by active_filters.json
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2104.06-2192.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2236.42; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 147.46 pt SL (x1.50 Jump gap buffer=221.19 pt) risks $2.21 (2.2%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 123012.68 (4-candle hold); POI: H4 BULLISH_OB [121733.22-122952.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [122952.89-123598.33] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 122223.92; Pure PA: Support-to-Resistance polarity flip @ 122347.26; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [57743.99-57974.79] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [58070.19-58836.99] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 57913.51; Pure PA: Support-to-Resistance polarity flip @ 58836.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: MACRO_INVALIDATED: Liquidity Watch: P4HL wicked at 40129.63; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [39961.39-40023.04] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [40383.24-40953.69] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 40511.06; MACRO_INVALIDATED: BULLISH entry zone [39964.94-40050.31] reaches/falls below H4 invalidation 43147.74
- **R_100**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 415.23; POI: H4 BULLISH_IFVG [417.82-421.50] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [419.01-427.47] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 421.38; Pure PA: Support-to-Resistance polarity flip @ 423.58; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [16091.06-16111.00] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [16114.90-16174.49] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16145.32; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 10.96 pt SL risks $2.19 (2.2%), exceeding $2.00 hard cap.

