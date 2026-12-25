# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-25 08:13:07 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 34/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `81` W+L trades (`48W / 33L / 7BE`)
- **Rolling Win Rate**: **59.3%**
- **Profit Factor**: **0.72** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.55**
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
- JD75: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 2851.56; POI: H4 BULLISH_IFVG [2792.36-2834.80] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2864.81-2878.00] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2857.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [32.40-34.06] (NO_IDM_NEEDED); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [1022723.37-1023451.27] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1021397.36; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQH swept at 256368.15 (3-candle hold); POI: H4 BULLISH_IFVG [251475.88-252828.96] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [253483.89-259732.96] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 252361.32; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Maintain strict limit pullback execution thresholds on CRASH1000 while ensuring M15 structural displacement validates entry candles.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 2851.56; POI: H4 BULLISH_IFVG [2792.36-2834.80] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2864.81-2878.00] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2857.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [32.40-34.06] (NO_IDM_NEEDED); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [1022723.37-1023451.27] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1021397.36; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 256368.15 (3-candle hold); POI: H4 BULLISH_IFVG [251475.88-252828.96] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [253483.89-259732.96] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 252361.32; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9934.59 (5-candle hold); POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [9948.88-9970.26] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9959.04; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2748.64 (4-candle hold); POI: H1 BULLISH_OB [2706.18-2737.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2746.54-2772.66] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2737.93; Pure PA: Support-to-Resistance polarity flip @ 2748.99; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 2444.26; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [2386.06-2452.98] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2449.92-2459.47] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2444.26; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 85066.14; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [85103.65-85253.44] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 85253.44; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 119931.59; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [119741.02-120020.19] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120549.27-121074.03] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 120114.36; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 60375.78; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [58408.15-59377.17] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 61304.84 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 60185.95
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [42457.87-42995.97] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43684.09-44008.33] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43082.91; Pure PA: Support-to-Resistance polarity flip @ 43243.04; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 331.81; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 334.92; POI: H4 BEARISH_FVG [333.72-334.01] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 335.52; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 16458.63; awaiting 2-candle hold; POI: H4 BULLISH_FVG [16333.38-16479.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16512.34-16532.19] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16461.28
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.81 exceeds live advisor $1.50 (1.5%) ceiling

