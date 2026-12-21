# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-21 08:18:06 UTC***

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
- **Instrument**: **`CRASH1000`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.2 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.48`** | **1.48%** of $100 equity |
| **Required Margin** | `$1.14` | Leverage 1:1000 |
| **Entry Zone** | **`5699.20 - 5700.93`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`5693.51`** | 7.42 points distance |
| **Take Profit 1 (TP1)** | **`5719.48`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`5730.61`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`5708.35 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.0 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bullish HH/HL structure progression
- POI: H4 BULLISH_OB [5608.21-5645.92] (CLEAR_DIRECT_POI)
- k-NN Analogs (k=20): 60.0% win rate, +0.99R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce strict M15 candle close confirmation and minimum sweep candle count before allowing any limit pullback execution on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 3017.57 (3-candle hold); M15 MSS: Bearish body close shift below 3047.33; POI: H1 BULLISH_OB [2987.48-3019.53] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3015.11; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 28.41 (3-candle hold); M15 MSS: Bearish body close shift below 26.75; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [26.13-26.62] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 26.62; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 247310.24 (2-candle hold); POI: H4 BULLISH_IFVG [247511.95-251268.72] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 247691.78; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9910.05 (4-candle hold); POI: M15 BULLISH_IFVG [9899.42-9906.57] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [9907.56-9939.17] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9905.46; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 3054.36; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2988.98-2997.44] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3057.36-3117.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3043.27
- **1HZ100V**: H1_M15_UNALIGNED: POI: H1 BULLISH_BREAKER [2111.96-2163.37] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2167.50-2213.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2107.74; Pure PA: Support-to-Resistance polarity flip @ 2126.06
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDL swept at 84917.04 (4-candle hold); POI: M15 BULLISH_IFVG [84931.31-84959.08] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 85086.16; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [124264.40-124707.49] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 123464.04; Pure PA: Support-to-Resistance polarity flip @ 123881.14; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [58200.68-59118.04] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 56902.58; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [42787.04-43226.36] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [43795.54-43870.27] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43666.87; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [410.92-414.07] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [416.94-422.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 410.40; Pure PA: Support-to-Resistance polarity flip @ 416.21
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 16164.45 (3-candle hold); POI: H4 BULLISH_BREAKER [16104.75-16181.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [16162.43-16183.62] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16164.45; Pure PA: Support-to-Resistance polarity flip @ 16183.62; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

