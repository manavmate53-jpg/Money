# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 05:57:12 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 15/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `37` W+L trades (`22W / 15L / 7BE`)
- **Rolling Win Rate**: **59.5%**
- **Profit Factor**: **0.61** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.95**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 3042.30 (3-candle hold); POI: M15 BULLISH_IFVG [3091.67-3097.93] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3138.17-3156.98] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3122.42; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [27.59-28.26] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 27.18
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 970020.12; Pure PA: Support-to-Resistance polarity flip @ 972097.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 241998.59 (3-candle hold); POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [240306.34-240429.33] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce mandatory ATR-based SL buffer multiplication and require a minimum of 3 structural confirmation candles after internal sweep before executing entries on Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 3042.30 (3-candle hold); POI: M15 BULLISH_IFVG [3091.67-3097.93] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3138.17-3156.98] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3122.42; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [27.59-28.26] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 27.18
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 970020.12; Pure PA: Support-to-Resistance polarity flip @ 972097.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 241998.59 (3-candle hold); POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [240306.34-240429.33] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 9705.99; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9687.42-9690.96] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [9712.49-9728.26] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9702.33; Pure PA: Support-to-Resistance polarity flip @ 9705.37; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2917.70 (2-candle hold); POI: M15 BULLISH_OB [2871.27-2884.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2969.55-3026.44] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2890.18; Pure PA: Support-to-Resistance polarity flip @ 2882.60; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2234.98; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2222.50-2244.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2240.64; Pure PA: Support-to-Resistance polarity flip @ 2257.92; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 89674.09 (2-candle hold); POI: H1 BULLISH_IFVG [89628.46-89686.90] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [90261.10-90674.54] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [115462.63-115735.38] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [116529.27-116696.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 115750.83; Pure PA: Support-to-Resistance polarity flip @ 116436.74; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [70023.13-70235.86] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 80376.08 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 70534.67; Candlestick Trigger: BEARISH_PIN_BAR
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 43893.80 (2-candle hold); POI: H4 BULLISH_BREAKER [41756.20-43016.63] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [44380.21-44476.73] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 488.74 (4-candle hold); POI: H4 BULLISH_FVG [469.78-476.15] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [482.96-483.74] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [16127.27-16197.55] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16205.16-16304.99] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16173.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: MACRO_INVALIDATED: Liquidity: PDH swept at 5558.14 (3-candle hold); POI: H4 BULLISH_FVG [5500.05-5516.30] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5525.10; Pure PA: Support-to-Resistance polarity flip @ 5549.81; Candlestick Trigger: BEARISH_ENGULFING; MACRO_INVALIDATED: BEARISH entry zone [5537.17-5540.54] reaches/exceeds H4 invalidation 5500.69

