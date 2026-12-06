# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 06:47:33 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3090.50; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [3066.65-3077.84] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3138.17-3156.98] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3122.42; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=-0.06R <= +0.15R)
- JD100: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [27.59-28.26] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 27.40; Candlestick Trigger: BULLISH_PIN_BAR
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: BSL swept at 974902.17 (2-candle hold); POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 970020.12; Pure PA: Support-to-Resistance polarity flip @ 972097.97; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 241998.59 (4-candle hold); POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [240362.05-240523.00] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 238435.60; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require an explicit M15 candle close below the inducement level prior to filling limit pullback orders on synthetic jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3090.50; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [3066.65-3077.84] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3138.17-3156.98] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3122.42; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=-0.06R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [27.59-28.26] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 27.40; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 974902.17 (2-candle hold); POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 970020.12; Pure PA: Support-to-Resistance polarity flip @ 972097.97; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 241998.59 (4-candle hold); POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [240362.05-240523.00] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 238435.60; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9687.42-9690.96] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [9712.49-9728.26] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9702.33; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 2866.02 resting in front of Bullish POI; POI: H4 BEARISH_BREAKER [2969.55-3026.44] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2872.74; Pure PA: Support-to-Resistance polarity flip @ 2882.60; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2222.50-2244.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2222.50; Pure PA: Support-to-Resistance polarity flip @ 2257.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Anti-Revenge Shield: Blocked re-entry on JD10 (1.3h < 2.0h post-SL cooldown)
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 116380.57 (4-candle hold); POI: H4 BULLISH_IFVG [116277.15-116436.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [116529.27-116696.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 116146.71; Pure PA: Support-to-Resistance polarity flip @ 116436.74; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BEARISH_IFVG [69736.37-69912.20] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 69535.63; Candlestick Trigger: BEARISH_ENGULFING; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=35.92, H4 conf=0.71); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=20.0% < 52% or avg_r=-0.30R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 43893.80; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [41756.20-43016.63] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [43884.29-44116.00] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [469.78-476.15] (NO_IDM_NEEDED); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=30.0% < 52% or avg_r=+0.05R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [16127.27-16197.55] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16205.16-16304.99] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 5536.61; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5500.05-5516.30] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5525.10; Pure PA: Support-to-Resistance polarity flip @ 5543.36; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

