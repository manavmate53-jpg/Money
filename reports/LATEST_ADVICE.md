# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-09 19:42:40 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 19/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `53` W+L trades (`31W / 22L / 7BE`)
- **Rolling Win Rate**: **58.5%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.57**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 3191.44 (3-candle hold); POI: H4 BULLISH_IFVG [3138.17-3156.98] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [3286.73-3357.81] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3264.48; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: MACRO_INVALIDATED: Liquidity: PDH swept at 25.41 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.44; MACRO_INVALIDATED: BEARISH entry zone [25.86-25.97] reaches/exceeds H4 invalidation 25.71
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [987192.90-988392.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 995804.34; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: PDL swept at 240799.33 (4-candle hold); POI: H1 BULLISH_IFVG [240808.41-242910.22] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [242910.22-245513.13] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 243839.50; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict pre-inducement validation by mandating a minimum of 3 confirmation candles and a structural sweep confirmation before allowing limit entries on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 3191.44 (3-candle hold); POI: H4 BULLISH_IFVG [3138.17-3156.98] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [3286.73-3357.81] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3264.48; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: MACRO_INVALIDATED: Liquidity: PDH swept at 25.41 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.44; MACRO_INVALIDATED: BEARISH entry zone [25.86-25.97] reaches/exceeds H4 invalidation 25.71
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [987192.90-988392.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 995804.34; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 240799.33 (4-candle hold); POI: H1 BULLISH_IFVG [240808.41-242910.22] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [242910.22-245513.13] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 243839.50; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [9717.29-9751.23] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [9801.13-9802.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9780.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2727.16-2741.20] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 2917.98 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2729.42; Pure PA: Support-to-Resistance polarity flip @ 2800.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2326.84; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2274.95-2340.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2340.89-2354.26] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2331.48; Pure PA: Support-to-Resistance polarity flip @ 2366.94; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 88547.14 (4-candle hold); POI: H1 BULLISH_OB [88149.99-88304.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [88584.27-88675.16] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 88411.10; Pure PA: Support-to-Resistance polarity flip @ 88599.84; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.24R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [121695.84-123424.13] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [123425.90-124257.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 121885.02; Pure PA: Support-to-Resistance polarity flip @ 122601.53; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [67927.47-68100.15] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 67804.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [42623.22-42723.00] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [42937.13-43893.80] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 510.80; POI: H4 BULLISH_BREAKER [502.18-514.55] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [513.59-513.82] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 511.27; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: P4HH swept at 16274.19 (2-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16217.84; Pure PA: Support-to-Resistance polarity flip @ 16252.48; MACRO_INVALIDATED: BEARISH entry zone [16289.66-16297.70] reaches/exceeds H4 invalidation 16281.22
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5581.73-5615.19] (CLEAR_DIRECT_POI)

