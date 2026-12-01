# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 12:12:46 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `20` W+L trades (`9W / 11L / 7BE`)
- **Rolling Win Rate**: **45.0%**
- **Profit Factor**: **0.31** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.72**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.47`** | **1.47%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`2997.52 - 3004.37`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3026.89`** | 29.37 points distance |
| **Take Profit 1 (TP1)** | **`2924.10`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2880.04`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2968.15 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [3043.54-3056.68] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 45.0% win rate, +0.62R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*

### Next Best Backup Setup (Different Bucket — `JUMP_FAMILY`)
| Symbol | Bias | Entry Mode | Lot | Risk | Entry Zone | SL | TP1 | R:R |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `JD100` | BEARISH | `LIMIT_PULLBACK` | 1.85 | $1.50 | 30.94 - 31.07 | 31.48 | 29.59 | 1:2.5 |


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 3776.75 (2-candle hold); M15 MSS: Bullish body close shift above 3768.44; POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 3789.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 958516.65; POI: H1 BULLISH_OB [951883.98-956461.18] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [959652.15-962934.45] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 238118.71; awaiting 2-candle hold; POI: H4 BULLISH_FVG [234640.33-237139.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 236711.95
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [9712.27-9721.62] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9722.62; Pure PA: Support-to-Resistance polarity flip @ 9737.88
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 30.64 pt SL risks $6.13 (6.1%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQL swept at 89361.57 (3-candle hold); Liquidity Watch: P4HH wicked at 89422.82; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [89192.77-89331.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89331.57-89639.30] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89245.29; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 120491.70; awaiting 2-candle hold; POI: H4 BULLISH_OB [119923.31-120856.15] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 120396.85; Pure PA: Support-to-Resistance polarity flip @ 121091.20
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 616.94 pt SL (x1.50 Jump gap buffer=925.41 pt) risks $9.25 (9.3%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 42830.25; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [42584.75-42632.19] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 45922.3486 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 42753.80; Candlestick Trigger: BEARISH_PIN_BAR
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [347.48-350.20] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [351.95-353.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 351.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 15765.69; POI: H4 BULLISH_FVG [15660.82-15668.19] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15752.54-15831.67] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 15645.93; Pure PA: Support-to-Resistance polarity flip @ 15714.48; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5609.08 (3-candle hold); POI: H1 BULLISH_IFVG [5577.47-5594.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Pure PA: Support-to-Resistance polarity flip @ 5609.08; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

