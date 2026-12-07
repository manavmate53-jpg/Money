# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 02:27:33 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `41` W+L trades (`24W / 17L / 7BE`)
- **Rolling Win Rate**: **58.5%**
- **Profit Factor**: **0.58** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.78**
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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3335.32-3337.63] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3447.21-3572.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3282.63; Candlestick Trigger: BEARISH_PIN_BAR; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=8.69, H4 conf=0.72); k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_BREAKER [26.31-26.81] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [27.09-27.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.89; Pure PA: Support-to-Resistance polarity flip @ 27.26; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [980890.39-981223.38] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.46R <= +0.15R)
- 1HZ50V: MACRO_INVALIDATED: Liquidity: PDH swept at 241998.59 (2-candle hold); POI: H4 BULLISH_FVG [238392.34-239340.44] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [242284.30-243085.25] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 238884.23; MACRO_INVALIDATED: BEARISH entry zone [241711.06-242114.95] reaches/exceeds H4 invalidation 235108.64

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce a strict requirement for at least 3 confirmation candles following an inducement sweep before allowing limit execution on JD10.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3335.32-3337.63] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3447.21-3572.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3282.63; Candlestick Trigger: BEARISH_PIN_BAR; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=8.69, H4 conf=0.72); k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_BREAKER [26.31-26.81] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [27.09-27.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.89; Pure PA: Support-to-Resistance polarity flip @ 27.26; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [980890.39-981223.38] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.46R <= +0.15R)
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: PDH swept at 241998.59 (2-candle hold); POI: H4 BULLISH_FVG [238392.34-239340.44] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [242284.30-243085.25] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 238884.23; MACRO_INVALIDATED: BEARISH entry zone [241711.06-242114.95] reaches/exceeds H4 invalidation 235108.64
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [9732.77-9748.28] (NO_IDM_NEEDED); POI: M15 BEARISH_BREAKER [9752.79-9764.00] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9732.77; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2700.78 (4-candle hold); POI: M15 BULLISH_IFVG [2708.11-2713.78] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2779.92-2859.10] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2737.10; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2133.18 (3-candle hold); M15 MSS: Bullish body close shift above 2124.04; POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2123.33-2146.14] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2155.55; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 141.39 pt SL (x1.50 Jump gap buffer=212.09 pt) risks $2.12 (2.1%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [115462.63-115735.38] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117344.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 68257.17; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [70123.99-71356.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 68447.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 43003.67; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42937.13-43893.80] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 510.95 (2-candle hold); POI: H1 BULLISH_OB [494.06-504.74] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [508.15-522.35] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 16421.25 (2-candle hold); M15 MSS: Bearish body close shift below 16512.70; POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16414.89-16512.70] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 16421.25; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5523.05; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

