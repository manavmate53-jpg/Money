# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 13:07:35 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 15/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `38` W+L trades (`22W / 16L / 7BE`)
- **Rolling Win Rate**: **57.9%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.88**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3119.85; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3090.50-3107.68] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3138.17-3156.98] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3126.43; Pure PA: Support-to-Resistance polarity flip @ 3122.42; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: P4HH swept at 27.38 (4-candle hold); M15 MSS: Bearish body close shift below 26.80; Inducement Warning: Unswept IDM at 26.64 resting in front of Bullish POI; POI: H4 BEARISH_OB [28.26-29.18] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 27.26; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [964019.23-966158.07] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [971547.47-972742.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 971621.87; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: SSL swept at 236309.72 (4-candle hold); POI: H4 BULLISH_FVG [234765.17-236270.50] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [237647.82-238128.62] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=25.0% < 52% or avg_r=-0.12R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require an explicit M15 candle close below the inducement level prior to filling limit pullback orders on synthetic jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3119.85; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3090.50-3107.68] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3138.17-3156.98] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3126.43; Pure PA: Support-to-Resistance polarity flip @ 3122.42; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 27.38 (4-candle hold); M15 MSS: Bearish body close shift below 26.80; Inducement Warning: Unswept IDM at 26.64 resting in front of Bullish POI; POI: H4 BEARISH_OB [28.26-29.18] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 27.26; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [964019.23-966158.07] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [971547.47-972742.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 971621.87; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 236309.72 (4-candle hold); POI: H4 BULLISH_FVG [234765.17-236270.50] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [237647.82-238128.62] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=25.0% < 52% or avg_r=-0.12R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [9691.94-9716.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9715.67-9716.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9702.33; Candlestick Trigger: BEARISH_PIN_BAR
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [2916.87-2984.24] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2809.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2152.85 (2-candle hold); POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2189.37; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 88614.47 resting in front of Bullish POI; POI: H4 BEARISH_FVG [89007.31-89510.83] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=20.12, H4 conf=0.70); k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.80R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [116277.15-116436.74] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [117741.72-118597.74] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 116146.71; Pure PA: Support-to-Resistance polarity flip @ 116670.24
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 69107.69; awaiting 2-candle hold; Liquidity: P4HH swept at 69300.87 (2-candle hold); POI: M15 BULLISH_IFVG [68835.95-68882.98] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [70123.99-71356.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 70113.12; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=+0.40R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42155.55 (3-candle hold); POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42459.83-42813.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 41754.24; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [498.96-505.70] (NO_IDM_NEEDED); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 16361.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5521.53 (2-candle hold); M15 MSS: Bullish body close shift above 5519.67; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5523.05; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

