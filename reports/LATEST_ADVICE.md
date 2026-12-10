# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-10 01:13:03 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 19/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `54` W+L trades (`31W / 23L / 7BE`)
- **Rolling Win Rate**: **57.4%**
- **Profit Factor**: **0.52** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.66**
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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3090.50-3107.68] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [3286.73-3357.81] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3162.46; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.22R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 1000843.81; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [1000419.56-1001312.48] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Pure PA: Support-to-Resistance polarity flip @ 1001312.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 240382.46 (3-candle hold); POI: H1 BULLISH_OB [239262.85-240633.74] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [242910.22-245513.13] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 242438.15; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory M15 candle close confirmation and a minimum of 3 sweep candles prior to entering limit pullbacks on Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3090.50-3107.68] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [3286.73-3357.81] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3162.46; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.22R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 1000843.81; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [1000419.56-1001312.48] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1000893.00-1006450.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Pure PA: Support-to-Resistance polarity flip @ 1001312.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 240382.46 (3-candle hold); POI: H1 BULLISH_OB [239262.85-240633.74] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [242910.22-245513.13] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 242438.15; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [9760.55-9790.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [9786.21-9790.09] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9771.71; Pure PA: Support-to-Resistance polarity flip @ 9790.09
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [2644.29-2651.40] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2669.40; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2328.00-2442.16] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2446.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 88683.23; POI: H4 BULLISH_IFVG [88584.27-88675.16] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88617.55; Pure PA: Support-to-Resistance polarity flip @ 88697.27; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 121274.13 (5-candle hold); POI: H4 BULLISH_BREAKER [119564.36-122852.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [121695.84-123424.13] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 121657.40; Pure PA: Support-to-Resistance polarity flip @ 121695.84; MACRO_INVALIDATED: BULLISH SL 120873.89 sits beyond H4 invalidation 121093.03
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 67795.11; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [66621.98-67380.12] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 67804.24; Pure PA: Support-to-Resistance polarity flip @ 67834.53; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [41900.39-42235.79] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42937.13-43893.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42193.92; Pure PA: Support-to-Resistance polarity flip @ 42519.40; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 504.83 (3-candle hold); POI: H4 BULLISH_OB [478.26-493.13] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [497.59-502.59] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 491.78; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 16226.92 (3-candle hold); Liquidity: EQH swept at 16281.47 (2-candle hold); POI: H4 BULLISH_IFVG [16233.39-16252.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16274.19; Pure PA: Support-to-Resistance polarity flip @ 16252.48; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 5543.77; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5581.73-5615.19] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

