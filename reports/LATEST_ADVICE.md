# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-21 12:07:17 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 30/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `76` W+L trades (`45W / 31L / 7BE`)
- **Rolling Win Rate**: **59.2%**
- **Profit Factor**: **0.60** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.73**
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
- JD75: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [2987.48-3019.53] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3015.11; Pure PA: Support-to-Resistance polarity flip @ 3017.57; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 26.01 (3-candle hold); M15 MSS: Bullish body close shift above 25.99; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [26.51-26.62] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 26.75; MACRO_INVALIDATED: BULLISH SL 25.84 sits beyond H4 invalidation 25.95
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQL swept at 1016902.24 (4-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1021796.99; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [246233.95-247310.24] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 247691.78; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce strict M15 candle close confirmation and minimum sweep candle count before allowing any limit pullback execution on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [2987.48-3019.53] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3015.11; Pure PA: Support-to-Resistance polarity flip @ 3017.57; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 26.01 (3-candle hold); M15 MSS: Bullish body close shift above 25.99; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [26.51-26.62] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 26.75; MACRO_INVALIDATED: BULLISH SL 25.84 sits beyond H4 invalidation 25.95
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 1016902.24 (4-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1021796.99; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [246233.95-247310.24] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 247691.78; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9905.46 (2-candle hold); POI: M15 BULLISH_IFVG [9899.42-9906.57] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [9907.56-9939.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9907.36; Pure PA: Support-to-Resistance polarity flip @ 9905.46; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2962.97; awaiting 3-candle hold; Inducement Warning: Unswept IDM at 2766.46 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [2988.98-2997.44] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2967.86; Pure PA: Support-to-Resistance polarity flip @ 2997.44; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT
- **1HZ100V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [2063.21-2102.04] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2091.08-2112.93] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2112.93
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 85255.81 (4-candle hold); POI: H4 BULLISH_FVG [85227.44-85263.13] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85227.44; Pure PA: Support-to-Resistance polarity flip @ 85375.84; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 123741.12; awaiting 2-candle hold; POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 124117.68 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 123464.04; Pure PA: Support-to-Resistance polarity flip @ 123881.14; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 57826.82; awaiting 2-candle hold; POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [58200.68-59118.04] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 57628.20
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 43152.27 (2-candle hold); M15 MSS: Bearish body close shift below 43311.71; POI: H4 BULLISH_IFVG [42787.04-43226.36] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [43319.97-43364.42] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 42850.16; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.45R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [402.06-408.49] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 392.68; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 16183.90; POI: H4 BULLISH_FVG [16214.81-16302.01] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 16265.90; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 5665.93 (2-candle hold); POI: H4 BULLISH_FVG [5645.92-5658.67] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [5658.67-5662.61] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5648.40; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

