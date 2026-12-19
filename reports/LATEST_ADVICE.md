# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-19 23:42:55 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 29/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `74` W+L trades (`44W / 30L / 7BE`)
- **Rolling Win Rate**: **59.5%**
- **Profit Factor**: **0.60** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.95**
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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2836.40 (4-candle hold); Liquidity Watch: BSL wicked at 2925.17; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2844.01-2889.12] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2887.08; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.37; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1036453.89; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 255634.23; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 255492.09; POI: H4 BULLISH_IFVG [247511.95-251268.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [255505.82-258920.62] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 255318.64; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Require M15 structural displacement confirmation prior to ratcheting break-even stop past 0.5R, allowing trades to breathe through initial volatility noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2836.40 (4-candle hold); Liquidity Watch: BSL wicked at 2925.17; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2844.01-2889.12] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2887.08; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.37; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1036453.89; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 255634.23; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 255492.09; POI: H4 BULLISH_IFVG [247511.95-251268.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [255505.82-258920.62] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 255318.64; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9931.33 (4-candle hold); Inducement Warning: Unswept IDM at 9834.47 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [9915.95-9927.49] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9908.88; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 3012.16; POI: H4 BULLISH_IFVG [2989.52-2990.31] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3057.36-3117.35] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2989.52; Pure PA: Support-to-Resistance polarity flip @ 3050.10; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_BREAKER [2104.06-2192.08] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2126.06; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 84983.99; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [84917.04-85073.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 85054.03; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [121998.02-123551.89] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [123704.19-124029.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123741.50; Pure PA: Support-to-Resistance polarity flip @ 123738.02
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 55572.24; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 63259.71 resting in front of Bearish POI; Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 56212.59; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=48.85, H4 conf=0.84); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.07R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [38445.32-39773.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [41430.18-41461.85] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40998.69; Pure PA: Support-to-Resistance polarity flip @ 42087.39; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [417.82-421.50] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 439.9 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 431.14
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 15990.29 (2-candle hold); POI: H4 BULLISH_IFVG [15962.32-15975.17] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16005.99-16062.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15975.17; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5660.07 (5-candle hold); M15 MSS: Bearish body close shift below 5641.81; POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5644.85-5659.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5615.70; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

