## Strict Fact-Backed Verification Mandate (Zero Speculation & Zero Unilateral Modification Rule)
- **NEVER MAKE ANY LOGICAL CHANGES WITHOUT PRIOR APPROVAL**: The AI assistant MUST NEVER make ANY logical changes to the codes (Pine Script indicators, Python BlackBox algorithms, TypeScript/Next.js routes, background scanners, or any other codebase component) ever without taking the user's explicit prior approval.
- **ONLY INSTRUCTED CHANGES & ZERO ADDITIONS EVER**: The AI assistant MUST ONLY perform the exact instructed changes requested by the user and MUST NEVER add anything extra to it ever. No side modifications, no unsolicited logic alterations, and no secondary adjustments without direct permission.
- **FACT-BACKED VERIFICATION ONLY**: The AI assistant MUST NEVER answer questions, diagnose trades, explain indicators, or evaluate conditions without first backing claims with verifiable facts (exact source code line inspection, live Supabase database queries, or deterministic mathematical proof).
- **ZERO ASSUMPTIONS & SPECULATION**: Never assume or guess a trade status, concurrency state, day type, or indicator trigger. Every claim must be demonstrated step-by-step with raw data and exact mathematical calculations.
- **ZERO UNILATERAL LOGIC ALTERATIONS**: The AI assistant is strictly forbidden from modifying, adding, or deleting Pine Script strategy triggers (`CanBuy`, `CanSell`, session arrays, or execution wrappers), signal qualification conditions, or trade management logic without the user's explicit prior permission and direct instruction.
- **H4 / L4 LIMIT TOUCH-POINT GATING**:
  - For 15m Intraday trades:
    - Long trades (`longAllowed` and `_buy` inside `initializeAndPushTrade`) MUST be linked to **`low < H4`** (verifying that the candle's touch-point/wick reaches below H4).
    - Short trades (`shortAllowed` and `_sell` inside `initializeAndPushTrade`) MUST be linked to **`high > L4`** (verifying that the candle's touch-point/wick reaches above L4).

## Version 1.0: Stretch Runner TP Scale-Out & fLongEMA (55 EMA) Trailing SL Mandate (Effective November 29, 2026)
- **TAKE PROFIT LEVELS ACROSS TRADE TYPES**:
  - Across TradingView Pine Script indicators (`TLCS_Live_Pivot_Alerts.pine`, `TV Indicator/TLCS_Live_Pivot_Alerts.pine`, `TV_Indicator_Full_Code.txt`) and Python BlackBox engines (`algo_engine/strategies.py`, `algo_engine/trade_manager.py`):
    - **Core Trend Trades (Pathway 1: $2.00 : 1$ Initial R:R)**:
      - **$$\text{TP}_1 = 2.00 \times \text{ATR}$$** (High-expectancy initial scale-out; $2.00 : 1$ Initial R:R)
      - **$$\text{TP}_2 = 3.50 \times \text{ATR}$$** (Core structural intraday swing target)
      - **$$\text{TP}_3 = 5.00 \times \text{ATR}$$** (Extended momentum impulse target)
      - **$$\text{TP}_4 = 7.00 \times \text{ATR}$$** (Full trend expansion; complete runner exit)
    - **Divergence Trades (Synchronized: $2.0, 3.5, 5.0, 7.0 \times \text{ATR}$)**:
      - **$$\text{TP}_1 = 2.00 \times \text{ATR}$$** (High-expectancy initial scale-out)
      - **$$\text{TP}_2 = 3.50 \times \text{ATR}$$** (Core structural intraday swing target)
      - **$$\text{TP}_3 = 5.00 \times \text{ATR}$$** (Extended momentum impulse target)
      - **$$\text{TP}_4 = 7.00 \times \text{ATR}$$** (Full trend expansion; complete runner exit)
- **CORE TREND SHALLOW 40% ENTRY & MIDPOINT-EXTENDED LEVELS**:
  - Applicable strictly to **Core Trend trades** (**Missile, Scalp, Lightning, Extreme Reversal**):
    - **Shallow 40% Entry Level**:
      - Long: Pullback is 40% from the high $\implies \text{Entry}_{\text{Long}} = \text{High} - 0.40 \times (\text{High} - \text{Low})$.
      - Short: Pullback is 40% from the low $\implies \text{Entry}_{\text{Short}} = \text{Low} + 0.40 \times (\text{High} - \text{Low})$.
    - **Levels Extended from 50% Midpoint**: Stop Loss and Take Profit levels extend strictly from the signal candle 50% Midpoint ($\text{Midpoint} = (\text{High} + \text{Low}) / 2.0$):
      - **Initial SL**: $\text{Midpoint} \mp 1.00 \times \text{ATR}$ (`slAtrMultInput = 1.0`), establishing an undiscounted $2.00 : 1$ initial risk-to-reward ratio with $\text{TP}_1$.
      - **$$\text{TP}_1$$**: $\text{Midpoint} \pm 2.00 \times \text{ATR}$
      - **$$\text{TP}_2$$**: $\text{Midpoint} \pm 3.50 \times \text{ATR}$
      - **$$\text{TP}_3$$**: $\text{Midpoint} \pm 5.00 \times \text{ATR}$
      - **$$\text{TP}_4$$**: $\text{Midpoint} \pm 7.00 \times \text{ATR}$
    - **Divergence Trades Untouched**: Divergence trades remain 100% untouched (50% midpoint confirmation touch entry, confirmation candle extreme initial SL $\pm 0.5 \times \text{AvgCandleSize}_{10}$, and synchronized $[2.0, 3.5, 5.0, 7.0] \times \text{ATR}$ Take Profit grid).
- **REVISED CORE TREND TRAILING SL & SCALE-OUT RULES (DYNAMIC DUAL-EMA 32/55 VOLATILITY SWITCHER & RIGID STEP LOCK)**:
  - Applicable strictly to **Core Trend trades** (**Missile, Scalp, Lightning, Extreme Reversal**):
    - **Dynamic Dual-EMA Volatility Switcher Architecture**:
      - **High Volatility Regime** ($\text{ATR} > \text{SMA}(\text{ATR}, 20)$ or $\text{Candle Range} > 1.5 \times \text{ATR}$): Switch active trailing EMA to **`fMedEMA` (32 EMA)** to aggressively lock in peak runner gains and protect against sharp impulse mean-reversion.
      - **Normal/Low Volatility Regime**: Switch active trailing EMA to **`fLongEMA` (55 EMA)** to absorb ordinary market noise without premature shakeouts.
      - Dynamic Active EMA: $\text{activeCoreTrailEMA} = \text{isHighVol} \ ? \ \text{fMedEMA} : \text{fLongEMA}$.
    - **Stage 0 (Entry to TP1)**:
      - **Initial SL**: Pure Fixed 1.0 ATR anchored to $\text{Midpoint} \mp 1.00 \times \text{ATR}$ (`slAtrMultInput = 1.0`), giving the trade room to absorb market noise.
    - **Stage 1 (At TP1 Hit: $\text{Midpoint} \pm 2.00 \times \text{ATR}$)**:
      - Evaluates `canTrailEMA` against `activeCoreTrailEMA`:
        - Long: `activeCoreTrailEMA > trade.entryLevel` and `activeCoreTrailEMA < close`
        - Short: `activeCoreTrailEMA < trade.entryLevel` and `activeCoreTrailEMA > close`
      - **Pathway A (Normal: `canTrailEMA` is True)**:
        - Scale-out: Bank **50% position profit** immediately (`positionRemaining -= 50%`).
        - Breakeven Lock: Instantly move Stop Loss to **Breakeven** ($\text{slLevel} = \text{entryLevel}$).
        - Ratchet Active: Activate dynamic trailing along `activeCoreTrailEMA`.
      - **Pathway B (Fallback: `canTrailEMA` is False - Lagging EMA Protection)**:
        - If `activeCoreTrailEMA` is still lagging behind the entry price, do NOT force SL to Breakeven or bank profit prematurely.
        - Initial protective SL remains locked until price reaches the **50% Midpoint between TP1 and TP2** ($(\text{TP}_1 + \text{TP}_2) / 2.0 = \text{Midpoint} \pm 2.75 \times \text{ATR}$).
        - Once this Midpoint is reached, move SL to **Breakeven** ($\text{slLevel} = \text{entryLevel}$).
        - The 50% scale-out is deferred and banked upon reaching $\text{TP}_2$.
    - **Stage 2 (Between TP1 and TP2)**:
      - For remaining 50% runner position, SL dynamically ratchets tick-by-tick along `activeCoreTrailEMA`:
        - Long: $\text{slLevel} = \max(\text{slLevel}, \text{activeCoreTrailEMA})$ (floored at Breakeven).
        - Short: $\text{slLevel} = \min(\text{slLevel}, \text{activeCoreTrailEMA})$ (capped at Breakeven).
      - Ratchet is strictly one-way: SL never pulls back if EMA turns adverse.
    - **Stage 3 (At TP2 Hit: $\text{Midpoint} \pm 3.50 \times \text{ATR}$)**:
      - Rigid Step Lock floor: Stop Loss is immediately locked at **$\text{TP}_1$ level** ($\text{slLevel} = \text{tp1Level} = \text{Midpoint} \pm 2.00 \times \text{ATR}$).
      - Secures a minimum guaranteed gain of $+2.0\text{R}$ on remaining position.
      - If 50% scale-out was deferred by Pathway B fallback, bank 50% profit now.
    - **Stage 4 (At TP3 Hit: $\text{Midpoint} \pm 5.00 \times \text{ATR}$)**:
      - Rigid Step Lock floor: Stop Loss is advanced and locked at **$\text{TP}_2$ level** ($\text{slLevel} = \text{tp2Level} = \text{Midpoint} \pm 3.50 \times \text{ATR}$).
      - Secures a minimum guaranteed gain of $+3.5\text{R}$ on remaining position.
    - **Stage 5 (At TP4 Hit: $\text{Midpoint} \pm 7.00 \times \text{ATR}$ - Full Expansion Exit)**:
      - **100% Complete Runner Exit**: The remaining 50% position is closed in full at $+7.0\text{R}$ ($+6.0\text{R}$ net profit gain). Trade lifecycle concludes.
- **REVISED DIVERGENCE TRAILING SL & STEP LOCK RULES (SYNCHRONIZED $2.0, 3.5, 5.0, 7.0\text{R}$ TP GRID)**:
  - Applicable strictly to **Divergence trades** (**Regular Bullish/Bearish & Hidden Bullish/Bearish Divergence**):
    - **Stage 0 (Entry to TP1)**: Initial SL anchored strictly to confirmation candle extreme $\pm 0.5 \times \text{AvgCandleSize}_{10}$.
    - **Stage 1 (At TP1 Hit: $\text{Entry} \pm 2.00 \times \text{ATR}$)**: Bank **25% profit**. SL remains at initial protective extreme (does NOT jump to Breakeven at TP1 to avoid premature shakeouts).
    - **Stage 2 (Midpoint TP1-TP2: $\text{Entry} \pm 2.75 \times \text{ATR}$)**: When price reaches $(\text{TP}_1 + \text{TP}_2)/2.0$, move SL to **Breakeven** ($\text{slLevel} = \text{entryLevel}$).
    - **Stage 3 (At TP2 Hit: $\text{Entry} \pm 3.50 \times \text{ATR}$)**: Bank **25% profit** (50% cumulative). Lock SL floor at **$\text{TP}_1$ level** ($\text{Entry} \pm 2.00 \times \text{ATR}$).
    - **Stage 4 (At TP3 Hit: $\text{Entry} \pm 5.00 \times \text{ATR}$)**: Bank **25% profit** (75% cumulative). Lock SL floor at **$\text{TP}_2$ level** ($\text{Entry} \pm 3.50 \times \text{ATR}$).
    - **Stage 5 (At TP4 Hit: $\text{Entry} \pm 7.00 \times \text{ATR}$)**: Bank final **25% profit** (100% cumulative exit). Any remaining tail position trails along `fMed_EMA` (21 EMA) floored at $\text{TP}_3$.
    - **Priority Exit**: Confirmed opposing divergence triggers immediate priority exit across all stages.
- **VECTORBT 15-MINUTE EMPIRICAL BENCHMARKS (56,885 BARS, 17 INSTRUMENTS)**:
  - Profit Factor: **`3.336`** (vs baseline `0.880`, **+279.1%** increase).
  - Win Rate: **`60.16%`** (vs baseline `26.29%`, **+33.87%** boost).
  - Portfolio Max Drawdown: **`13.80%`** (compressed from baseline `98.0%`, **-84.2%** reduction).

## Version 1.0: Canonical Production Release & Comprehensive Platform Rebranding Mandate (Effective November 24, 2026)
- **CANONICAL PRODUCTION RELEASE REBRANDING (VERSION 1.0 / v1.0.0)**:
  - The application version across all repositories (`RemoteURL`, `Tv-Alert-Mobile`, `TLCS_Website_Deploy`), packages (`package.json`), and user interface components (`page.tsx`) is officially rebranded from developmental iteration v5.0 to **Version 1.0 (`v1.0.0` / `1.0.0`)**.
  - All visual terminal headers (`TLCS PRO v1.0`), daemon status monitors (`Active Daemon v1.0`), and store legal badges (`Store Ready v1.0`) reflect canonical Version 1.0 production status.
- **APPLICATION LOADING SCREEN INSPIRATIONAL MAXIM & AUTHOR CREDENTIALS**:
  - Across `AuthGuard.tsx` on the application initialization and authentication screen:
    - **Trading Maxim**: The flashy animated maxim **`TRADE WHAT YOU SEE AND NOT WHAT YOU FEEL`** is permanently rendered beneath the secure link decryption status, styled with a multi-stop amber-to-gold gradient (`from-amber-500 via-orange-500 to-yellow-400`), dynamic breathing motion pulse, glowing drop-shadow aura, and radiant underline.
    - **Author Attribution Footer**: The official professional credential footer is anchored to the bottom of the loading viewport:
      $$\text{Built by: Vishant Vyankat Meshram, CFTe, CMT (L3 Pass - December 2024)}$$
- **CONSOLIDATED VERSION 1.0 ARCHITECTURAL CORE FREEZE**:
  - All quantitative trading intelligence engines, execution rules, and data structures are frozen under Version 1.0:
    1. **Divergence Execution**: Midpoint touch limit entry on confirmation candle ($(\text{high} + \text{low}) / 2.0$) with initial SL anchored to D/H candle extreme $\pm 0.5 \times \text{AvgCandleSize}_{10}$.
    2. **Core Trend Strategy Execution**: Option B initial SL anchored to signal bar extreme $\pm 0.50 \times \text{ATR}$.
    3. **Daily Timeframe (1D) Swing Framework**: Anchored strictly to Weekly CPR, Weekly Camarilla ($H_4/L_4$), and Weekly Value Areas. Multi-day swing limits persist indefinitely across calendar days and are 100% exempt from intraday EOD sweeps.
    4. **Frontend Response Timing**: Decoupled leaf clock components (`<LiveHeaderDate />` and `<LiveScreensaverClock />`), eliminating the 1-second global re-render loop across 19,000+ lines.
    5. **Network Telemetry**: 30s background safety poll paired with instant Supabase Realtime WebSocket push.
    6. **Deterministic VectorBT Confluence Benchmarks**: 72,008 empirical hourly bars delivering Profit Factors from 1.22 to 1.44 and up to -86% drawdown reduction.

## Version 1.0: Immediate Power Candle Divergence Confirmation & Late-Session Exemption Mandate (Effective November 26, 2026)
- **IMMEDIATE POWER CANDLE FAST-TRACK CONFIRMATION ON BAR 1**:
  - For all Divergence signals (Regular Bullish/Bearish Divergence and Hidden Bullish/Bearish Divergence) across TradingView Pine Script indicators and Python BlackBox algorithms:
    - **Power Candle Definition**: A candle with real body $\ge 0.60 \times (\text{High} - \text{Low})$ and directional close ($\text{Close} > \text{Open}$ for Long; $\text{Close} < \text{Open}$ for Short).
    - **Immediate Fast-Track on Bar 1**: When the candle immediately following divergence (`barsSince == 1`) is a Power Candle, the trade confirms **immediately upon Bar 1 close**.
    - **DMI Momentum Lag Exemption**: Bar 1 Power Candle confirmation is strictly exempt from the lagging DMI momentum check (`not (minus > plus)` / `not (plus > minus)`).
    - **Standard Confirmation Retained for Ordinary Candles**: If Bar 1 is an ordinary candle or confirmation occurs on Bars 2 to 5, the standard directional close and symmetrical DMI filters strictly apply.
- **DIVERGENCE EXEMPTION FROM BLACKBOX LATE-SESSION CUTOFF**:
  - In `algo_engine/nse100_scanner.py`, divergence signals are strictly exempt from the 14:00 IST (NSE) and 22:00 IST (MCX) entry cutoffs, allowing structural reversals to be captured through market close.
- **ZERO TIME-OF-DAY RESTRICTION IN PINE SCRIPT PLOTTING**:
  - Pine Script plots for `D` and `H` (`label.new` and `plotshape`) operate with 100% time-neutral math across all session hours with zero cutoff filters.

## Version 1.0: Alert Dashboard Narrow CPR (NCPR) & Oscillator Divergence Parity Mandate (Effective November 26, 2026)
- **NARROW CPR (NCPR) CALCULATION & MATRIX DISPLAY**:
  - Across `TLCS_Main_Dashboard_7Day_Matrix.pine`:
    - Evaluates Daily Central Pivot Range ($\text{TC}, \text{BC}, \text{Pivot}$) from the completed daily candle across all 9 target instruments (`NSE:NIFTY`, `NSE:BANKNIFTY`, `NSE:FINNIFTY`, `NSE:MIDCPNIFTY`, `MCX:CRUDEOIL1!`, `MCX:NATURALGAS1!`, `MCX:GOLD1!`, `MCX:SILVER1!`, `MCX:COPPER1!`).
    - Calculates $\text{CPR Width} = |\text{TC} - \text{BC}|$ and dynamic 14-day baseline: $\text{AvgWidth}_{14} = \text{SMA}(\text{CPR Width}, 14)$.
    - Flags Narrow CPR when $\text{CPR Width} < 0.50 \times \text{AvgWidth}_{14}$.
    - Renders a dedicated 28th row in the 7-Day Performance & Blueprint Matrix table labeled `"📏 Narrow CPR (NCPR)"`.
- **DETERMINISTIC SESSIONOPENMATRIX CPR JSON PAYLOAD**:
  - The `SessionOpenMatrix` alert broadcast payload is augmented with a structured `"cpr"` dictionary containing exact levels for each instrument `u1` to `u9`:
    `{"sym": ticker, "ncpr": bool, "dtc": float, "dbc": float, "dp": float, "cpr_width": float}`.
  - Ensures autonomous downstream ingestion by mobile/cloud screeners without requiring secondary lookups.
- **PINE SCRIPT OSCILLATOR GEOMETRY PARITY**:
  - Price pivots across all indicators evaluate extreme highs and lows (`array.from(high, close, low)`), guaranteeing exact mathematical parity with `TLCS_Native_Oscillator.pine`.
  - Divergence sentiment evaluation is unconstrained: `divergence = sentiment < 0 ? 1 : trend != dir and sentiment > 0 ? -1 : 0`.

## Version 1.0: Multi-Day 1D Swing Trade Persistent Retention & Age/Date Badges Mandate (Effective November 27, 2026)
- **PERSISTENT MULTI-DAY SWING RETENTION UNTIL EXPLICIT INVALIDATION**:
  - Across `page.tsx`, `RemoteURL/page.tsx`, and `Tv-Alert-Mobile/src/app/page.tsx`:
    - On the `INSIGHTS` tab (`Swing Trading Opportunities` / `renderDhanLiveSignalsSection`), pending limit orders (`tradeLifecycle === 'ACTIVE LIMIT'`) and live execution positions (`tradeLifecycle === 'LIVE'`) for the Daily Timeframe (`1D` / `DAILY`) MUST persist and remain continuously visible across session calendar date boundaries.
    - Swing trades must NEVER be hidden or dropped by intraday date cutoffs (`sessionFilter === 'TODAY'`). They remain strictly active until explicitly closed or invalidated (hit Initial SL, hit TP targets, cancelled, or closed by trader).
    - `extractDhanScreenerAssets` on `activeTab === 'INSIGHTS'` bypasses the `'TODAY'` session cutoff (`activeTab === 'INSIGHTS' ? 'ALL' : liveSignalsSessionFilter`).
    - `eligibleSignals` strictly exempts `setupType === 'ALL_LIVE'` and 1D Swing trades from intraday confluence filter gating.
    - Daily execution strategy parity: `CONFLUENCE` (`FIRE`), `LIGHTNING`, `EXT_REV`, `OUTSIDE_REV`, `MISSILE`, `SCALP`, `DIV`, `WICK_REV`, `DOJI_REV`, and `SWING` are all fully approved and rendered across Tier 1 filter pills and the Matrix view.
- **SIGNAL AGE & CALENDAR DATE VISIBILITY**:
  - Every signal calculates elapsed age (`ageStr`: `Today`, `1d ago`, `${diffDays}d ago`) and IST calendar date (`dateStr`: e.g., `Nov 25`, `Nov 27`).
  - **Matrix Chips**: Appends `📅 {asset.ageStr}` badge to Bullish and Bearish chips in the compact Matrix view.
  - **List View**: Displays calendar date pill (`asset.dateStr`) in Col 1 alongside candle time IST, and elapsed age badge (`📅 {asset.ageStr}`) in Col 2 alongside lifecycle pills.
  - **Asset Detail Modal**: Displays both formatted calendar date and elapsed age in the modal header and timeline banner (`PLACED: {dateStr} ({ageStr})`).

## Version 1.0: Universal All-Tables Filter Label Double-Tap / Double-Click Activation Mandate (Effective November 28, 2026)
- **ELIMINATION OF HOVER & ACCIDENTAL TOUCH POPOVERS ACROSS ALL TABLES**:
  - Across `Tv-Alert-Mobile/src/app/globals.css`, filter names and row header labels (`.table-row-label`) across ALL tables (Screener Matrix, Day Types, Sequences, Dhan Matrix, Insights Performance Breakdown by Signal Family, Confluence Models, Day Types, and Hub Market Segregation) are 100% hidden by default (`display: none !important;`).
  - Merely hovering with a mouse cursor, swiping horizontally through days, dragging to scroll, or tapping/touching cells on smartphone displays must NEVER trigger floating filter label bubbles (`Outside Day Blueprint`, `Scalp`, `Price Divergences`, etc.).
- **STRICT DOUBLE-CLICK / STATIONARY DOUBLE-TAP INTERACTION ACTIVATION**:
  - Across `page.tsx`, `RemoteURL/page.tsx`, and `Tv-Alert-Mobile/src/app/page.tsx`:
    - Touch displacement tracking (`touchstart` / `touchmove`) automatically detects scrolling/swiping ($> 8\text{ px}$ displacement) and cancels tap registration so dragging/swiping across days NEVER registers as a tap.
    - Row header filter labels (`.table-row-label`) are displayed strictly and exclusively when a user intentionally **clicks twice (desktop `dblclick`)** or **double-taps (mobile `touchend` with stationary contact and $120\text{ ms} \le \Delta t \le 380\text{ ms}$ on the exact same cell)** the row symbol/header.
    - Activation dynamically attaches `.table-row-label-active` to the cell, displaying the high-contrast floating popover bubble.
    - The active label automatically dismisses after a 4-second timeout, on tapping outside, or upon double-clicking/double-tapping the cell a second time.

## Version 1.0: TradingView Pine Script Quote/Maxim Typography & Multi-Market Alert Architecture Mandate (Effective November 28, 2026)
- **TRADINGVIEW PINE SCRIPT QUOTE & MAXIM TYPOGRAPHY HIERARCHY**:
  - Across TradingView Pine Script sidebar and oscillator widgets:
    - **Header Bold Weight**: Section titles `🎯 𝗔𝗩𝗢𝗜𝗗:` and `🎯 𝗙𝗢𝗟𝗟𝗢𝗪:` utilize Mathematical Sans-Serif Bold Unicode characters with an explicit 1-line blank space (`\n\n`) below each header.
    - **Normal Font Weight For Items**: Individual psychological trap and discipline items (`⛔ Greed`, `⛔ Fear`, `⛔ Hope`, `⛔ Revenge`, `✅ Discipline`, `✅ Rules`) are rendered in standard, clean normal font weight (`text.format_none`), preventing visual bloat and double-bold canvas blur.
    - **Trading Maxim Typography**: The trading maxim `"Trade What You SEE / And Not What You FEEL"` emphasizes key operative verbs (`SEE` and `FEEL`) in all-caps, rendered with native bold formatting (`text_formatting = text.format_bold`) without heavy Unicode doubling.
    - **Vertical Elevation & Subpane Clearance**: Rules table (`_quote`) is anchored at `Middle-Left` (`position.middle_left`) and Maxim table (`_quote1`) is anchored at `Bottom-Left` (`position.bottom_left`). Elimination of empty padding rows (0, 1, 2) maintains compact vertical height ($\le 115\text{ px}$), ensuring zero clipping against indicator headers or subpane boundaries.
- **MULTI-MARKET SCANNER & ALERT AUTHORITY DELEGATION**:
  - **Main Indicator Execution Authority**: The Main Indicator (`VM Boss Indicator` / `TLCS_Live_Pivot_Alerts.pine`) remains the exclusive single source of truth for all quantitative trade qualifications (Option B initial Stop Loss, Divergence confirmation midpoint touch, Camarilla $H_4/L_4$ wick gating, Daily CPR Value Area filters) and structured JSON webhook payloads ingested by the Next.js app and BlackBox execution pipeline.
  - **Oscillator Multi-Market Surveillance**: The Oscillator (`VM Boss Oscillator`) operates as a visual multi-market screener across universe targets (`u1` to `u6`: GIFT Nifty, Bank Nifty, Crude, NatGas, Gold, Silver).
  - **Permanent Signal Link Persistence**: The intraday fire signal export link (`fireSignalInput`) is locked into the chart instance via TradingView's native **"Defaults → Save as default"** and saved into the **Indicator Template (`VM Boss Setup`)**, ensuring 100% mathematical fidelity to the Main Indicator's 7 qualification layers without requiring manual re-selection.
  - **Standardized Alert Naming Convention**: Alert names in TradingView are standardized as `VM Boss: {{ticker}} ({{interval}})`, dynamically resolving clean, legible ticker labels across desktop alert lists and mobile push notifications.

## Version 1.0: Canonical Database Purge & Fresh Forward Baseline Mandate (Effective November 27, 2026)
- **CANONICAL DATABASE PURGE & COMPLETE STATE RESET**:
  - Across Supabase database tables (`signals`, `shadow_signals`, `weekly_performance_logs`):
    - All historical signal alerts, shadow executions, and legacy weekly snapshots are permanently purged.
    - Active limit caches, open positions, closed trade history, and legacy metrics across all application tabs (`DASHBOARD`, `MARKETS`, `INSIGHTS`, `LOGS`, `PERFORMANCE`, `TERMINAL`) are reset completely to a pristine zero state.
- **NEW CANONICAL FORWARD BASELINE ANCHOR (NOVEMBER 27, 2026)**:
  - Across `page.tsx`, `RemoteURL/page.tsx`, and `Tv-Alert-Mobile/src/app/page.tsx`:
    - The system baseline anchor `BASELINE_START_MS` is advanced to **`1795717800000` (November 27, 2026 00:00:00 IST)**.
    - All scorecard and performance statistics tables (`canonicalFamilyStats`, `confluenceBenchmarkStats`, `dayTypeStats`, `dhanScreenerSetupStats`) strictly anchor forward from `BASELINE_START_MS`.
    - Visual badge tags on the performance matrices are updated to `● NOV 27, 2026+ BASELINE`.
  - Signal registration, trade logging, and live performance tracking commence strictly afresh from the next incoming signal alert.

## Version 1.0: Realized P&L Parity & Performance Header Win Rate Synchronization Mandate (Effective November 26, 2026)
- **CANONICAL WIN EVALUATION & REALIZED P&L SINGLE SOURCE OF TRUTH**:
  - Across `page.tsx`, `RemoteURL/page.tsx`, and `Tv-Alert-Mobile/src/app/page.tsx`:
    - In `resolveOutcome(s)`: The `exact_pct` and realized P&L evaluation is strictly prioritized ahead of default loss classifications.
    - Any closed trade with positive realized percentage (`exact_pct > 0`) or positive rupee P&L is deterministically evaluated as `WIN`.
    - Trades closed via `DIVERGENCE EXIT` or tactical profit locks evaluate the actual price delta ($\text{Exit} - \text{Entry}$ for Long; $\text{Entry} - \text{Exit}$ for Short); if positive, they are strictly classified as `WIN`.
- **100% MATHEMATICAL PARITY ACROSS HEADER CARDS & TRADE DISTRIBUTION**:
  - `todayWinCount`, `todayLossCount`, `weeklyWinCount`, and `weeklyLossCount` strictly inspect both canonical `resolveOutcome(s) === 'WIN'` and positive realized gain (`exact_pct > 0` or rupee P&L $> 0$).
  - Eliminates the discrepancy between the top Performance KPI header cards (`TODAY'S SUCCESS`, `WEEKLY SUCCESS`) and the granular Trade Distribution chart, guaranteeing identical win counts and success rates across all viewports.

## Version 5.0: System Access Response Timing Acceleration, Database Decluttering & Data Sanity Pipeline Mandate (Effective November 24, 2026)
- **ROOT COMPONENT 1-SECOND RE-RENDER STORM ELIMINATION**:
  - Across `Tv-Alert-Mobile/src/app/page.tsx`, `page.tsx`, and `RemoteURL/page.tsx`:
    - The live date and screensaver clock interval updates are strictly isolated inside dedicated leaf sub-components (`<LiveHeaderDate />` and `<LiveScreensaverClock />`).
    - The root `MobileScreensaver` component is strictly decoupled from high-frequency clock state updates (`currentTime`, `headerDayShort`, `headerDateShort`, etc.), completely eliminating the 1,000ms global re-render loop across the 19,000-line DOM tree.
    - Tab navigation (`activeTab === 'DASHBOARD' | 'MARKETS' | 'INSIGHTS' | 'LOGS' | 'PERFORMANCE' | 'TERMINAL'`), scrolling, and filter interactions execute with instant client responsiveness.
- **SMART REALTIME-FIRST POLLING & PAYLOAD OPTIMIZATION**:
  - In `fetchIntradaySignals` and `fetchState`:
    - Primary real-time synchronization is driven strictly via the active Supabase Realtime channel (`tlcs_intraday_feed_realtime`).
    - Background safety polling is relaxed from 5 seconds to 30 seconds (`30000ms`), preventing CPU churn, continuous GC pressure, and redundant network traffic.
    - Query limits on `signals` and `shadow_signals` are streamlined from 2,000 down to 500 recent records, slashing JSON payload deserialization latency by >75%.
- **DATABASE DECLUTTERING & 100% DATA SANITY INTEGRITY**:
  - Across Supabase database tables (`signals`, `shadow_signals`, `weekly_performance_logs`):
    - All historical records with exit statuses (`EOD Exit`, `Divergence Exit`, `Hit Initial SL`) must have valid non-null `exit_price` and reconciled `outcome` values (`WIN`, `LOSS`, `BREAKEVEN`).
    - Duplicate historical signal records sharing identical symbol, strategy, and timestamp keys are permanently purged.
    - Unexecuted intraday limits from prior sessions are cleanly swept to `status: 'CANCELLED'` (`EXPIRED_LIMIT`), while multi-day 1D swing limits (`USDJPY`, etc.) are strictly preserved.
    - `weekly_performance_logs` is deterministically synchronized with the sanitized trade ledger, guaranteeing 0 desyncs across the platform.

## Version 5.0: Divergence Confirmation Candle Midpoint Entry & D/H Candle Extreme SL Mandate (Effective November 24, 2026)
- **CONFIRMATION CANDLE MIDPOINT TOUCH ENTRY LEVEL (ACTIVE LIMIT)**:
  - For all Divergence signals (Regular Bullish/Bearish Divergence and Hidden Bullish/Bearish Divergence) across both TradingView Pine Script indicators and Python BlackBox algorithms:
    - The entry level (`entryLevel` / `sig_entry` / `entryPrice`) is strictly established as the **midpoint of the confirmation candle**:
      $$\text{entryLevel} = \frac{\text{high} + \text{low}}{2.0}$$
    - **No Immediate Confirmation Bar Execution**: No trade will EVER be initiated on the confirmation candle itself.
    - **Future Candle Touch Execution**: Trade initiates strictly on subsequent future candles when price touches `entryLevel` (`low <= entryLevel` for Long; `high >= entryLevel` for Short).
    - Until touched, the trade is strictly maintained as a pending limit order (`status: 'ACTIVE LIMIT'`, `hasHitEntry = false`) on charts, alerts, and application UI.
- **INITIAL STOP LOSS (SL) ANCHORED TO CONFIRMATION CANDLE EXTREMES (DIV_SL_0.5_AVG10 CONFIRMATION REGIME)**:
  - The initial Stop Loss level (`slLevel` / `stop_loss`) for Divergence signals is strictly anchored above or below the swing extreme of the **confirmation candle** with an offset of 0.5 times the average range of the last 10 candles:
    - Average size of last 10 candles:
      $$\text{AvgCandleSize}_{10} = \frac{1}{10} \sum_{k=0}^{9} (\text{High}_{i-k} - \text{Low}_{i-k}) \quad (\text{Pine: } \text{ta.sma}(\text{high} - \text{low}, 10))$$
    - Offset: $\Delta_{\text{SL}} = 0.5 \times \text{AvgCandleSize}_{10}$
    - **Long Divergence**: Set strictly below the low of the confirmation candle:
      $$\text{slLevel} = \text{Low}_{\text{confirm}} - 0.5 \times \text{AvgCandleSize}_{10}$$
    - **Short Divergence**: Set strictly above the high of the confirmation candle:
      $$\text{slLevel} = \text{High}_{\text{confirm}} + 0.5 \times \text{AvgCandleSize}_{10}$$
    - Fallback: In the edge case where confirmation candle extreme is not defined, fall back to entry $\pm 0.5 \times \text{ATR}$.
- **CORE STRATEGY INITIAL STOP LOSS ANCHORED TO SIGNAL BAR EXTREME (OPTION B REGIME)**:
  - For all Core Trend signals (Missile, Scalp, Lightning, Extreme Reversal) across both TradingView Pine Script indicators and Python BlackBox algorithms:
    - Initial Stop Loss is anchored strictly to the Signal Bar Extreme with a 0.50x ATR buffer (verified via VectorBT optimization across 72,008 bars delivering maximum Net Return of +276.70% and strongest future forward-walk gain of +49.26%):
      - **Long**: $\text{slLevel} = \text{Low}_{\text{signal}} - 0.50 \times \text{ATR}$
      - **Short**: $\text{slLevel} = \text{High}_{\text{signal}} + 0.50 \times \text{ATR}$
- **PROFIT TARGETS & TRAILING SL EXTENSION FROM ENTRY**:
  - All profit targets (TP1, TP2, TP3, TP4) and Breakeven / Trailing Stop mechanisms are mathematically extended from `entryLevel`:
    - $\text{TP}_k = \text{entryLevel} \pm k \times \text{ATR}$
    - Breakeven moves SL to `entryLevel` when price reaches the 50% midpoint between TP1 and TP2.
- **PARITY ACROSS ALL INDICATORS & ENGINES**:
  - Pine Script: `TLCS_Live_Pivot_Alerts.pine`, `TV Indicator/TLCS_Live_Pivot_Alerts.pine`, `TV Indicator/TLCS_Daily_TF_Indicator.pine`, `TV_Indicator_Full_Code.txt`, `user_code.pine`.
  - Python BlackBox: `algo_engine/strategies.py`, `algo_engine/shadow_pipeline.py`, `algo_engine/trade_manager.py`, `algo_engine/run_daily_scanner.py`, `algo_engine/nse100_scanner.py`.

## Version 5.0: VectorBT Confluence Benchmark Metrics Refresh Post Initial SL & Divergence Midpoint Entry Optimization Mandate (Effective November 24, 2026)
- **DETERMINISTIC 72,000-BAR EMPIRICAL BENCHMARKS**:
  - Across the INSIGHTS tab (`activeTab === 'INSIGHTS'`) under `🔥 VectorBT Confluence Quantitative Benchmark vs Live System` in `Tv-Alert-Mobile/src/app/page.tsx`, `page.tsx`, and `RemoteURL/page.tsx`:
    - All empirical benchmarks are deterministically synchronized from 72,008 hourly bars across 17 multi-asset target instruments under Version 5.0 optimized regimes:
      1. Divergence Signals: `DIV_SL_0.5_AVG10` (Midpoint touch entry, initial SL anchored to D/H candle extreme $\pm 0.5 \times \text{AvgCandleSize}_{10}$).
      2. Core Trend Signals: `CORE_SL_BAR_EXTREME` (Option B: Signal bar extreme $\pm 0.50 \times \text{ATR}$).
- **MODEL-LEVEL EMPIRICAL BENCHMARKS (`MODELS` MATRIX)**:
  - **Missile + Divergence (`MISSILE_DIV`)**: Standalone PF: `1.12`, Confluence PF: `1.22`, Edge Delta: `+8.9%`, Standalone MDD: `40.53%`, Confluence MDD: `35.35%`, MDD Reduction: `-12.8%`, VBT Win Rate (excl. BE): `42.06%`.
  - **Scalp + Divergence (`SCALP_DIV`)**: Standalone PF: `1.11`, Confluence PF: `1.44`, Edge Delta: `+29.7%`, Standalone MDD: `48.21%`, Confluence MDD: `6.98%`, MDD Reduction: `-85.5%`, VBT Win Rate (excl. BE): `40.91%`.
  - **Lightning + Divergence Triple (`LIGHTNING_TRIPLE`)**: Standalone PF: `0.95`, Confluence PF: `1.29`, Edge Delta: `+35.8%`, Standalone MDD: `39.96%`, Confluence MDD: `7.68%`, MDD Reduction: `-80.8%`, VBT Win Rate (excl. BE): `66.67%`.
  - **Regular Divergence (`REGULAR_DIV`)**: Standalone PF: `1.36`, Confluence PF: `1.36`, Edge Delta: `BASELINE`, Standalone MDD: `25.45%`, Confluence MDD: `25.45%`, MDD Reduction: `BASELINE`, VBT Win Rate (excl. BE): `30.20%`.
  - **Hidden Divergence (`HIDDEN_DIV`)**: Standalone PF: `0.96`, Confluence PF: `1.18`, Edge Delta: `+22.9%`, Standalone MDD: `2.81%`, Confluence MDD: `1.85%`, MDD Reduction: `-34.2%`, VBT Win Rate (excl. BE): `41.67%`.
- **CARD 1 & COMPOSITE SUMMARY FOOTER SYNCHRONIZATION**:
  - **Card 1 (`VectorBT Confluence Benchmark`)**:
    - Sample Badge: `72,000 BARS`
    - Subtitle: `Empirical 72,000-bar VectorBT backtest benchmarks paired side-by-side with our actual live trading performance statistics.`
    - Profit Factor: `1.22 - 1.44` (`+9% to +36% Edge`)
    - Win Rate: `30.2% - 66.7%` (`Asymmetric 1:3 RR`)
    - Max Drawdown: `1.9% - 35.4%` (`-13% to -86% Cut`)
  - **Table Composite Footer**:
    - Benchmark VBT PF: `1.30 Avg`
    - Benchmark VBT Win Rate: `44.3% Avg`
    - Confluence Max Drawdown: `15.5% Avg`
    - Edge Delta: `+19.5% Avg`
    - Composite Max Drawdown Benchmark Gating: `cMaxDD <= 15.5%`

## Version 5.0: Purity of Signal Logics & Complete Noise / News Exclusion Mandate (Effective November 24, 2026)
- **TRADINGVIEW NEWS/EVENT ICONS ARE NOISE, NOT SIGNALS**:
  - TradingView bottom-axis timeline markers (such as the purple circled `⚡` for Dow Jones Newswires news updates, or blue circled `->` for session splits and corporate events) are third-party platform news/event feeds, completely separate from indicator signal logic.
  - They MUST NEVER be treated as signals, triggers, confluence setups, or indicators under any circumstances.
- **STRICT MATHEMATICAL SIGNAL LOGIC ONLY**:
  - Alert generation across all pipelines (TradingView Pine Script, Python BlackBox algorithms, DhanHQ scanners, and Next.js webhook ingestion) must derive strictly and purely from verifiable quantitative mathematical triggers:
    1. Missile (`CanBuy` / `CanSell`)
    2. Scalp (`ScalpBuy` / `ScalpSell`)
    3. Lightning (`CanBuy and ScalpBuy` / `CanSell and ScalpSell`)
    4. Extreme Reversal (`Elongsignal` / `Eshortsignal`)
    5. Divergence (Regular and Hidden RSI/Price Divergence math)
    6. PivotBoss Camarilla touch-point bounds ($H_4/L_4$, CPR)
  - Zero external noise, subjective interpretations, or third-party event icons may ever be incorporated into the signal generation and execution engine.
- **HISTORICAL CORRUPTED NOISE PURGE**:
  - Spurious historical records triggered by noise (such as `NATURALGAS1!` `68e9fe8f-8e81-4872-8e51-dc8216089ecd` created from a Dow Jones Newswires news icon) are permanently purged from Supabase `signals` and all database stores.

## Version 5.0: Invalidation of Intraday Day Types & Standalone Touch-Points for Daily Timeframe (1D) Swing Signals Mandate (Effective November 24, 2026)
- **INTRADAY DAY TYPES ARE INVALID FOR DAILY TIMEFRAME SWING SIGNALS**:
  - Intraday Day Type classifications (`TYPICAL DAY, TRADING RANGE, SIDEWAYS`, `BIG MOVE`, `OUT OF RANGE OUT OF VALUE`, `IN RANGE IN VALUE`, `REJECTION BLUEPRINT`, `FAILED NEW LOW/HIGH`, `STOP RUN`) are designed to profile intraday 15-minute bar development within a single calendar session.
  - On the Daily Timeframe (`1D`), each bar is already an entire 24-hour day session. Therefore, intraday Day Types are **fundamentally invalid** as signal qualification criteria for Daily Timeframe swing trading.
  - Day Types belong strictly to the **Intraday Day Type Watchlist** on the HUB tab (`activeTab === 'DASHBOARD'`) and must NEVER be used to qualify or trigger Daily Timeframe swing trades.

## Version 5.0: Weekly Framework (Weekly CPR, Value Areas & Camarilla) for Daily (1D) Swing Execution Mandate (Effective November 24, 2026)
- **MULTI-TIMEFRAME LEVEL ANCHORING**:
  - **15m Intraday Execution**: Levels (CPR, Value Area, Camarilla) are anchored to the **Daily (1D)** completed bar.
  - **Daily (1D) Swing Execution**: Levels (CPR, Value Area, Camarilla) MUST be anchored to the **Weekly (1W)** completed bar. Intraday daily levels are structurally invalid for daily timeframe swing analysis.
- **ELIGIBILITY OF WEEKLY BOUNDARY INTERACTIONS (▲ / ▼)**:
  - When CPR, Value Areas, and Camarilla levels are formed on **Weekly timeframe candles** (`Weekly CPR` $WP/WTC/WBC$, `Weekly Value Area` $W\text{-}VAH/W\text{-}VAL$, and `Weekly Camarilla` $W\text{-}H_4/W\text{-}L_4, W\text{-}H_3/W\text{-}L_3$):
    - Daily candlestick interactions, bounces, and boundary rejections from these Weekly structural levels (such as the green triangle `▲` on the NATURALGAS daily chart testing Weekly $L_3$ at `286.56` and Weekly $VAL$ at `291.74`) **ARE ELIGIBLE AND CONSIDERABLE** as valid swing trading setups.
    - These boundary interactions represent multi-day institutional support/resistance reactions against the higher-timeframe weekly structural envelope.
- **ALGO ENGINE & PINE SCRIPT WEEKLY PARITY**:
  - Both TradingView Pine Script (`TLCS_Daily_TF_Indicator.pine`) and the BlackBox scanning engine (`algo_engine/run_daily_scanner.py`) must calculate CPR, Value Areas, and Camarilla levels from aggregated **Weekly OHLC candles** for all Daily timeframe swing evaluations.

## Version 5.0: Permanent Removal of Confluence Filter from Swing Trading (Effective November 24, 2026)
- **5 CORE SWING TRADING EXECUTION STRATEGIES & CONFLUENCE EXCLUSION**:
  - Across the INSIGHTS tab (`activeTab === 'INSIGHTS'`) under `🎯 SWING TRADING OPPORTUNITIES` / `⚡ DAILY TF SIGNALS ( '1D' TIME FRAME)`:
    - Confluence (`FIRE` / `⚡ CONFLUENCE`) is permanently removed as a filter category and table row from Swing Trading, keeping strictly the 5 core execution strategies:
      1. Missile (`MISSILE`)
      2. Scalp (`SCALP`)
      3. Lightning (`LIGHTNING`)
      4. Extreme Reversal (`EXT_REV`)
      5. Divergence (`DIV`)
    - Standalone Camarilla/CPR touch signals without a core swing strategy (such as NATURALGAS) are strictly excluded from the swing execution matrix.
    - Confluence signals are retained strictly on the HUB tab for 15-minute intraday execution.
## Version 5.0: Zero-Laptop-Dependency Cloud-Native Architecture & 1D Swing Multi-Day Persistence Mandate (Effective November 24, 2026)
- **100% ZERO-LAPTOP-DEPENDENCY CLOUD-NATIVE ARCHITECTURE**:
  - The entire BlackBox quantitative scanning and signal generation engine is strictly decoupled from the local laptop. Zero background jobs, daemons, or launchd plists (`com.tlcs.nse100scanner.plist`) may run on the user's laptop.
  - The scanning and execution engine runs 100% cloud-natively across:
    1. **Netlify Background & Scheduled Functions** (`TLCS_Website_Deploy/netlify/functions/cron-dhan-scanner.js` & `dhan-scanner-background.js`) running 15-minute intraday scans and position lifecycle management.
    2. **GitHub Actions Cloud Sentinel** (`.github/workflows/dhan_scanner_cloud.yml`) running every 15 minutes during market hours (08:30–23:30 IST) to execute `run_nse100_scanner.py` and trigger `run_daily_scanner.py` at market close (15:30 IST for NSE Equities, 23:30 IST for MCX Commodities).
- **1D TIMEFRAME SIGNALS MULTI-DAY / NEXT-WEEK PERSISTENCE & SWEEPER EXCLUSION**:
  - Across all sweeper pipelines (`TLCS_Website_Deploy/netlify/functions/cron-eod-close.js`, `dhan-scanner-background.js`, `algo_engine/nse100_scanner.py`, `Tv-Alert-Mobile/src/app/api/cron/eod-close/route.ts`):
    - All 1D swing trades and pending limits (`timeframe in ('1D', 'DAILY', 'D')`, `is_swing === true`, or `trigger: 'DTF'`) are strictly exempt from EOD cancellation, deletion, or premature closure.
    - 1D swing signals persist across calendar days and weekends until next week or until authentically invalidated (hitting Stop Loss or Target).
  - On the frontend (`Tv-Alert-Mobile/src/app/page.tsx`, `RemoteURL/page.tsx`, `page.tsx`):
    - 1D swing signals are exempt from intraday session cutoff guards (`sessionFilter === 'TODAY'`), remaining visible under `SWING TRADING OPPORTUNITIES` until invalidated.

## Version 5.0: Universal TradingView Webhook Daily Timeframe (1D DTF) Swing Signal Ingestion & Display Mandate (Effective November 24, 2026)
- **UNIVERSAL TRADINGVIEW WEBHOOK 1D SWING SIGNAL INGESTION & DISPLAY**:
  - Across the entire webhook processing pipeline (`TLCS_Website_Deploy/netlify/functions/process-webhook-background.js`, `Tv-Alert-Mobile/src/app/api/webhook/route.ts`):
    1. **Autonomous Daily Timeframe (1D / DTF) Detection & Normalization**:
       - Any TradingView alert carrying `body.timeframe`, `body.interval`, `body.tf` matching `'1D'`, `'D'`, `'DAILY'`, `'1440'`, or ticker/action triggers containing `'DTF'` or `'SWING'`, is autonomously tagged with `metadata.timeframe = '1D'`, `metadata.interval = '1D'`, `metadata.is_swing = true`, and assigned default strategy `metadata.strategy = 'SWING'` (or `'MISSILE'`).
    2. **After-Hours Swing Trade Exemption From Market Cutoff Guards**:
       - In `Tv-Alert-Mobile/src/app/api/webhook/route.ts`, swing trades with `isSwing1DTrade === true` are strictly exempt from intraday MCX (23:30 IST) and NSE (15:30 IST) session boundaries, guaranteeing midnight bar close swing signals (00:00–00:05 IST) are never rejected or dropped ab-initio.
    3. **Frontend INSIGHTS Tab 1D Swing Trading Opportunities Ingestion**:
       - Across `Tv-Alert-Mobile/src/app/page.tsx`, `RemoteURL/page.tsx`, and `page.tsx`:
         - Under `SWING TRADING OPPORTUNITIES` (`activeTab === 'INSIGHTS'`), `extractDhanScreenerAssets()` and `renderDhanLiveSignalsSection()` ingest authentic webhook 1D swing signals alongside BlackBox limits.
         - Swing signals seamlessly map into canonical execution strategies (`🚀 SWING` / `🚀 MISSILE` / `⚡ CONFLUENCE`), preserving active status across calendar dates until filled or closed.
    4. **Historical Database Parity**:
       - Existing Supabase `signals` records for `CRUDEOIL1!` (`30a954c8-614f-4ada-a298-e98da3842369`) and `NATURALGAS1!` (`68e9fe8f-8e81-4872-8e51-dc8216089ecd`) are backfilled with canonical `timeframe: '1D'`, `is_swing: true`, and `strategy: 'MISSILE'`.

## Version 5.0: Automated Real-Time 1D Timeframe Swing Signal Trigger at Market Close Mandate (Effective November 23, 2026)
- **AUTONOMOUS 1D SWING SIGNAL TRIGGER AT MARKET CLOSE**:
  - Across the quantitative BlackBox signal engines (`algo_engine/nse100_scanner.py`, `algo_engine/run_daily_scanner.py`, `algo_engine/engine_daemon.py`):
    1. **NSE Equities & Indices Market Close Trigger (15:30 IST)**:
       - Every trading day (Monday through Friday, excluding official exchange holidays) at exactly 15:30 IST (`mins >= 930`), upon completion of the cash market session, the engine autonomously executes `DailyBlackboxScanner(market='nse').scan_all()` across all NIFTY Indices and Top 100 NSE Equities.
       - Daily OHLC candles from DhanHQ are evaluated against canonical `StrategyEngine` (Missile, Scalp, Lightning, Extreme Reversal, and Divergence).
       - Qualifying signals (such as AXISBANK and ADANIPORTS Long Missile) are synchronized into Supabase `shadow_signals` with `status: 'ACTIVE LIMIT'` and `timeframe: '1D'` in JSONB `metadata`, and dispatched to Telegram.
    2. **MCX Commodities Market Close Trigger (23:30 IST)**:
       - Every trading day at exactly 23:30 IST (`mins >= 1410`), upon completion of the commodity session, the engine autonomously executes `DailyBlackboxScanner(market='mcx').scan_all()` across approved MCX commodities and syncs authentic 1D limit orders to Supabase.
    3. **Multi-Day Swing Order Retention & Intraday Sweeper Exclusion**:
       - In `exit_all_live_trades_at_market_close()`, all signals with `timeframe in ('1D', 'DAILY', 'D')` are strictly excluded from market close sweeps. Multi-day swing limits and active live swing trades persist indefinitely across calendar sessions until filled or closed by TP/SL.
    4. **Dual Runner Mode (Daemon & Background Scheduler)**:
       - `run_daily_scanner.py` supports both single on-demand scans and continuous background service via `--daemon`. In `NSE100Scanner.run_scan_cycle()`, the 15:30 IST and 23:30 IST market close triggers execute autonomously with day-level deduplication (`_last_nse_daily_scan_date` and `_last_mcx_daily_scan_date`).

## Version 5.0: VectorBT Comparative Analysis Breakeven Trades Exclusion and Actual Drawdown Metric Mandate (Effective November 22, 2026)
- **BREAKEVEN TRADES EXCLUSION FROM VECTORBT SYSTEM PERFORMANCE**:
  - Across `confluenceBenchmarkStats` in `Tv-Alert-Mobile/src/app/page.tsx`, `page.tsx`, and `RemoteURL/page.tsx` under the INSIGHTS tab (`activeTab === 'INSIGHTS'`):
    - All breakeven trades (`resolveOutcome(s) === 'BREAKEVEN'`) are strictly excluded from actual system performance calculations (`actual pf`, `actual win rate`, `net return`, `expectancy`, and `total trades` count divisor).
    - Win rate is strictly calculated as $\frac{\text{Wins}}{\text{Wins} + \text{Losses}} \times 100$, preventing dilution from breakeven trades.
    - Total evaluated trades are strictly defined as $\text{Wins} + \text{Losses}$.
    - Breakeven trade counts (`beCount`) are preserved and displayed transparently in subtitles and table rows (e.g., `3W / 1L / 0BE` or `3W / 1L (1 BE)`).
    - **Strict Scope Isolation Mandate**: Breakeven exclusion is strictly isolated to the VectorBT comparative analysis on the INSIGHTS tab and is strictly forbidden from being applied or considered at any other locations or metrics across the application.
- **ACTUAL DRAWDOWN METRIC INTEGRATION**:
  - In Card 2 (`⚡ OUR ACTUAL SYSTEM PERFORMANCE`), the grid layout is upgraded to 4 symmetrical metrics:
    1. **Actual PF**: `profitFactorText` with benchmark beating badge.
    2. **Actual Win Rate**: Win % with $W/L/BE$ breakdown.
    3. **Actual Drawdown**: Peak-to-valley drawdown percentage of evaluated trades alongside benchmark comparison (`▲ BEATING BENCHMARK` / `PEAK-TO-VALLEY`).
    4. **Net Return**: Total net return percentage with per-trade expectancy subtitle.

## Version 5.0: Stop Generation of Unverified/Other Signals Ab-Initio & 6 Core Swing Strategies Mandate (Effective November 22, 2026)
- **UNVERIFIED / OTHER SIGNALS AB-INITIO BLACKBOX SUPPRESSION**:
  - Across the entire BlackBox quantitative signal engine (`algo_engine/feeds/feed_manager.py`, `algo_engine/shadow_pipeline.py`, `algo_engine/run_daily_scanner.py`, `algo_engine/nse100_scanner.py`, `algo_engine/engine_daemon.py`):
    - Any asset not categorized within the 7 canonical institutional markets (`NIFTY`, `STOCKS`, `MCX`, `NYMEX`, `CRYPTO`, `FOREX`, `WORLD`), or flagged as `OTHER` / `UNKNOWN`, is strictly suppressed ab-initio before evaluating strategies or creating shadow orders.
    - Zero unverified or orphan signals may ever be generated, dispatched, or logged to Supabase.
- **6 CORE SWING TRADING EXECUTION STRATEGIES & VCPR / REJ / CONT EXCLUSION**:
  - Across the INSIGHTS tab (`activeTab === 'INSIGHTS'`) under `🎯 SWING TRADING OPPORTUNITIES` / `⚡ DAILY TF SIGNALS ( '1D' TIME FRAME)`:
    - Rejections (`REJ`) and Continuations (`CONT`) are removed from Swing Live Signals, keeping strictly the 6 core execution strategies:
      1. Confluence (`FIRE`)
      2. Lightning (`LIGHTNING`)
      3. Extreme Reversal (`EXT_REV`)
      4. Missile (`MISSILE`)
      5. Scalp (`SCALP`)
      6. Divergence (`DIV`)
    - Virgin CPR (`VCPR`) touches, magnets, and scanner outputs are completely halted ab-initio in `run_daily_scanner.py`.
- **OTHER LIVE SIGNALS ROW PERMANENT REMOVAL**:
  - Across `renderDhanLiveSignalsSection()` in `Tv-Alert-Mobile/src/app/page.tsx`, `page.tsx`, and `RemoteURL/page.tsx`:
    - The `Other Live Signals` fallback table row and its underlying `unmatchedAssets` precomputation have been permanently excised from the Live Signals matrix across all views and tabs.

## Version 5.0: Virgin CPR Suffix Removal & Clean Uniform Screener Aesthetics (Effective November 22, 2026)
- **VIRGIN CPR SUFFIX REMOVAL**:
  - Across the HUB tab (`activeTab === 'DASHBOARD'`) and screener displays in `Tv-Alert-Mobile/src/app/page.tsx`, `page.tsx`, and `RemoteURL/page.tsx`:
    - The redundant pink `VCPR` badge suffix (`<span ...>VCPR</span>`) adjacent to symbol names in the Virgin CPR filter row has been permanently removed, maintaining clean symbol name presentation.
- **ZERO-FLASHING CLEAN UNIFORM SCREENER PILL AESTHETICS MANDATE**:
  - Across daily screener signals, watchlist candidate rows, and the 7-day matrix:
    - All flashing, pulsating, glowing halos, and metallic sweep animations have been completely removed per direct user instruction.
    - Symbol pills strictly adhere to clean, uniform, theme-matched styles (`bg-emerald-100 dark:bg-emerald-950/80 text-emerald-800 dark:text-emerald-300 border border-emerald-300/80 dark:border-emerald-700/80` for Bullish; `bg-rose-100 dark:bg-rose-950/80 text-rose-800 dark:text-rose-300 border border-rose-300/80 dark:border-rose-700/80` for Bearish) with crisp directional triangles (`▲` and `▼`), zero outer shadow clutter, and optimal mobile readability.

## Version 5.0: Swing Trading Opportunities & Daily TF Signals Header Standardization & VCPR Touch Tab Removal (Effective November 22, 2026)
- **SWING TRADING OPPORTUNITIES & DAILY TF SIGNALS HEADER & FILTER MANDATE**:
  - Across the INSIGHTS tab (`activeTab === 'INSIGHTS'`) in `Tv-Alert-Mobile/src/app/page.tsx`, `page.tsx`, and `RemoteURL/page.tsx`:
    1. **Tab Title Standardization**: Main tab title is officially designated **`Swing Trading Opportunities`** (rendered uppercase `🎯 SWING TRADING OPPORTUNITIES`).
    2. **Section Header Standardization**: Live Signals matrix card title is officially designated **`Daily TF Signals ( '1D' Time Frame)`** (rendered uppercase `⚡ DAILY TF SIGNALS ( '1D' TIME FRAME)`).
    3. **VCPR Touch Tab Removal**: The `⚡ VCPR TOUCH` tab button is strictly excluded from `liveFilterOptions` and matrix view categories (`liveMatrixCategories`), focusing filter tabs exclusively on core execution strategies (`CONFLUENCE`, `LIGHTNING`, `EXT REV`, `MISSILE`, `SCALP`, `DIVERGENCE`, `REJECTIONS`, `CONTINUATIONS`).

## Version 5.0: Daily Timeframe (1D Swing) BlackBox Live Signals, Nil-Signal Gating & Screener Header Standardization Mandate (Effective November 21, 2026)
- **DAILY TIMEFRAME (1D SWING) BLACKBOX EXECUTION ENGINE**:
  - Across `algo_engine/feeds/dhan_feed.py`, `algo_engine/shadow_pipeline.py`, `algo_engine/run_daily_scanner.py`, and `Tv-Alert-Mobile/src/app/page.tsx`:
    1. **Authentic 1D Swing Execution Signals**: `run_daily_scanner.py` autonomous daily scanner scans all approved universe markets (NIFTY Indices, NSE Top 100 Equities, and MCX Commodities) using DhanHQ daily historical candles and canonical `StrategyEngine` (Missile, Scalp, Lightning, Extreme Reversal, Divergence, Virgin CPR), with $H_4/L_4$ touch-point qualification strictly omitted for the Daily (1D) timeframe.
    2. **Supabase Shadow Pipeline Parity**: Ingests 1D signals into Supabase `shadow_signals` with `status: 'ACTIVE LIMIT'` and `timeframe: '1D'` in JSONB `metadata`, eliminating schema errors and ensuring zero-phantom execution fidelity.
    3. **Session-Resilient Swing Order Retention**: In `extractDhanScreenerAssets()`, active 1D swing limits and live trades (`tradeLifecycle === 'ACTIVE LIMIT' | 'LIVE'`) are strictly preserved across session transitions (`sessionFilter === 'TODAY'`), guaranteeing ongoing orders are never dropped due to calendar boundaries or non-trading sessions.
    4. **Nil-Signal Clean Hiding**: When `liveSignalsStats.total === 0` on the INSIGHTS tab, `renderDhanLiveSignalsSection()` and `renderDhanUnifiedBiasScreener()` return `null`, keeping the card completely collapsed and hidden until authentic signals qualify.
- **SCREENER 7-DAY MATRIX INTRADAY TRADE SIGNALS HEADER STANDARDIZATION**:
  - In `renderDhanUnifiedBiasScreener()` across `Tv-Alert-Mobile/src/app/page.tsx`, `page.tsx`, and `RemoteURL/page.tsx`:
    - Sticky banner `TLCS SIGNALS` in the 7-Day Matrix is officially renamed to **`TLCS INTRADAY TRADE SIGNALS`**, clearly demarcating 15m intraday execution signals from 1D swing signals on the INSIGHTS tab.

## Version 5.0: INSIGHTS Daily Timeframe Live Signals & Redundant Watchlist Removal Mandate (Effective November 20, 2026)
- **INSIGHTS TAB DEDICATED DAILY TIMEFRAME LIVE SIGNALS MANDATE**:
  - Across the INSIGHTS tab (`activeTab === 'INSIGHTS'`) in `Tv-Alert-Mobile/src/app/page.tsx`, `page.tsx`, and `RemoteURL/page.tsx`:
    1. **Dedicated Daily Swing Live Signals Engine**: The Live Signals matrix on INSIGHTS is dedicated exclusively to **Daily Timeframe execution signals** (`🚨 DAILY TF SIGNALS ( '1D' TIME FRAME)`) under the tab header **`SWING TRADING OPPORTUNITIES`**. Sub-header explicitly renders `ACTIVE 1D LIMIT ORDERS & DAILY SWING EXECUTION SIGNALS`. Filter bar presents execution strategies (Confluence, Missile, Scalp, Lightning, Ext Rev, Divergence, Rejections, Continuations) with the VCPR Touch tab removed.
    2. **Redundant Watchlist Removal from INSIGHTS**: `renderDhanWatchlistSection()` is completely decoupled and removed from `renderDhanUnifiedBiasScreener()` on the INSIGHTS tab, permanently eliminating duplicate watchlist tables and mobile viewport scroll friction. The canonical Day Type Watchlist is housed exclusively in its dedicated section on the HUB tab.
    3. **Timeframe-Agnostic BlackBox Engine Extensibility**: Signal evaluation logic across `algo_engine/` and `dhan-scanner-background.js` executes identically on Daily OHLC candles as on 15m intraday candles, generating authentic Daily Lightning, Extreme Reversal, Divergence (Regular & Hidden), and Missile/Scalp signals without requiring new Pine Script indicator code.
- **SYSTEM-WIDE VERSION 5.0 SUCCESSOR DECLARATION**:
  - The application version is officially designated **Version 5.0 (`v5.0`)** across `Tv-Alert-Mobile/package.json` (`"version": "5.0.0"`), terminal headers (`TLCS TERMINAL v5.0`), verification daemons (`Active Daemon v5.0`), and legal footers (`Store Ready v5.0`).
  - Zero unilateral modifications may be made to Pine Script indicators, BlackBox entry triggers, or trade management rules.

## Version 4.0: Universal Live Signals & Day Type Watchlist Architecture, Ungated Strategies & Zero-Collision Mandate (Effective November 19, 2026)
- **HUB TAB BIFURCATED LIVE SIGNALS & DEDICATED WATCHLIST ARCHITECTURE MANDATE**:
  - Across the HUB tab (`activeTab === 'DASHBOARD'`) in `Tv-Alert-Mobile/src/app/page.tsx`, `page.tsx`, and `RemoteURL/page.tsx`:
    1. **Bifurcated 2-Tier Section Separation**: The Daily Signal Matrix is strictly divided into two distinct sections:
       - **Section 1: Live Signals Matrix (`🚨 LIVE SIGNALS`)**: Dedicated exclusively to real-time execution signals (`CONFLUENCE`, `DIVERGENCE`, `LIGHTNING`, `EXTREME REVERSAL`, `MISSILE`, `SCALP`). All non-execution day-types are strictly excluded.
       - **Section 2: Dedicated Watchlist Section Below It (`📋 DAY TYPE WATCHLIST`)**: Dedicated exclusively to qualifying day-type market structure candidates (`REJECTED BULLISH`, `REJECTED BEARISH`, `REJECTION BLUEPRINT`, `BULLISH CONTINUATION`, `BEARISH CONTINUATION`, `INSIDE DAY CPR`, `NCPR`, `VCPR`, `ABSORPTION`, `FAILED NEW LOW/HIGH`, `OUTSIDE DAY`, `STOP RUN`, `ACCUMULATION`).
    2. **Master View Switcher Bar**: Positioned directly above the matrices, providing instantaneous 3-way toggle filtering: `🌐 ALL SECTIONS` (both sections stacked), `🚨 LIVE SIGNALS` (isolated live trade signals), and `📋 WATCHLIST` (isolated watchlist candidates).
    3. **Separate Dedicated Filter Tab Buttons**: Both sections feature independent, collapsible multi-pill filter switchers with real-time asset counts and dynamic fallback to `ALL` when empty.
    4. **Accurate Watchlist Badging**: Non-execution day-types in the Watchlist section explicitly render `🛡️ REJECTION WATCHLIST` and `🚀 CONTINUATION WATCHLIST` (eliminating confusing "LIVE SIGNAL" badges on market structure watchlists).
- **UNIVERSAL LIVE SIGNALS & DAY TYPE WATCHLIST ARCHITECTURE MANDATE**:
  - Across the INSIGHTS tab (`activeTab === 'INSIGHTS'`) in `Tv-Alert-Mobile/src/app/page.tsx`, root `page.tsx`, and `RemoteURL/page.tsx`:
    1. **Universal Strategy Ingestion for Live Signals**: `renderDhanLiveSignalsSection()` is bound to `liveSignalsAssets` via `extractDhanScreenerAssets('ALL_LIVE', ..., liveActionOnly=true, watchlistOnly=false)`, capturing all active limit orders (`tradeLifecycle === 'ACTIVE LIMIT'`) and live execution trades (`tradeLifecycle === 'LIVE'`) across ALL strategy types (`MISSILE`, `SCALP`, `LIGHTNING`, `EXTREME REVERSAL`, `DIVERGENCE`, `HIDDEN DIVERGENCE`, `CONFLUENCE / FIRE_ALERT`, `VIRGIN CPR`, `REJECTION`, `CONTINUATION`, `BOUNCE`).
    2. **Comprehensive Real-Time Day Type Watchlist**: `renderDhanWatchlistSection()` is bound to `watchlistAssets` via `extractDhanScreenerAssets(setup.id, ..., liveActionOnly=false, watchlistOnly=false)`, dynamically displaying all qualifying day-type candidates and 2-day pivot relationships (`INSIDE`, `OOR`, `BIG_MOVE`, `NCPR`, `NVA`, `REJ`, `CONT`, `VCPR_MAGNET`) on a real-time basis without dropping signals due to trade execution statuses.
    3. **3-Tier LOGS Design Standard**: Both sections implement the exact 3-tier filter rhythm established in the LOGS tab's Trade Filters:
       - Tier 1: Horizontal scrollable status & setup selector pills (`ALL`, `ACTIVE LIMITS`, `LIVE TRADES`, `LIGHTNING`, `EXT REV`, `MISSILE`, `SCALP`, `DIVERGENCE`, `BIG MOVE`, etc.) with real-time asset counts and a right-aligned `TOTAL: X` badge.
       - Tier 2: Horizontal scrollable 8-market category chips (`ALL`, `NIFTY`, `STOCKS`, `MCX`, `NYMEX`, `CRYPTO`, `FOREX`, `WORLD`) with live category asset counts.
       - Tier 3: Directional bias (`ALL`, `BULL`, `BEAR`) and session timing toggles (`ALL`, `REG`, `EXT` / `TODAY`, `ALL SESSIONS`).
       - Header Summary: 1-row compact KPI strip showing total assets, active count, wins/losses, and average move.
    4. **3-Column Intuitive Zero-Collision Layout**: Tables adhere to the balanced 3-column layout (`SYMBOL & TIME` [w-[34%] sm:w-[32%]] | `SETUP & STATUS` [w-[42%] sm:w-[44%]] | `RETURN (%)` [w-[24%] text-right]) with inner `min-w-0 max-w-full overflow-hidden truncate` wrappers, permanently eliminating text overlap and cell collision across mobile viewports.
- **EXTREME REVERSAL & LIGHTNING UNGATING MANDATE**:
  - Across Pine Script indicators (`TLCS v3.0 / v4.0`), Python BlackBox (`algo_engine/strategies.py`), and background scanners:
    1. **Lightning Signals**: Initiated purely on native Missile + Scalp confluence (`CanBuy and ScalpBuy` / `CanSell and ScalpSell`), completely exempt from `dayAllowed` restrictions, Long/Short directional biases, and $H_4/L_4$ limit touch-point gating.
    2. **Extreme Reversal Signals**: Initiated purely on Bollinger Band extreme exhaustion (`Elongsignal` / `Eshortsignal`), completely exempt from `dayAllowed` restrictions, Long/Short directional biases, and $H_4/L_4$ limit touch-point gating.
- **ZERO TRUNCATION & PILL GEOMETRY MANDATE (ANALYTICS TEARSHEET)**:
  - Across all 22 metric pills in the Analytics Tearsheet card (`Tv-Alert-Mobile/src/app/page.tsx`):
    1. **Fluid Vertical Wrapping**: Rigid `whitespace-nowrap` and `overflow-hidden` constraints are strictly prohibited on multi-word labels. Metric labels must carry `break-words leading-tight tracking-tight` allowing natural 2-line wrapping.
    2. **Elevated Pill Container**: Pill containers must maintain `min-h-[54px] sm:min-h-[58px] p-2 sm:p-2.5 rounded-xl` to accommodate dynamic mobile font elevation rules (`11.5px` baseline) without vertical clipping.
    3. **Streamlined Formatting**: Streak counts and date spans render with concise formatting (`X Cons.`, `X Wins/Losses`) to prevent text overflow across mobile viewports (320px to 4K).
- **SYSTEM-WIDE VERSION 4.0 SUCCESSOR DECLARATION**:
  - The application version is officially designated **Version 4.0 (`v4.0`)** across `Tv-Alert-Mobile/package.json` (`"version": "4.0.0"`), terminal headers (`TLCS TERMINAL v4.0`), verification daemons (`Active Daemon v4.0`), and legal footers (`Store Ready v4.0`).
  - Zero unilateral modifications may be made to Pine Script indicators, BlackBox entry triggers, or trade management rules.

## Version 3.0: Stocks With Action Universal 7-Market Expansion Mandate (Effective November 15, 2026)
- **STOCKS WITH ACTION UNIVERSAL 7-MARKET EXPANSION MANDATE**:
  - Across all 9 institutional setup screener sections (`Outside Range & Value`, `Inside CPR`, `Breakouts / NCPR`, `Narrow Value / NVA`, `Virgin CPR`, `Divergence`, `Rejections`, `Continuations`, `Hi-Pro Alert`) in `renderDhanUnifiedBiasScreener` within `Tv-Alert-Mobile/src/app/page.tsx`:
    1. **Universal 7-Market Category Coverage**: Asset filtering and extraction strictly support all 7 canonical market types via `ScreenerMarketCategory` (`'ALL' | 'NIFTY' | 'STOCKS' | 'MCX' | 'NYMEX' | 'CRYPTO' | 'FOREX' | 'WORLD'`).
    2. **Uniform Market Chip Navigation**: Every setup card provides a standardized horizontal scrollable market selector chip set (`ALL`, `NIFTY`, `STOCKS`, `MCX`, `NYMEX`, `CRYPTO`, `FOREX`, `WORLD`) with live category asset counts.
    3. **Standardized Market Badging**: Table row symbol headers dynamically display high-contrast, theme-matched market badges (`MCX` Amber, `NYMEX` Yellow, `NIFTY`/`GIFT` Purple, `CRYPTO` Cyan, `FOREX` Emerald, `WORLD` Rose, `NSE` Slate).
    4. **Dual Engine Source Fidelity**: TradingView Webhook (`TV`) mode extracts real-time signals universally across all 7 markets, while DhanHQ BlackBox (`SHADOW`) mode scans Indian equities, indices, and commodity futures with zero phantom fabrication.
    5. **Trade Signal Exact Chart Candle Timestamping, Exit Time, Hold Duration & Flashy Lifecycle Tags**: Table row session pills, metadata sub-rows, and modal detail popovers explicitly display formatted IST (and UTC) entry timestamps (`timeIST`, `dateIST`, `fullTimeIST`, `timeUTC`), exit timestamps (`exitTimeIST`, `exitDateIST`, `fullExitTimeIST`), hold duration / time spent (`timeSpentStr`), and flashy real-time trade lifecycle badges (`⏳ ACTIVE LIMIT` pulsing amber with ping dot, `⚡ LIVE` pulsing emerald with ping dot, and `🔒 CLOSED` outcome-coded with WIN/LOSS tags), enabling instant chart candle correlation and lifecycle visibility.
    6. **Strict Outcome-Consistent Move & Return (%) Mandate (Zero Negative Win Rule)**: In the screener table and modal popovers, a trade's return / move percentage (`dayMovePct`) MUST strictly align with the trade's outcome. A winning trade (`outcome === 'WIN'`) MUST ALWAYS display a positive percentage (`+X.XX%`) styled in emerald green (`bg-emerald-500/15 text-emerald-800 border-emerald-500/35`) and is strictly forbidden from ever being denoted with a minus sign or styled in rose/red. Short trades take directional sign into account (`(entryP - exitP) / entryP * 100` or `exact_pct`), guaranteeing 100% mathematical consistency.

## Version 3.0: Markets Tab Metric Typography & Institutional Numeric Scale Synchronization (Effective November 15, 2026)
- **MARKETS TAB KPI NUMERIC SCALE SYNCHRONIZATION MANDATE**:
  - Across all 10 statistic metric cards in **Today's Signal Performance** and all 10 cards across each **Market-Wise Section** (NIFTY, STOCKS, MCX, NYMEX, CRYPTO, FOREX, WORLD) in `Tv-Alert-Mobile/src/app/page.tsx`:
    1. **Institutional Sans-Serif Typography**: Monospace (`font-mono`) on metric pill values is replaced with proportional `font-black` (font-weight: 900) tabular digits (`tnum 1`, `zero 1`). Numbers render with full, rounded glyphs, matching the boldness and clarity of `This Week's Signal Performance` table numbers.
    2. **Elevated Responsive Numeric Sizing**: `.metric-pill-val` in `globals.css` scales progressively across viewports without clipping or text collision:
       - Base viewports (<360px): `13px !important;` (elevated from `11px`)
       - Viewports >= 360px: `13.5px !important;` (elevated from `11.5px`)
       - Viewports >= 400px: `14.5px !important;` (elevated from `12.5px`)
       - Viewports >= 640px (tablet): `15.5px !important;` (elevated from `14px`)
       - Viewports >= 768px (desktop): `16.5px !important;` (elevated from `15px`)
    3. **Accessibility Scale Support**: Inherits `html[data-font-size="large"]` (`15.5px`) and `html[data-font-size="xl"]` (`17px`).
    4. **Individual Trade Outcomes Parity**: Standardized rows to `text-xs sm:text-[13px] font-bold` with `font-black` outcomes, R:R, and exact percentage returns.

## Version 3.0: Symmetrical DMI Directional Momentum Gating for Divergences (Regular D & Hidden H) & Confirmed Exit Mandate (Effective November 14, 2026)
- **SYMMETRICAL DMI DIRECTIONAL MOMENTUM GATING MANDATE**:
  - Across Master Pine Script indicators (`TLCS v3.0`), Python BlackBox (`StrategyEngine`), and autonomous DhanHQ background scanner (`dhan-scanner-background.js`):
    1. **Bullish Regular Divergence (`D`) and Bullish Hidden Divergence (`H`)**: Initiating new long trade signals is STRICTLY PROHIBITED when **`minus > plus`** ($DI^- > DI^+$). Long divergence setups during bearish directional momentum dominance are completely suppressed.
    2. **Bearish Regular Divergence (`D`) and Bearish Hidden Divergence (`H`)**: Initiating new short trade signals is STRICTLY PROHIBITED when **`plus > minus`** ($DI^+ > DI^-$). Short divergence setups during bullish directional momentum dominance are completely suppressed.
    3. **Gating Parity**: Applied identically on both confirmation candle qualification (`confirmedRegBull`, `confirmedRegBear`, `confirmedHiddenBull`, `confirmedHiddenBear`) and final trigger gating (`DivergenceBuy`, `DivergenceSell`, `HiddenDivBuy`, `HiddenDivSell`).
- **CONFIRMED-ONLY DIVERGENCE EXIT MANDATE**:
  - Live trades MUST NEVER exit prematurely on unconfirmed Bar 0 divergences.
  - Divergence exits (`evaluateTradeProgress` in Pine Script and `TradeManager.update` in Python BlackBox) are strictly gated to confirmed divergences requiring 1-bar prior divergence (`[1]`) AND subsequent directional confirmation candle close (`(close > open and close > close[1])` for bullish, `(close < open and close < close[1])` for bearish).
- **CANONICAL MASTER INDICATOR VERSION 4.0 CHECKSUM PARITY**:
  - All source files (`TV Indicator/TLCS_Live_Pivot_Alerts.pine`, `TV_Indicator_Full_Code.txt`, `user_code.pine`, `TLCS_Live_Pivot_Alerts.pine`) deploy `TLCS PivotBoss Indicator v4.0` (@version=6) with shorttitle `TLCS v4.0` and maintain 100% byte-for-byte SHA256 checksum parity (`8ccbdf075db9651f0e7dea8d97759ce2b37850ffba31193ddb12e60feaeafa8e`).

## Version 3.0: BlackBox Divergence Precision, Minimum Swing Separation & Extreme Invalidation Mandate (Effective November 15, 2026)
- **BLACKBOX DIVERGENCE PRECISION & ZERO-PHANTOM MANDATE**:
  - Across Python BlackBox engine (`algo_engine/pivots.py`, `RemoteURL/algo_engine/pivots.py`) and autonomous DhanHQ background scanner (`TLCS_Website_Deploy/netlify/functions/dhan-scanner-background.js`):
    1. **Minimum 2-Bar Swing Separation**: Divergence comparisons strictly require at least 2 intervening candles ($i - j \ge 2$) between pivots. Consecutive-bar phantom divergences on adjacent candles are strictly prohibited.
    2. **Prior Swing Pivot Qualification**: In `checkDivergences()`, anchor candle $j$ must qualify as a genuine structural swing pivot ($low \le low[j-1]$ and $low \le low[j+1]$ for bullish swing lows; $high \ge high[j-1]$ and $high \ge high[j+1]$ for bearish swing highs).
    3. **Structural Extreme Invalidation**: If price breaches the divergence bar's extreme before confirmation (low or close drops below divergence low for Long; high or close rises above divergence high for Short), the setup is immediately and permanently invalidated.
    4. **Directional Confirmation Window (Bars 1 to 5)**: Requires subsequent directional candle close (`close > open and close > close[1]` for Long; `close < open and close < close[1]` for Short) occurring strictly within 1 to 5 bars of the divergence pivot.
    5. **Symmetrical DMI Directional Momentum Gating**: Long divergence setups are strictly suppressed when $DI^- > DI^+$; Short divergence setups are strictly suppressed when $DI^+ > DI^-$.
    6. **Dual Price & Oscillator Trendline Slope Validation**: Theoretical slope barriers must remain unbreached by both price and oscillator across all intervening bars.

## Version 3.0: Dual Price & Oscillator Line Validation, Confirmed-Only On-Chart Plotting & Screener 4-Column Balanced Layout Mandate (Effective November 15, 2026)
- **DUAL PRICE & OSCILLATOR LINE VALIDATION MANDATE**:
  - In `zigzag.divergence()` across Master Pine Script indicators (`TLCS v3.0`), divergence qualification is strictly bound to both price and oscillator trendlines:
    ```pine
    if priceAtBar * dir > priceTheoPrice * dir or oscillatorAtBar * dir > oscTheoPrice * dir
        validDivergence := false
        break
    ```
  - A divergence setup is completely invalidated if either price OR the oscillator breaches its theoretical slope line between pivot points.
- **CONFIRMED-ONLY ON-CHART PLOTTING & ZERO BAR 0 PHANTOM LABELS MANDATE**:
  - Unconfirmed Bar 0 `label.new` and premature `alert()` inside `zigzag.divergence()` are suppressed (`label pLabel = na`).
  - Visual on-chart `D` (Regular Divergence) and `H` (Hidden Divergence) labels are strictly plotted on the **subsequent directional confirmation candle close** via active `plotshape(DivergenceBuy, ...)`, `plotshape(DivergenceSell, ...)`, `plotshape(HiddenDivBuy, ...)`, and `plotshape(HiddenDivSell, ...)`.
  - Guarantees 100% candle timestamp synchronization between on-chart labels, webhook execution alerts, and mobile terminal screener entries.
- **SCREENER 3-COLUMN INTUITIVE ZERO-OVERLAP RESPONSIVE TERMINAL LAYOUT MANDATE**:
  - In `renderDhanUnifiedBiasScreener` (`Tv-Alert-Mobile/src/app/page.tsx`), the screener table is strictly standardized to a clean, non-cluttered 3-column layout (`SYMBOL & TIME` [w-[40%] sm:w-[35%]] | `SETUP & STATUS` [w-[34%] sm:w-[37%]] | `RETURN (%)` [w-[26%] sm:w-[28%], text-right]):
    1. **Elimination of Horizontal Scrolling & Sticky Cell Collapse**: Table fits 100% naturally across mobile viewports (320px to 4K) without horizontal scroll friction. Bypasses `.table-scroll-container` and `table-is-scrolled`, permanently preventing the 48px sticky column collapse and text collision bug.
    2. **Uniform 2-Tier High-Density Rhythm**:
       - Col 1: Symbol + Market Badge (`CRYPTO`/`MCX`/`NYMEX`/`NIFTY`/`NSE`) | Setup Badge (`🎯 REGULAR`/`🔍 HIDDEN`/`⚡ TOUCH`/`🔥 FIRE`) • Entry IST (`19:00 IST`)
       - Col 2: Directional Bias Badge (`▲ BULL REGULAR` / `▼ BEAR HIDDEN`) | Lifecycle Status Pill (`⚡ LIVE`, `⏳ LIMIT`, `🔒 WIN`, `🔒 LOSS`)
       - Col 3: Outcome-consistent return % (`+X.XX%` green, `-X.XX%` red) | Points move (`+804.55 pts`, `-0.00 pts`)
    3. **Zero Duplicate Text & Zero Overlap**: Deep granular timestamps, exit times, hold duration, session dates, and institutional playbooks are cleanly decoupled into the floating detail modal popover on row tap (`setSelectedDhanOorAsset`).

## Version 3.0: Final Production Freeze & Version 4.0 Mandate (Effective November 15, 2026)
- **VERSION 3.0 FINAL PRODUCTION FREEZE DECLARATION**:
  - Application Version v3.0 is officially declared **frozen, finalized, and locked** as of November 15, 2026 (22:30 IST).
  - Zero unilateral changes may be made to v3.0 code, Pine Script indicators, BlackBox algorithms, database schemas, API endpoints, or mobile layout structures.
  - Complete production snapshot backup is preserved in `Backups/TLCS_v3.0_Final_Production_Freeze_20261115_222500/` and `Project Backup/`.
- **VERSION 4.0 SUCCESSOR STANDARD**:
  - ALL subsequent updates, enhancements, bug fixes, UI revisions, and algorithmic extensions are strictly classified and versioned as **Version 4.0 (`v4.0`)**.
  - No new work shall be committed under the v3.0 designation.

## Version 3.0: Zero Text Collision, Full Visibility & Truncation Elimination Standard (Effective November 14, 2026)
- **ZERO TRUNCATION & ZERO TEXT COLLISION MANDATE**: Across all cards, metrics containers, badges, and status pills in the TLCS Mobile Terminal (`Tv-Alert-Mobile/src/app/page.tsx`):
  - No text may flow into or overlap adjacent text fields or badge boundaries.
  - Subtext and sentiment badges (e.g. F&O Buildups: `Price ▲ • OI ▲`, `[ BULLISH ]`, `[ PROFIT BOOKING ]`, `[ SHORT COVERING ]`) must never be constrained side-by-side with rigid `whitespace-nowrap` inside narrow multi-column cards.
  - In F&O Stock Buildups (`HubFnoBuildups`), dynamics (`tab.sub`) and market sentiment badges (`tab.sentiment`) are structured with dedicated vertical tiering or responsive wrapping, guaranteeing 100% visibility without right-edge clipping or text touching.
  - Under dynamic accessibility font elevation rules in `globals.css` (where micro-fonts scale up on mobile viewports), card layouts must maintain sufficient inner width and vertical flex wrapping so that all labels, counts, metrics, and badges render fully visible and unclipped across all viewports from 320px mobile to 4K desktop.

## Version 3.0: Universal Static Pinned Symbol Table Headers & Zero-Blur Floating Popover Standard (Effective November 14, 2026)
- **UNIVERSAL STATIC PINNED SYMBOL HEADER MANDATE**: Across all mobile terminal tables in `Tv-Alert-Mobile/src/app/page.tsx` (Option Chain, Screener Matrix, Live Signals, Virtual Paper Portfolio, Insights, Analytics):
  - Row header first columns (`tbody td:first-child`, `tfoot td:first-child`, `thead tr th:first-child`) remain permanently pinned at `left: 0` (`position: sticky; left: 0; z-index: 25`).
  - **Zero Blur Default**: Passive background blur and opacity degradation on symbol text are strictly disabled. Asset symbols, tickers, and names remain 100% sharp, readable, and crisp at all times during horizontal data panning.
  - **Floating Detail Popover Architecture**: Detailed metric exploration is decoupled into zero-blur elevated floating popovers (`z-index: 50`) triggered on row tap/click, preventing horizontal table clutter.
  - Table top headers (`thead tr th:not(:first-child)`) remain firmly pinned at `top: 0` (`position: sticky; top: 0; z-index: 30`) with solid theme-matched backgrounds.

## Version 3.0: Option Chain & F&O Buildups Authentic Market Close Day Synchronization Standard (Effective November 14, 2026)
- **AUTHENTIC MARKET CLOSE SNAPSHOT DATE MANDATE**:
  - When markets are closed (weekends, holidays, or outside market hours), the Option Chain EOD badge MUST NEVER display client device local date/time (e.g. `14 Nov, 12:15 PM`).
  - The Option Chain EOD badge MUST ALWAYS synchronize with the authentic last market close session date (`snapshotDate`, e.g. `2026-11-13`), maintaining 100% parity with the F&O Stock Buildups EOD snapshot date.
  - `getMarketStatus` and `getMarketCloseDate` strictly enforce the official 2026 NSE (15:30 IST) & MCX (23:30 IST) exchange holidays and session closing rules across both backend Netlify functions (`Tv-Alert-Mobile/src/app/api/option-chain/route.ts`, `TLCS_Website_Deploy/netlify/functions/dhan-option-chain.js`) and frontend components (`Tv-Alert-Mobile/src/app/page.tsx`).

## Version 3.0: Zero-Latency Supabase Realtime WebSocket Feeds Mandate (Effective November 14, 2026)
- **REALTIME WEBSOCKET FEED ARCHITECTURE**:
  - The TLCS Mobile Terminal MUST subscribe to Supabase Realtime WebSocket channels via `postgres_changes` for instant, zero-latency state synchronization:
    1. `tlcs_intraday_feed_realtime`: Subscribes to `INSERT`, `UPDATE`, and `DELETE` on `public.signals`, `public.shadow_signals`, `public.pivotboss_scans`, and `public.system_config`.
    2. `option_chain_realtime_{symbol}`: Subscribes to changes on `public.system_config` for live Option Chain EOD snapshots.
  - Any database mutation immediately triggers state refresh across Virtual Paper Portfolio, Option Chain, Live Signals, and Screener Matrices without waiting for client polling intervals.
  - Client-side interval polling operates strictly as a graceful fallback (10s live session, 60s closed).

## Version 3.0: Universal Sticky Table Header Standard (Effective November 14, 2026)
- **UNIVERSAL STICKY HEADER MANDATE**: All data tables across the TLCS Mobile Terminal (`Tv-Alert-Mobile/src/app/page.tsx`) MUST implement sticky column headers so that header rows remain visible as users scroll horizontally through wide tables and vertically through long table bodies.
- **Implementation Standard**:
  - `globals.css` `.wc-table-thead` class MUST carry `position: sticky; top: 0; z-index: 30` — this automatically applies sticky headers to all 7+ tables that use this class.
  - Any plain `<thead>` element in `page.tsx` that is not styled via `.wc-table-thead` MUST include `className="sticky top-0 z-30"` on the `<thead>` element itself.
  - Z-index stacking hierarchy is strictly: `thead` row (`z-30`) > header first-column `<th>` (`z-20`) > body first-column `<td>` (`z-10`).
- **Universal Fixed Sticky Row Headers with Hover & Blurred Background Standard**:
  - Across all mobile terminal tables (with Option Chain preserved via `.option-chain-scroll`), row headers remain **fixed** at `left: 0` (`position: sticky; left: 0;`) so users never lose track of the row name while horizontally exploring data columns.
  - During horizontal scrolling (`scrollLeft > 6` / `.table-is-scrolled`), the fixed row headers and main fixed header feature a high-end frosted glassmorphism effect:
    - Frosted blurred backdrop: `backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);` with semi-translucent theme background and subtle elevation shadow.
    - Soft blur on row name text and main fixed header: `filter: blur(2.5px); opacity: 0.45; user-select: none;` on `tbody td:first-child`, `tfoot td:first-child`, and `thead tr th:first-child`.
    - Instant hover / touch focus reveal: Hovering or tapping the row header or main fixed header (via `:hover`, `:active`, or row `:hover`) immediately restores 100% sharpness (`filter: blur(0px); opacity: 0.98; z-index: 38;`).
    - Table top headers (`thead tr th:not(:first-child)`): Firmly pinned at `top: 0` (`position: sticky; top: 0; z-index: 30; filter: none !important; opacity: 1 !important;`) with solid, theme-matched backgrounds across all 6 themes, guaranteeing 100% visibility, crispness, and zero bleed-through throughout horizontal and vertical scrolling.
    - Data columns (`td:not(:first-child)`) slide smoothly behind the frosted row header and remain 100% visible, sharp, crisp, and unblurred (`filter: none !important; opacity: 1 !important; position: relative; z-index: 5;`).
  - Top-left main fixed header corner (`thead tr th:first-child`) remains firmly pinned in both dimensions (`position: sticky; top: 0; left: 0; z-index: 35;`).
- **Any new table added to the application MUST follow this standard without exception.**

## Version 3.0: Quantitative Benchmark vs Actual System Performance Side-by-Side Standard (Effective November 14, 2026)
- **SIDE-BY-SIDE BENCHMARK VS SYSTEM COMPARISON MANDATE**: In the Signal Insights view (`activeTab === 'INSIGHTS'` in `Tv-Alert-Mobile/src/app/page.tsx`), empirical VectorBT quantitative backtest benchmarks and our actual live trading performance statistics are strictly presented side-by-side for direct institutional comparison:
  - **Side-by-Side Summary Cards**: Two responsive comparison cards (`grid grid-cols-1 md:grid-cols-2`) display the empirical VectorBT Benchmark (78,000 bars, 1.31-1.48 PF, 26.1%-38.9% WR, 1.5%-6.2% MDD) directly alongside Our Actual Live System Performance (realized closed trade count, actual PF with benchmark beat indicator, actual win rate, net return %, and trade expectancy).
  - **Side-by-Side Metric Table Columns**: Within the VectorBT Confluence Benchmark matrix, each key performance metric is structured in direct side-by-side pairs:
    1. Profit Factor: `VBT Benchmark PF` (Standalone -> Confluence) alongside `Actual System Live PF` (with `▲ BEAT` badge when beating benchmark).
    2. Win Rate: `VBT Benchmark WR` alongside `Actual System Live WR` (with `▲ BEAT` badge when beating benchmark).
    3. Max Drawdown: `VBT Benchmark MDD` (Standalone -> Confluence) alongside `Actual System Live MDD`.
    4. Edge / Return: `VBT Edge Delta` (+23.6%, +45.1%, etc.) alongside `Actual System Net Return %`.
    5. Live Sample Size: `Actual System Trades (W / L / BE)` with realized expectancy.
  - **Composite Total Footer**: The table footer provides a side-by-side composite comparison row (`COMPOSITE BENCHMARK VS SYSTEM`) evaluating total portfolio edge against benchmark targets.
  - **Full Parity with Universal Sticky Table Header Standard**: Preserves fixed sticky first column (`sticky left-0`), frosted blur backdrop on scroll (`scrollLeft > 6`), instant hover/active touch focus unblur, and pinned table top headers (`sticky top-0 z-30`).

## Version 3.0: Decoupled Divergence Confirmation, Authentic Regime Styling & Code Alteration Lock Mandate (Effective November 13, 2026)
- **ZERO UNILATERAL CODE MODIFICATION LOCK**:
  - The AI assistant is strictly, unequivocally forbidden from modifying, refactoring, replacing, or deleting ANY existing Pine Script trading triggers, signal variables, regime blocks, filter defaults, Python BlackBox logic, or mobile frontend algorithms without the user's explicit prior written knowledge and direct line-by-line instruction.
  - Any unprompted modification, "cleanup", or unapproved logic alteration is strictly prohibited and constitutes an immediate breach of system integrity.
- **Canonical Master Indicator Version 3.0 Standard**:
  - All Pine Script indicator engines (`TV Indicator/TLCS_Live_Pivot_Alerts.pine`, `TV_Indicator_Full_Code.txt`, `user_code.pine`) deploy `TLCS PivotBoss Indicator v3.0` (@version=6) with shorttitle `TLCS v3.0`.
  - All three source files MUST maintain 100% byte-for-byte SHA256 checksum parity (`ca63dda575f902c6456019c703e2f2089f554b71783f583814d2ba224a5f6f0b`).
- **Decoupled Regular Divergence Confirmation Mandate**:
  - Regular Divergence (`D`) is decoupled from the `GrS` (Long) / `ReS` (Short) Power Candle bounce requirement on the confirmation candle.
  - Execution strictly gates to subsequent directional confirmation candle close (Bars 1 to 5):
    - Long trades require bullish confirmation close: `(close > open) and (close > close[1])`.
    - Short trades require bearish confirmation close: `(close < open) and (close < close[1])`.
  - Confirmation triggers identically to Hidden Divergence, establishing 100% mathematical symmetry.
  - Single-fire execution guarantee ensures a confirmed divergence fires at most once per divergence window (`lastFiredBar < lastDivBar`).
- **Confluence Filter Default Standard**:
  - `enable_confluence_filter` must default to `false` (`input.bool(false, 'Enable Divergence Confluence Filter (Institutional Mode)')`).
  - Standalone `MISSILE` and `SCALP` alerts MUST NEVER be gated behind divergence windows by default.
- **User's Authentic Regime Styling & Classification Blocks**:
  - The exact regime, paint, and message blocks across lines 801 to 911 are permanently anchored:
    - `paint = BULLISH ? color.gray : BEARISH ? color.gray : MODERATELYBULLISH ? color.silver : MODERATELYBEARISH ? color.silver : INSIDE ? color.black : UNCHANGED ? color.black : OUTSIDE ? color.black : color.gray`
    - `c1 = CONFIRMEDBULLISH and (close > DTc) ? "CONFIRMED \n BULLISH" : CONFIRMEDBULLISH and (close < DBc) ? "BULLISH \n REJECTION" : CONFIRMEDBEARISH and (close < DBc) ? "CONFIRMED \n BEARISH" : CONFIRMEDBEARISH and (close > DTc)  ? "BEARISH \n REJECTION" : REJECTEDBULLISH and (close < DBc) ? "BULLISH \n REJECTION" : REJECTEDBULLISH and (BULLISH or MODERATELYBULLISH) and (close > DTc) ? "BULLISH \n CONTINUATION" : REJECTEDBEARISH and (close > DTc)? "BEARISH \n REJECTION" : REJECTEDBEARISH and (BEARISH or MODERATELYBEARISH) and (close < DBc) ? "BEARISH \n CONTINUATION" : OUTSIDE ? "SIDEWAYS" : UNCHANGED ? "SIDEWAYS/ BREAKOUT" : ((ANYDAY and ((OO_ > h4) or (OO_ < l4))) or INSIDE) ? "BREAKOUT" : "DEBUG"`
    - `paintc = CONFIRMEDBULLISH and (close > DTc) ? color.green : CONFIRMEDBULLISH and (close < DBc) ? color.red : CONFIRMEDBEARISH and (close < DBc) ? color.red : CONFIRMEDBEARISH and (close > DTc) ? color.teal :  REJECTEDBULLISH and (close < DBc)? color.red : REJECTEDBULLISH and (close > DTc) ? color.teal : REJECTEDBEARISH and (close > DTc)? color.teal : REJECTEDBEARISH and (close < DBc) ? color.red : OUTSIDE ? color.orange : UNCHANGED ? color.blue : ((ANYDAY and ((OO_ > h4) or (OO_ < l4))) or INSIDE) ? color.fuchsia : color.red`
    - `c1_message := str.tostring(c1)` for all confirmed and rejection conditions.
  - The AI assistant is strictly forbidden from changing, re-ordering, or refactoring these lines without explicit user instructions.
- **Autonomous DhanHQ Netlify Infrastructure & Zero-Touch Execution Mandate**:
  - Autonomous Indian market scanning is anchored to Netlify background functions (`dhan-scanner-background.js` running `*/15 3-18 * * 1-5`) and dynamic TOTP renewal (`dhan-auth.js` with `DHAN_PIN = '871346'`, `DHAN_TOTP_SECRET = 'N5ZUIALJCBGJ63YS2DUB3BLW7EEPBJU2'`), persisting directly to Supabase `public.shadow_signals` without reliance on local workstation processes.
  - Active front-month MCX commodity futures scrips must maintain 100% synchronization across `dhan_feed.py`, `dhan-scanner-symbols.json`, and `dhan_executor.py` (`CRUDEOIL: 573422`, `CRUDEOILM: 573423`, `NATURALGAS: 574319`, `GOLD: 495213`, `SILVER: 495214`, `COPPER: 574829`, `ZINC: 574834`, `ALUMINIUM: 574828`, `ALUMINI: 574827`).
  - Active tokens auto-renew via `/v2/RenewToken` when remaining lifetime is under 4 hours.
  - Continuous tick-by-tick WebSocket streaming and Telegram trade alert dispatching are designated for 24/7 persistent cloud deployment (`algo_engine/DEPLOYMENT.md`).
- **Automated Dynamic DhanHQ MCX Scrip Resolver & Rollover Mandate**:
  - The dynamic scrip resolver (`algo_engine/scrip_resolver.py`) queries DhanHQ's daily security master CSV (`https://images.dhan.co/api-data/api-scrip-master.csv`), dynamically identifies the active front-month contract for all 11 MCX commodities, and updates in-memory symbol maps, disk cache (`/tmp/dhan_mcx_contracts.json`), and Supabase `public.system_config` (`key = 'mcx_front_month_symbols'`).
  - Netlify background scanner (`dhan-scanner-background.js`) dynamically syncs from Supabase `system_config` before every batch scan, guaranteeing zero-touch automated monthly commodity contract rollovers.
- **Zero Local Workstation Dependency Mandate (Mac Reserved Strictly for Research & Optimization)**:
  - **Zero Local Execution Rule**: The AI assistant MUST NEVER assume, prescribe, or require that production trading daemons, market feeds, background scanners, or live listeners run locally on the user's macOS workstation.
  - **Workstation Role Boundary**: The local macOS machine is strictly and exclusively dedicated to offline research, codebase development, strategy backtesting, and quantitative parameter optimization (VectorBT).
  - **Cloud-Native Autonomous Execution**: All live market scanning (NSE Top 100 Equities + MCX Commodities), dynamic TOTP authentication, contract rollovers, signal persistence, and Telegram trade alert dispatching execute 100% autonomously within the existing Netlify cloud infrastructure and Supabase backend.

## Version 3.0: Master Production Release & Revamped Trade Logics Mandate (Effective November 10, 2026)
- **Canonical Master Indicator Version 3.0 Standard**:
  - All Pine Script indicator engines (`TV Indicator/TLCS_Live_Pivot_Alerts.pine`, `TV_Indicator_Full_Code.txt`, `user_code.pine`) deploy `TLCS PivotBoss Indicator v3.0` (@version=6) with shorttitle `TLCS v3.0`.
  - All three source files MUST maintain 100% byte-for-byte SHA256 checksum parity (`6f4878d217b4b0cfae70c7da6ee75eeb43bc45e03a58efc71580e1ac22dbddb5`).
- **Confirmed Divergence Execution Gating & Confirmation Candle Close Mandate**:
  - Divergence setups (`D` and `H`) are strictly unconfirmed on Bar 0; zero trades, limit orders, or webhooks may fire on Bar 0.
  - Execution is strictly gated to the subsequent confirmation candle close (Bars 1 to 5):
    - Long trades require bullish confirmation close: `(close > open) and (close > close[1])`.
    - Short trades require bearish confirmation close: `(close < open) and (close < close[1])`.
    - Regular Divergence (`D`) strictly maintains `GrS` (Long) / `ReS` (Short) Power Candle bounce requirement.
  - Trade entry snaps directly to confirmation candle close (`trade.entryLevel := isDivTrade ? close : trendLine`, `trade.hasHitEntry := isDivTrade ? true : false`).
  - Invalidation: If price closes beyond the divergence candle extreme before confirmation (`close < low[bar_index - lastDivBar]` for Long, `close > high[bar_index - lastDivBar]` for Short), the pending setup is immediately invalidated.
  - Single-fire execution guarantee ensures a confirmed divergence fires at most once per divergence window (`lastFiredBar < lastDivBar`).
  - Python BlackBox (`algo_engine/strategies.py`, `algo_engine/tests/test_phase1.py`) and Pine Script indicator engines maintain 100% mathematical parity.
- **Version 3.0 EMA Post-Crossing Dual-Tone Palette Mandate (Effective November 11, 2026)**:
  - Fast EMA (`fShortEMA` / `PEMASlow`) and Medium EMA (`fMedEMA` / `PEMAMed`) render in dual-tone palettes post crossing:
    - **Bullish**: Fast EMA = Green (`AdxCol`), Medium EMA = Teal (`AdxCol1`).
    - **Bearish**: Fast EMA = Red (`AdxCol`), Medium EMA = Maroon (`AdxCol1`).
  - Persistent post-crossing color locking (`fShortEMA >= fMedEMA ? color.green/teal : color.red/maroon`) prevents dropping to default olive `#887c12`, purple, or invisible white on light backgrounds.
- **Version 3.0 DhanHQ BlackBox Self-Healing Token & Isolated Engine Mandate (Effective November 11, 2026)**:
  - `DhanFeed` incorporates auto-recovery on `401 Unauthorized` with dynamic TOTP renewal.
  - `fetch_daily_levels` caches previous day H/L/C per symbol for the calendar day, reducing redundant HTTP requests by 50%.
  - `DEFAULT_SYMBOL_MAP` maps active MCX front-month contracts (`CRUDEOIL` -> `573422`).
  - `NSE100Scanner.scan_symbol` removes wall-clock system time check at entry, isolating a fresh `StrategyEngine()` per symbol running full session bars with candle timestamp entry gating.
- **Collapsible Live Signals UI & Active Filter Toggle Mandate**:
  - On the mobile terminal `HUB` tab (`Tv-Alert-Mobile/src/app/page.tsx`), the active signals header is designated `LIVE SIGNALS ⚡`.
  - Signal filter category buttons (`[ALL]`, `[⚡ CANONICAL]`, `[🔥 FIRE ALERT]`, `[⚡ LIGHTNING]`, `[🎯 DIVERGENCE]`) are housed in a collapsible container with interactive `COLLAPSE` / `EXPAND` toggle defaulting to expanded (`isHubLiveButtonsExpanded = true`).
  - Category buttons support single-tap toggling: clicking an active category filter immediately toggles back to `'ALL'`.
- **Symmetrical Neutral Zone Fire_Alert Confluence Gate**:
  - In both the indicator engines and Python BlackBox (`strategies.py`), `Fire_Alert` is strictly gated to the **Neutral Zone** (`Fire_Alert = Anysignal and not (Greenzcol or Redzcol)`).
  - Long trades and short trades are **BOTH PROHIBITED** inside Greenzone and Redzone for `Fire_Alert`.
  - Confluence dots render exclusively in the Neutral zone with dynamic directional coloring: `isFireLong ? color.green : color.red`.
- **Complete Elimination of Engulfing Trend Limit Candles**:
  - Bearish Engulfing at Top (`highTrendLimitLevel = bool(bearpower)`) and Bullish Engulfing at Bottom (`lowTrendLimitLevel = bool(bullpower)`) are completely removed from indicator plots and trade signals (`bool highTrendLimitLevel = false`, `bool lowTrendLimitLevel = false`).
  - They are permanently excised from `Fire_Alert` candidate lists (`isFireLong`, `isFireShort`, `Anysignal`).
- **Standalone Divergences (Regular D & Hidden H) Parity**:
  - Regular Divergence (`D`): Ternary directional condition (`isBullCandle ? bullCond : ...`) is permanently removed. Evaluated with sliding 6-bar history on `GrS` / `ReS` Power Candle bounces. Fully exempt from CPR and H4/L4 gating.
  - Hidden Divergence (`H`): Exempt from H4/L4 limit gating and Narrow CPR restrictions; gated to formation within CPR boundaries (`cpr_top` / `cpr_bottom`) or Value Area (`VAH` / `VAL`).
- **Standalone DhanHQ BlackBox Autonomous Execution Parity**:
  - Standalone DhanHQ Python BlackBox engine (`algo_engine/`) runs autonomously for approved Indian markets:
    - **NIFTY**: Top 100 NSE Equities (`RELIANCE`, `HDFCBANK`, `INFY`, `TCS`, `ICICIBANK`, `SBIN`, etc.).
    - **MCX**: MCX front-month commodity futures (`CRUDEOIL`, `CRUDEOILM`, `NATURALGAS`, `NATURALGASM`, `GOLD`, `GOLDM`, `SILVER`, `SILVERM`, `COPPER`, `ZINC`, `ALUMINIUM`).
  - Directly ingests DhanHQ WebSocket quotes, aggregates 15m and Daily bars, computes CPR, Camarilla, ATR, and Value Area math, and evaluates Version 3.0 strategy triggers without relying on TradingView webhooks.
  - Directly writes autonomous trades to Supabase `public.shadow_signals` (`source = 'blackbox_dhan'`, `meta.source_feed = 'DhanHQ'`), which powers the DhanHQ Screener (`DHAN_SCREENER`) and DhanHQ Paper Portfolio (`DHAN_PAPER`) on mobile.
  - Dispatches live alerts directly to Telegram channels via `TelegramDispatcher` on trade fill (`⚡ TRADE ACTIVE`), trailing stop update (`🎯 TRAILING STOP UPDATE`), and trade settlement (`🛑 TRADE CLOSED` with exact percentage return).

## Version 1.0: System Architecture & Single Source of Truth Rules
- As of Version 1.0, we have globally deprecated all `r_multiple` and TradingView-provided `outcome_pct` parsing.
- **NEVER** attempt to extract, parse, or rely on `r_multiple` or `profit_pct` coming from the webhook body payload for performance metrics. 
- ALWAYS use the exact percentage method: `((Exit - Entry) / Entry) * 100`. This exact math is automatically injected by the backend webhook into the Supabase JSONB column at `metadata.exact_pct` upon trade closure.
- The entire web dashboard (`index.html`, `scanner.js`, `commodity-scanner.js`) and the mobile app (`page.tsx`) rely strictly on this `exact_pct`.
- When calculating Profit Factor, Expectancy, Win Rate, Best Trade, and Max Drawdown, base ALL metrics strictly off the Exact Percentage values, regardless of whether the user is in "Novice Mode" or "Pro Mode".
- **CANONICAL WIN RATE & SUCCESS RATE FORMULA**: Win Rate / Success Rate across ALL tabs (`HUB`, `MARKETS`, `ANALYTICS`, `Research`, `Dashboard`) MUST ALWAYS use total realized closed trades (`wins.length / totalClosed.length * 100`) in the denominator. Breakeven trades MUST NOT be omitted from the closed trades denominator. `(Wins + Losses)` denominator is strictly prohibited.

## Version 1.0: Clean Start Baseline & Complete Production Anchor (Effective October 4, 2026)
- **Version 1.0 DhanHQ BlackBox Out of Range / Out of Value Opening Bias Screener Mandate (Effective October 24, 2026)**:
  - **Screener Placement & Architecture**: Positioned at the bottom of the DhanHQ Screener view (`screenerViewTab === 'DHAN_SCREENER'`), beneath Section 3 Trade Sequences, as an institutional opening bias screener (`Section 4`).
  - **Strict BlackBox Isolation Rule**: Sourced **STRICTLY AND SOLELY** from the standalone DhanHQ Python BlackBox engine feeds (`source === 'blackbox_dhan'` / `meta.source_feed === 'DhanHQ'`) in `public.shadow_signals`, completely segregated from TradingView webhook signals.
  - **PivotBoss STP 2.0 Opening Bias Ground-Truth**: Built deterministically on Frank Ochoa's Swing Trade Pro 2.0 opening relationship logic, identifying assets that open completely outside the prior day's high/low range and value area (`OUT OF RANGE / OUT OF VALUE`).
  - **Strict Indian Market Universe Gating**: Constituent symbols in the screener are strictly restricted to Indian exchange assets (NSE Top 100 Equities and MCX Commodities: Crude Oil, Natural Gas, Gold, Silver, Base Metals). Foreign pairs are excluded.
  - **Directional Classification**: `▲ BULLISH EXPANSION (GAP UP > PREV HIGH / VAH)` vs `▼ BEARISH BREAKDOWN (GAP DOWN < PREV LOW / VAL)`.
  - **Continuous Session Fidelity**: Automatically displays current calendar day's active session, falling back gracefully to the latest active market session with an interactive `ALL RECENT SESSIONS` toggle.
- **Version 1.0 Market Dropdown Filter Architecture & Alert Signal Rankings Theme Color Harmonization Mandate (Effective October 24, 2026)**:
  - **Compact 1-Row Market Dropdown Filter Standard**: Across all market-selective components on the mobile terminal (`Tv-Alert-Mobile/src/app/page.tsx`)—including TLCS Signal Performance Metrics (EDGE), Intraday Screener Matrix, Virtual Paper Portfolio (`TLCS_PAPER`), DhanHQ Screener Matrix, and DhanHQ Paper Portfolio (`DHAN_PAPER`)—the legacy 4-row 2-column (or 2-row 2-column) grid of market buttons is consolidated into an institutional 1-row 2-button layout (`MarketDropdownFilter`).
  - **Control Hierarchy & Touch Ergonomics**: The left button anchors `[🌐 ALL MARKETS]` (`MULTI-ASSET`), providing instantaneous single-tap reset to consolidated multi-asset performance. The right button displays the currently active market filter (or `[🎯 SELECT MARKET ▼]`), toggling a backdrop-blurred popover list equipped with individual market icons, labels, subtext badges, active emerald checkmarks (`✓`), and transparent click-outside backdrop dismissal.
  - **Alert Signal Rankings Color Differentiation & Contrast Guard**: The `ALERT SIGNAL RANKINGS` section heading in the mobile application strictly adopts **Royal Violet / Luminous Purple** (`text-purple-600 dark:text-purple-400 theme-gray:text-purple-700 glow-purple`), completely segregating it from the adjacent `PERFORMANCE BREAKDOWN BY CANONICAL SIGNAL FAMILY` section heading which preserves canonical **Institutional Amber** (`text-amber-500 dark:text-amber-400`). Contrast standards achieve WCAG AAA compliance across all six themes (`dark`, `gray`, `light`, `lion`, `goldengate`, `goldengate-light`).
- **Version 1.0 Mathematical Ground-Truth & Outcome Direction Guard Mandate (Effective October 23, 2026)**:
  - **Single Source of Truth Precedence**: In the simulated paper trade engines (`paperSimulatedTrades` and `dhanPaperSimulatedTrades` in `Tv-Alert-Mobile/src/app/page.tsx`), points difference and simulated P&L strictly prioritize verified `metadata.exact_pts` and `metadata.exact_pct` before raw `exit_price` subtraction.
  - **Mathematical Ground-Truth Sign Lock**: The UI enforces an absolute directional sign guard:
    - If `outcome === 'LOSS'`: Point differential and simulated P&L are strictly negative (`ptsDiff = -Math.abs(ptsDiff); tradePnL = -Math.abs(tradePnL)`). Under zero circumstances may a `LOSS` produce positive points or positive P&L.
    - If `outcome === 'WIN'`: Point differential and simulated P&L are strictly positive (`ptsDiff = Math.abs(ptsDiff); tradePnL = Math.abs(tradePnL)`).
    - If `outcome === 'BREAKEVEN'`: Points differential and simulated P&L strictly evaluate to $0.00$ points and ₹$0.00$.
  - **Backend Webhook Exit Price Sanity Guard**: In both `Tv-Alert-Mobile/src/app/api/webhook/route.ts` and `TLCS_Website_Deploy/netlify/functions/process-webhook-background.js`, if a trade exits via Initial SL or Stop Loss (`statusLower.includes('initial sl') || statusLower === 'hit sl'`), any exit price on the profitable side of entry (`exitPrice < entry` on a short, or `exitPrice > entry` on a long) is rejected and bound to `computedStop`.
- **Version 1.0 DhanHQ Screener 7-Day Day Type Blueprints & Trade Sequences Integration Mandate (Effective October 23, 2026)**:
  - **Multi-Feed Screener Synthesis**: Section 2 (**Day Type Blueprints**) and Section 3 (**Trade Sequences**) of the DhanHQ Screener Matrix connect directly to `pivotBossScans`, enabling complete visibility of 7-day daily closed-candle blueprints (`FNH/FNL`, `Outside Day`, `Rejection Day`, `Absorption Day`, `Stop Run Day`) and confirmed sequences (`Rejection Day Sequence`, `Stop Run Sequence`, `Failed Absorption Sequence`, `Accumulation / Distribution Sequence`).
  - **Strict Indian Market Universe Gating**: Constituent symbols in the DhanHQ Screener are strictly restricted to Indian exchange assets (`NSE Stocks`, `Nifty Indices`, `MCX Commodities`) via canonical market categorization (`getMarket`). Global foreign pairs (NYMEX, Crypto, Forex, World Indices) are excluded from the DhanHQ Screener.
  - **Dynamic Market Chip Alignment**: The 7-day matrix dynamically filters according to the active market button (`ALL MARKETS`, `NSE STOCKS`, `NIFTY 50`, `MCX COMM`).
  - **Deduplicated Multi-Session Merge**: Daily closed-candle scans and live DhanHQ intraday signals merge seamlessly with deduplication (`Array.from(new Set(...))`). Cell inspection modals display the `DHANHQ` origin badge with search and filtering.
- **Version 1.0 TLCS AIO Indicator v7.0 BlackBox Synchronization & Divergence Lookback Mandate (Effective October 22, 2026)**:
  - **Canonical Master Indicator Standard**: All Pine Script engines (`TV_Indicator_Full_Code.txt`, `TV Indicator/TLCS_Live_Pivot_Alerts.pine`, `user_code.pine`) deploy canonical `TLCS PivotBoss Indicator` (@version=6, 3,567 lines), completely eradicating `: "DEBUG"` or "General" regime fallbacks in favor of authentic PivotBoss baselines (`TYPICAL DAY, TRADING RANGE, SIDEWAYS`).
  - **Lightning Decoupling from Divergence**: In `algo_engine/strategies.py`, `standardLightningBuy` / `standardLightningSell` is strictly defined as pure native Missile + Scalp confluence (`CanBuy and ScalpBuy and longAllowed and dayAllowed`), decoupling regular divergence from Lightning.
  - **Standalone Divergence 6-Bar Sliding Lookback**: `DivergenceBuy` / `DivergenceSell` and `HiddenDivBuy` / `HiddenDivSell` maintain sliding 6-bar history buffers matching `GrS` / `ReS` Power Candle bounces, operating as independent standalone strategies exempt from day type and Narrow CPR restrictions.
  - **Canonical Sideways Day Gating & Rejection Day Mandate (Effective October 23, 2026)**: In accordance with the user's authentic Pine Script v7.0 source code, `dayAllowed` across all indicator engines (`TV_Indicator_Full_Code.txt`, `TV Indicator/TLCS_Live_Pivot_Alerts.pine`, `user_code.pine`) and Python BlackBox (`algo_engine/strategies.py`, `algo_engine/pivots.py`) strictly adheres to: `bool isRejectionDay = REJECTIONDAY` and `bool dayAllowed = not isSidewaysDay or isRejectionDay`, completely removing NCPR from `dayAllowed`. `REJECTIONDAY` is deterministically computed from confirmed/rejected bullish/bearish conditions penetrating CPR boundaries (`(CONFIRMEDBULLISH and (close < DBc)) or (CONFIRMEDBEARISH and (close > DTc)) or (REJECTEDBULLISH and (close < DBc)) or (REJECTEDBULLISH and (close > DTc)) or (REJECTEDBEARISH and (close > DTc)) or (REJECTEDBEARISH and (close < DBc))`). Day type bias incorporates `OTHERDAYS = OUTSIDE or (INSIDE or UNCHANGED)`, and `bullConds` / `bearConds` strictly evaluate authentic CPR boundary conditions (`close > DTc` / `close < DBc`).
  - **Confirmed Divergence Exit with 1-Bar Memory**: `TradeManager.update()` tracks prior-bar divergence memory (`prev_bear_div`, `prev_bull_div`, `prev_bear_hidden_div`, `prev_bull_hidden_div`, `prev_bar_close`), evaluating directional candle confirmation on the subsequent bar before trade termination.
- **Version 1.0 Strict PivotBoss Market Regime & Zero-General Regime Mandate (Effective October 22, 2026)**:
  - **Zero "General" or "Unclassified" Regime Policy**: There is strictly no such concept as "General Regime" or "UNCLASSIFIED" in the quantitative architecture. All trading days and trade setups must strictly map to authentic PivotBoss / Pine Script market regimes:
    1. `TYPICAL DAY, TRADING RANGE, SIDEWAYS`
    2. `TREND DAY, DOUBLE DISTRIBUTION TREND, EXPANDED TYPICAL`
    3. `TREND DAY, DOUBLE DISTRIBUTION TREND`
    4. `BIG MOVE / BREAKOUT DAY`
    5. `TYPICAL DAY, EXPANDED TYPICAL DAY, TRADING RANGE`
    along with opening relationship biases (`IN RANGE / IN VALUE`, `IN RANGE / OUT OF VALUE`, `OUT OF RANGE / OUT OF VALUE`).
  - **Preservation of User's Indicator DEBUG Alert Sentinel Mandate**: The `: "DEBUG"` sentinel in Pine Script indicator logic (`c1`, `dX`, `mX`) and BlackBox engine is strictly preserved as the user's intentional alert watchdog system. Under the user's quantitative logic, `DEBUG` should never evaluate to true under expected market regimes; if it ever triggers, it functions as an essential runtime alert mechanism notifying the user of an unhandled edge case or boundary anomaly. The AI assistant is strictly forbidden from silently converting or overwriting `: "DEBUG"` in indicator files without explicit prior user permission.
  - **Scorecard Purification**: The `DAY TYPE / REGIME` matrix on the `INSIGHTS` tab completely eliminates the `UNCLASSIFIED / GENERAL REGIME` row. All historical and live trades evaluate valid candidate metadata (`opening_bias`, `mX`, `dX`, `cpr_type`) with canonical fallback to `TYPICAL_RANGE`.
- **Version 1.0 Markets Table Trade Outcomes Collapse & Scorecard Descending Performance Sorting Mandate (Effective October 22, 2026)**:
  - **Markets Consolidated Table Trade Outcome Folding**: On the `MARKETS` tab in `Tv-Alert-Mobile/src/app/page.tsx`, the Consolidated Today's Signal Performance table integrates an interactive `EXPAND` / `COLLAPSE` toggle defaulting to collapsed (`isTodayTradesExpanded = false`). When collapsed, the column header (`MARKET | SYMBOL | OUTCOME | R:R | P&L`), sticky consolidated summary row, and intraday equity trajectory curve remain anchored, while individual trade outcome rows are folded up so lower market segments (such as MCX COMMODITIES) are immediately accessible without vertical scrolling. When expanded, all individual trade rows render with full metrics, complemented by an ergonomic bottom collapse button.
  - **Descending Order of Performance Arrangement**: All performance breakdown and segregation tables across the mobile terminal strictly arrange rows in descending order of performance:
    1. **Day Type & Market Regime Matrix (`INSIGHTS` tab)** and **Canonical Signal Family Matrix (`INSIGHTS` tab)**: Active categories with trades (`totalTrades > 0`) are grouped strictly above 0-trade categories, ranked by win rate (`winRate %` descending first), total wins (`winCount` descending), net return (`netReturn %` descending), profit factor (`pfNum` descending), expectancy, and trade count. Zero-trade categories remain organized at the bottom. The top-performing day type crowned with `🏆 TOP EDGE` badge dynamically heads row #1 of the Day Type matrix.
    2. **Market-Wise Execution Breakdown Table (`ANALYTICS` tab Section 4)**: Market segments (`NSE 50 & Equities`, `MCX Commodities`, `NYMEX & US Commodities`, `Crypto Top 25`, `Forex Pairs`, `World Indices`) are dynamically ordered with active segments (`count > 0`) strictly above 0-trade segments, ranked by Win Rate % descending, Realized Wins descending, Net Return % descending, Profit Factor descending, and Total Trades descending, while preserving the pinned first column (`sticky left-0 bg-background/95 backdrop-blur-sm z-10`) with border shadow.
- **Version 1.0 Mobile ANALYTICS Tab Typography Legibility & Sticky Market Segment Column Mandate (Effective October 22, 2026)**:
  - **Legible Default Font Standard**: Micro-card titles across all 22 Quantitative Tearsheet metrics strictly adhere to legible default font sizing (`text-[9px] min-[360px]:text-[9.5px] sm:text-[10px]`) with `min-h-[48px] sm:min-h-[52px]` and `px-2 py-1.5`. Metric values maintain high-contrast readability at `text-xs min-[360px]:text-[13px] sm:text-sm font-black`.
  - **Sticky Market Segment Column Guarantee**: The Market-Wise Execution Breakdown table incorporates a pinned first column (`sticky left-0 bg-background/95 backdrop-blur-sm z-10`) with subtle border shadow, ensuring segment names (`NSE 50 & Equities`, `MCX Commodities`, etc.) remain continuously visible during horizontal scrolling on mobile viewports.
- **Version 1.0 F&O Derivatives OI Unwinding, Commodity Option Chain Acceleration & Day Type Performance Scorecard Mandate (Effective October 22, 2026)**:
  - **Authentic Derivatives Open Interest Mapping**: The F&O Stock Buildups engine (`/api/fno-buildups` and `dhan-fno-buildups.js`) maps all liquid equities to authentic DhanHQ Stock Futures Security IDs (`futSecId` under `NSE_FNO` / `FUTSTK`), extracting genuine open interest differentials (`oi`, `oi_day_high`, `oi_day_low`) so that Long Unwinding and Short Unwinding categories are fully populated and identical to the Dhan app.
  - **Commodity Option Chain Latency Optimization**: Eliminates expired contracts and pins active front-month scrips (`573422` for Crude Oil, `570750` for Natural Gas), using in-memory `activeScripCache` to achieve sub-second option chain loads (< 490ms) with zero client timeouts.
  - **Day Type & Market Regime Performance Breakdown Table**: The `INSIGHTS` tab tracks forward-tested closed trades by Day Type and Market Regime with canonical win rate (breakevens included in denominator), profit factor, expectancy, and a dynamic top-performing regime badge (`🏆 MAX WINS`).
- **Version 3.0 Midpoint TP1-TP2 Breakeven Trailing SL Synchronization Mandate (Effective November 17, 2026)**:
  - **Midpoint TP1-TP2 Breakeven Trigger**: In both the Pine Script indicator engines (`TV_Indicator_Full_Code.txt`, `TLCS_Live_Pivot_Alerts.pine`, `user_code.pine`), DhanHQ Python BlackBox engine (`algo_engine/trade_manager.py`), and autonomous background scanner (`dhan-scanner-background.js`), active filled trades strictly evaluate the 50% midpoint distance between Target 1 (TP1) and Target 2 (TP2): $(tp1Level + tp2Level) / 2.0$. Upon reaching or crossing this midpoint threshold (`high >= midTP1TP2Level` for Long, `low <= midTP1TP2Level` for Short) prior to TP2 triggering, the initial Trailing Stop Loss is immediately moved to `entryLevel` (Breakeven) to protect risk to zero.
  - **Full Trailing Hierarchy Invariance**: All subsequent trailing stops remain 100% intact: At TP1 hit, partial profit is booked while initial SL remains at the original stop loss until the 50% midpoint of TP1-TP2 is reached; at 50% Midpoint TP1-TP2, SL moves to Entry; TP2 trails SL to TP1, TP3 trails SL to TP2, and TP4 trails SL to TP3 before transitioning to Dynamic EMA trailing stops.
  - **Deterministic Telemetry & Visual Synchronization**: Chart visual lines (`visuals.stopLossMarkerLine`) dynamically snap to the Entry price, and webhook dispatchers fire `TrailingSLUpdate` to Supabase and Telegram without latency or state divergence.
- **Version 1.0 Quantitative Tearsheet Density Calibration & Space Shrinkage Mandate (Effective October 20, 2026)**:
  - **Quantitative Tearsheet Density Calibration**: The Quantitative Tearsheet & Risk Analysis Matrix on the mobile terminal (`ANALYTICS` tab in `page.tsx`) strictly adopts an institutional high-density layout, reducing vertical height by ~50% across all 22 performance metrics. Micro-cards adopt a calibrated `min-h-[44px] sm:min-h-[48px]` height and `px-1.5 py-1 min-[360px]:px-2 min-[360px]:py-1.5` padding with `leading-none` titles and `leading-tight` values.
  - **Best & Worst Trade 2-Column Side-by-Side Optimization**: Best Trade Record and Worst Trade Record strictly span 1 column each on mobile 2-column viewports (`col-span-1 sm:col-span-2`), sitting side-by-side in Row 3 of Section 3 to eliminate redundant vertical rows while preserving full ticker legibility.
  - **Section Spacing & Header Compression**: Outer card spacing is calibrated to `space-y-2 sm:space-y-2.5` (reducing previous 16px dead zones), section titles use `mb-1 leading-none`, and headers consolidate Title, icon, and verification badge into a responsive flex row with zero truncation.
- **Version 1.0 F&O Stock Buildups Continuous Live and EOD Fidelity Mandate (Effective October 20, 2026)**:
  - **Continuous Live & EOD State Guarantee**: The F&O Stock Buildups engine (`/api/fno-buildups`, `dhan-fno-buildups.js`, and mobile UI in `page.tsx`) MUST ALWAYS display authentic market buildup data without dropping into blank or placeholder states. During active market hours (09:15-15:30 IST on NSE trading days), the platform streams live marketfeed quotes (`LIVE`). Outside of market hours, during weekends, and on exchange holidays, the platform seamlessly displays authentic, verified EOD closing snapshots (`EOD`).
  - **Dual-Layer Supabase Snapshot Persistence**: Authentic market data is dual-persisted to `public.fno_eod_snapshots` (keyed by `snapshot_date`) and mirrored to `public.system_config` (`fno_buildups_eod`). Any live market session dynamically records and updates the day's snapshot asynchronously on quote generation, guaranteeing off-hours continuity.
  - **Dynamic Historical Chart API Recovery**: In the event that database snapshot stores are unpopulated, the backend automatically falls back to DhanHQ `/v2/charts/historical` API to fetch authentic closing candles for the 20 F&O universe equities, deterministically calculates price change and volume/OI buildup, categorizes stocks into buildup regimes, and initializes the Supabase snapshot table.
  - **Client-Side Category Isolation & Real-Time Count Badges**: The global empty card (`🌙 MARKET CLOSED • EOD SNAPSHOT PENDING`) is strictly restricted to scenarios where *all four categories* collectively contain 0 stocks (`totalAcrossAllCategories === 0`). When a specific buildup category has 0 stocks (e.g., on extreme trend days), the UI displays an informative zero-count message (`NO {label} STOCKS THIS SESSION`) rather than masking the entire component. Category tabs feature real-time stock count badges (`[2]`, `[5]`, `[13]`, `[0]`) and auto-switch to the first populated category on load.
- **Version 1.0 Virtual Paper Portfolio Density Calibration & Creative Space Shrinkage Mandate (Effective October 20, 2026)**:
  - **Single-Row Header Architecture**: The Virtual Paper Portfolio card headers (`TLCS_PAPER` and `DHAN_PAPER` in `page.tsx`) consolidate Title, "Simulated P&L" badge, subtitle, and action controls (`RESET`, `RESTORE`, `COLLAPSE`) into a unified responsive flex row, eliminating dead vertical header space on mobile devices.
  - **Compact Unified Simulator Control Strip**: Consolidates Capital input with currency prefix, `10L` quick preset badge, active position sizing pills (`1 Lot Fixed` / `Auto Qty`), and a dynamic micro context caption into a sleek ~50px control strip, completely eliminating the previous 3-card (~240px) vertical stack.
  - **10-Tile Institutional KPI Grid Vertical Height Calibration**: Micro-cards adopt a calibrated `min-h-[52px] sm:min-h-[56px]` height and `px-2 py-1 min-[360px]:px-2.5 min-[360px]:py-1.5` padding with `leading-none` titles and subtitles, tightening whitespace while preserving 2-column mobile readability.
  - **Simulated Equity Curve Header 2-Row Layout**: Header condenses from a 4-pill multiline wrapped layout to a sleek 2-row structure: Row 1 displays Title with compact `ROI %` and `CAGR %` badges; Row 2 houses a dedicated secondary risk metrics sub-bar (`Sharpe`, `Sortino`, and `Max DD`).
- **Version 1.0 Canonical Signal Family Forward-Performance Scorecard & 1-Year Quantitative Backtest Mandate (Effective October 20, 2026)**:
  - **Canonical Signal Family Forward-Performance Scorecard**: The mobile application (`INSIGHTS` tab in `Tv-Alert-Mobile/src/app/page.tsx`) incorporates a dedicated forward-performance breakdown table tracking all 6 canonical signal families (`DIVERGENCE`, `SCALP`, `MISSILE`, `EXTREME REVERSAL`, `HIDDEN DIVERGENCE`, `LIGHTNING`).
  - **Strict Forward-Only Baseline Anchor**: Trades evaluated in the Canonical Signal Family table strictly filter for closed trades with `effectiveTimestamp >= 1795717800000` (November 27, 2026 00:00:00 IST), ensuring zero distortion from legacy signals before this date.
  - **Canonical Institutional Metrics Standard**: The scorecard reports `Total Trades`, `Wins / Losses / BE` counts, `Win Rate` (`wins / totalClosed * 100` with breakevens retained in denominator), `Profit Factor` (gross gains / gross losses), `Net Return %`, `Expectancy %`, `Avg Win % / Avg Loss %`, and a `COMPOSITE TOTAL` summary row.
  - **1-Year Multi-Asset Quantitative Backtest Dataset**: Full 1-year historical backtest across Nifty 50, Bank Nifty, and MCX commodities (8,866 total trades, 69.31% aggregate win rate, 1.95 profit factor) verified and preserved in `algo_engine/tlcs_1yr_backtest_all_signals_results.json` and `Obsidian/51_Platform_v1_0_Canonical_Signal_Family_Forward_Performance_Scorecard_and_1Yr_Quantitative_Backtest.md`.
- **Version 1.0 Mobile Responsive Zero-Truncation & Pill Alignment Mandate (Effective October 20, 2026)**:
  - **Zero-Truncation Guarantee on Mobile Viewports**: All UI components across the mobile terminal (`page.tsx`)—including Market Selector chips (`TLCS_PAPER`, `DHAN_PAPER`, `TLCS_SCREENER`, `DHAN_SCREENER`, `MARKETS`), Screener Switcher tabs, 10-Tile Performance KPI grids, and `ANALYTICS` core performance cards—must NEVER truncate strings or force awkward ellipses (`...`) on modern smartphone viewports (< 560px).
  - **Responsive 2-Column Mobile Grid Standard**: Mobile viewports (< 560px/580px) strictly adopt a 2-column layout (`grid-cols-2 min-[560px]:grid-cols-4` for market buttons; `grid-cols-2 min-[580px]:grid-cols-5 lg:grid-cols-10` for 10-tile KPI grids). Viewport thresholds must never force 4 or 5 columns on narrow phone displays (~360px–440px).
  - **Pill Alignment & Typography Calibration**: Sub-badges and sentiments are styled as true pill badges (`rounded-full px-1.5 py-[1px] leading-none whitespace-nowrap`). Currency amounts, percentages, and metrics maintain calibrated responsive font sizing (`text-[10px] min-[360px]:text-[11px] sm:text-xs`) with explicit `whitespace-nowrap` to prevent multiline breakage or clipping. In tight 5-column strips (such as Option Chain asset selectors), short labels (`shortLabel`) are dynamically rendered on small screens to guarantee full legibility.
- **Version 1.0 Indian Exchange Holiday Calendar & Zero-Phantom Holiday Signal Mandate (Effective October 20, 2026)**:
  - **Canonical 2026 Holiday Calendar Enforcement**: Both NSE Equities (`NSE_HOLIDAYS_2026`) and MCX Commodities (`MCX_FULL_HOLIDAYS_2026`, `MCX_MORNING_HOLIDAYS_2026`) operate under strict exchange holiday gating. On official exchange holidays (such as Dussehra / Vijayadashami on October 20, 2026), signal engines, scanners, and background daemons must NEVER query live marketfeeds as active, generate signals, or evaluate historical prior-day candles as live today.
  - **Zero-Phantom Limit Orders & Active Trade Gating**: Intraday limit orders (`isActiveLimit`) and scanner limits strictly require active exchange market hours (`isNseMarketHours` for NSE / `isMcxMarketHours` for MCX). When an exchange is closed or on holiday, unexecuted limit orders cannot be active and `ACTIVE LIMITS` / `LIVE TRADES` must strictly resolve to 0.
  - **Multi-Session MCX Holiday Resolution**: On MCX morning holidays (where morning session 09:00-17:00 IST is closed and evening session 17:00-23:30 IST is open), the platform dynamically serves EOD snapshots during morning hours and transitions to live market streaming exclusively between 17:00 and 23:30 IST.
  - **Strict Fallback to Authentic EOD Snapshots**: On exchange holidays, `/api/option-chain` and `/api/fno-buildups` (and Netlify functions) strictly report `isMarketOpen: false, marketStatus: 'EOD'`, serving authentic EOD snapshots from Supabase rather than attempting live Dhan quotes on closed exchanges.
- **Version 1.0 Virtual Paper Portfolio Sharpe & Sortino Ratio Institutional Risk Metrics Mandate (Effective October 20, 2026)**:
  - **Sharpe Ratio Metric Formulation**: The Simulated Equity Curve across both `TLCS_PAPER` and `DHAN_PAPER` (`paperStats`, `dhanPaperStats` in `Tv-Alert-Mobile/src/app/page.tsx`) incorporates the annualized Sharpe Ratio: $\text{Sharpe} = \frac{\overline{R}_p - R_f}{\sigma_p} \times \sqrt{252}$, where $\overline{R}_p$ is the mean trade return, $R_f = 0$, and $\sigma_p$ is the sample standard deviation across all closed trade returns.
  - **Sortino Ratio Downside Risk Formulation**: The Sortino Ratio penalizes downside risk exclusively: $\text{Sortino} = \frac{\overline{R}_p - R_f}{\sigma_d} \times \sqrt{252}$, where downside deviation $\sigma_d = \sqrt{\frac{1}{N}\sum \min(0, R_i)^2}$, ensuring upward volatility is not penalized.
  - **10-Tile Institutional KPI Grid & Inspection Bar Readouts**: The Virtual Paper Portfolio displays a 10-tile responsive grid (`grid-cols-2 min-[440px]:grid-cols-5 lg:grid-cols-10`) incorporating dedicated micro-cards for Sharpe Ratio and Sortino Ratio. Header badges and interactive inspection bars dynamically display `| SHARPE: ... | SORTINO: ...` readouts alongside ROI and CAGR.
  - **BlackBox Dual-Table Performance Synchronization**: TradingView signals in `public.signals` and BlackBox scanner trades in `public.shadow_signals` (`source: 'blackbox_dhan'`) are isolated by source. Background performance aggregators must respect dual-table partitioning, while the client application natively synthesizes dynamic weekly performance rows for both engines.
  - **Autonomous DhanHQ 24h Token Refresh & Market State Resilience**: The shared Supabase cache (`dhan_token` and `system_config`) automatically synchronizes tokens with RFC 6238 TOTP renewal. Between market sessions (NSE 09:15-15:30 IST / MCX 09:00-23:30 IST), Option Chain and F&O Buildups serve verified EOD closing snapshots under the Zero-Fictitious Data mandate.
- **Version 1.0 DhanHQ Oscillator Momentum, DMI, 4 Reversal Systems & Bias Synchronization Mandate (Effective October 18, 2026)**:
  - **Oscillator Momentum & DMI Parity**: In the DhanHQ Python Signal Engine (`algo_engine/pivots.py`), $m0$ (21 EMA) and $m10$ (96 SMA) are computed over the 92-bar highest/lowest percentage oscillator $100 \times (close - upper) / (upper - lower)$. Directional Movement Index ($plus, minus$) is smoothed via Wilder's Running Moving Average ($ta.rma$ with length 14).
  - **Dual Zone Decoupling**: $GREEN1 = (plus > minus \land m0 > m10)$ and $RED1 = (minus > plus \land m0 < m10)$ strictly gate Power Candle impulses ($GrS / ReS$) and Scalp triggers. $GREENZONE$ and $REDZONE$ gate the 4 Candle Reversal Systems.
  - **4 Candle Reversal Systems & GreenCandle/RedCandle**: Implemented Wick Reversal ($Wlongsig / Wshortsig$, lower wick $\ge 40\%$ and range $> 0.9 \times avgCandle$), Extreme Reversal ($Elongsig / Eshortsig$, body $\ge 75\%$ and range $> 2 \times avgCandle$), Outside Reversal ($Olongsig / Oshortsig$, engulfing range), and Doji Reversal ($Dlongsig / Dshortsig$, prior bar body $\le 5\%$ of range). $GreenCandle = Wlongsig[1] \lor Olongsig[1] \lor Elongsig[1] \lor Dlongsig[1]$ and $RedCandle = Wshortsig[1] \lor Oshortsig[1] \lor Eshortsig[1] \lor Dshortsig[1]$ provide 1-bar shifted confirmation.
  - **CPR Boundary & Institutional Bias Gating**: Authentic CPR boundary penetrations (`close > DTc` / `close < DBc`) and Institutional Bias ($c1$) are natively integrated into $bull\_conds$ and $bear\_conds$, replacing legacy NCPR gating to ensure boundary rejections and institutional bias shifts are never suppressed.
- **Version 1.0 Power Candle Midpoint Retest-Only Scalp Synchronization Mandate (Effective October 18, 2026)**:
  - **Decoupled Breakout Impulse from Scalp Entry**: In both Pine Script (`TLCS_Live_Pivot_Alerts.pine`, `TV_Indicator_Full_Code.txt`, `user_code.pine`) and the DhanHQ Python Signal Engine (`algo_engine/strategies.py`), Scalp signal triggers (`bouncedOffGrsMid` / `bouncedOffResMid`) strictly require **50% Midpoint Retests** (`bouncedOffActualGrsMid` / `bouncedOffActualResMid`). Macro support/resistance breakout bounces (`bouncedOffSR_Up` / `bouncedOffSR_Down`) establish the Power Candle and record its midpoint, but are strictly prohibited from qualifying as the scalp entry on the impulse bar itself.
  - **Sequential Midpoint State Management**: The evaluation lifecycle strictly enforces: (1) Evaluate bounce retest against active midpoint carried over from prior bars $\rightarrow$ (2) Consume/clear midpoint immediately to prevent double-triggering $\rightarrow$ (3) Establish fresh midpoint if a new power candle forms on the current bar $\rightarrow$ (4) Gate scalp setups on retest qualification.
- **Version 1.0 Virtual Paper Portfolio ROI/CAGR Metrics & DhanHQ 1 Mini Lot Commodity Sizing Mandate (Effective October 18, 2026)**:
  - **DhanHQ 1 Mini Lot Commodity Sizing Standard**: All commodity trading in the Virtual Paper Portfolio (`paperSimulatedTrades`, `dhanPaperSimulatedTrades`, `DEFAULT_LOT_CONFIG`, `DHAN_DEFAULT_LOT_CONFIG`) strictly defaults to authentic DhanHQ 1 Mini Lot specifications: GOLD / GOLDM = 10 Qty (100g, 1 pt = ₹10), GOLDPETAL = 1 Qty (1g, 1 pt = ₹1), SILVER / SILVERM = 5 Qty (5kg, 1 pt = ₹5), SILVERMIC = 1 Qty (1kg, 1 pt = ₹1), CRUDEOIL / CRUDEOILM = 10 Qty (10 bbl, 1 pt = ₹10), NATURALGAS / NATURALGASM = 250 Qty (250 mmBtu, 1 pt = ₹250), ALUMINI / ALUMINIUM = 1000 Qty (1 MT, 1 pt = ₹1000), ZINCM / ZINC = 1000 Qty (1 MT, 1 pt = ₹1000), LEADMINI / LEAD = 1000 Qty (1 MT, 1 pt = ₹1000), COPPER = 2500 Qty (2.5 MT, 1 pt = ₹2500). Continuous contract alerts (`GOLD1!`, `CRUDEOIL1!`, `SILVER1!`, `NATURALGAS1!`) automatically map to mini lot sizing.
  - **8-Metric Institutional KPI Grid with ROI & Annualized CAGR**: The Virtual Paper Portfolio dashboard (`TLCS_PAPER` and `DHAN_PAPER`) features an 8-card responsive KPI grid (`Net Worth`, `Realized P&L`, `Return on Inv. (ROI)`, `Annual CAGR`, `Win Rate`, `Expectancy`, `Calmar Ratio`, `Avg Win/Loss`). Annualized CAGR is calculated via `((Balance / Capital) ** (52 / Weeks) - 1) * 100` and displayed in the header badge, KPI grid, and chart inspection bar alongside exact ROI %.
- **Version 1.0 Virtual Paper Portfolio Simulated Equity Curve Daytime Live Visibility & Screener Tab Persistence Mandate (Effective October 16, 2026)**:
  - **Zero Daytime Curve Collapse Guarantee**: Both `paperStats` and `dhanPaperStats` in `Tv-Alert-Mobile/src/app/page.tsx` combine realized closed trades AND active open trades into chronological trajectory series (`[...closed, ...active]`). Active trades track running P&L (`ptsDiff * mult`), ensuring the curve dynamically plots during daytime live market hours.
  - **Persistent Baseline Anchor**: When 0 trades exist in a timeframe or filter (`equitySeries.length === 1`), the engine automatically injects a second baseline anchor point at current capital (`₹10,00,000`), guaranteeing `equityPoints.length >= 2` at all times. The SVG canvas is NEVER replaced with an empty dashed box; an elegant live monitoring badge renders above the baseline chart.
  - **Screener Tab Persistence**: `screenerViewTab` is persisted in `localStorage` (`tlcs_screener_view_tab`) and defaults to `'TLCS_PAPER'`. Engine synchronization only triggers upon explicit user toggle, never clobbering user view on reload.
  - **Matrix-to-Paper Quick Navigation**: Both `TLCS_SCREENER` and `DHAN_SCREENER` embed a dedicated action card below the 7-day matrix table linking directly to the Paper Portfolio Simulator.
- **Version 1.0 Autonomous Token Sentinel & Zero-Blueprint Watchdog Mandate (Effective October 15, 2026)**:
  - **Zero-Speculation Blueprint Execution Prohibition**: Day Type Blueprints (`Rejection Day Blueprint`, `Failed New High/Low Blueprint`, `Absorption Day Blueprint`, `Outside Day Blueprint`, `Stop Run Day Blueprint`) and Trade Sequences are structural market context classifications and strictly FORBIDDEN from ever being emitted, registered, or executed as trade alert signals.
  - **12 Canonical Triggers Hard Gate**: All signal ingestion pathways (`algo_engine/shadow_pipeline.py`, `nse100_scanner.py`, `dhan-scanner-background.js`) strictly validate against the 12 canonical triggers (`LONG/SHORT MISSILE`, `LONG/SHORT LIGHTNING`, `LONG/SHORT SCALP`, `LONG/SHORT DIVERGENCE`, `LONG/SHORT HIDDEN DIVERGENCE`, `LONG/SHORT EXTREME REVERSAL`). Any signal with `BLUEPRINT` or `SEQUENCE` in its type string is dropped ab-initio.
  - **Autonomous Rogue Signal Watchdog**: An automated background sweeper (`purge_non_canonical_signals()`) executes on every local scanner cycle and every 6-hour Netlify cron (`cron-keep-alive.js`), automatically deleting any non-canonical or blueprint rows from Supabase `shadow_signals` with zero human intervention required.
  - **Autonomous 24/7 DhanHQ Token Sentinel**: Access tokens are proactively validated and refreshed via dynamic RFC 6238 TOTP HMAC-SHA1 before expiry by `cron-keep-alive.js` and `.github/workflows/supabase_keep_alive.yml`, ensuring shared Supabase cache (`dhan_token`) never lapses.
  - **True Exchange State & Option Chain Snapshot Resilience**: Fallback payloads in `/api/option-chain` and `dhan-option-chain.js` MUST strictly preserve the calculated exchange trading state (`isMarketOpen`, `marketStatus`), never hardcoding "MARKET CLOSED" during active trading hours (MCX 09:00 to 23:30 IST). During momentary feed delays, the API serves authentic cached snapshots from `system_config` so strikes are never blanked out.
- **Version 1.0 Google Play Store & Apple App Store Deployment Readiness Mandate (Effective October 10, 2026)**:
  - **Statutory Financial Disclaimer & Legal Links**: Both mobile application (`Terminal Menu -> Terminal Preferences` and `AuthGuard` identification footer) and web application (`terms.html`, `privacy.html`, `dashboard.html`) prominently disclose that The Lion Capital Solutions is an educational and algorithmic quantitative research provider and NOT a SEBI-registered Research Analyst or Investment Advisor.
  - **In-App Account & Data Deletion Compliance (Apple Guideline 5.1.1(v) & Google Play Data Safety)**: In full compliance with Apple App Store Guideline 5.1.1(v) and Google Play account deletion mandates, the mobile app provides an in-app path for account and personal data deletion via `Terminal Menu -> Terminal Preferences -> Account & Data Deletion`. The endpoint `/api/account/delete` authenticates via session Bearer token, revokes push notification subscriptions, deactivates profiles, and executes Supabase admin user deletion while client cache (`localStorage`, `sessionStorage`) is purged. `privacy.html#data-deletion` serves as the official public web URL for data deletion instructions.
  - **Security Header & Content Security Policy (CSP) Hardening**: Next.js (`next.config.js`) enforces strict HSTS (`max-age=63072000; includeSubDomains; preload`), `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, and restricted CSP allowing Razorpay checkout and Supabase web sockets. Netlify (`_headers`) enforces `frame-ancestors 'self'` on administrative routes to prevent clickjacking and session hijacking.
  - **Zero Credential Exposure & Sanitized Environment**: All sensitive secrets (`DHAN_PIN`, `DHAN_TOTP_SECRET`, `SUPABASE_SERVICE_ROLE_KEY`, `RAZORPAY_KEY_SECRET`) are strictly maintained server-side in runtime environments (`process.env`) with zero hardcoded strings in codebases or client bundles.
  - **PWA & TWA Manifest Compliance**: `public/manifest.json` configured with institutional standalone display, portrait orientation, finance/business categories, and maskable 192px/512px icons for Trusted Web Activity (TWA) and Capacitor native compilation.
- **Version 1.0 GitHub Actions CI/CD Workflow Syntax Validation Mandate (Effective October 11, 2026)**:
  - **SYNTACTIC VALIDATION ON ALL CI WORKFLOWS**: All GitHub Actions workflow manifests across `.github/workflows/` (`supabase_keep_alive.yml`, `generate-tearsheet.yml`, `weekly-performance-cron.yml`, etc.) MUST strictly maintain 100% valid YAML syntax. Multiline command strings or embedded flags (`curl -w "\n%{http_code}"`) MUST use escaped explicit newline sequences (`\n`) rather than literal multiline linebreaks within unquoted string parameters to prevent syntax error rejections by the GitHub Actions parser.
  - **AUTOMATED SYNTAX VERIFICATION**: Any automated workflow modifications must be verified with `yaml.safe_load` before deployment to ensure zero pipeline failures.
- **Version 1.0 Zero-Fictitious Data & Total Fallback Purge Mandate (Effective October 11, 2026)**:
  - **ABSOLUTE PURGE OF FICTITIOUS, ARTIFICIAL OR FABRICATED DATA**: The entire platform operates under a strict zero-tolerance mandate against any fictitious, artificial, simulated, or fallback fabricated numbers. All metrics, buildups, and option chains must be 100% fact and data-driven from authentic live exchange feeds or verified exchange snapshots.
  - **DATABASE PURGE OF STALE SNAPSHOTS**: All legacy database snapshot rows containing synthetic/unverified fallback data (`fno_eod_snapshots`) have been cleanly purged to 0.
  - **ERADICATION OF `basePrice` & `baseOI`**: Eradicated all `basePrice`, `baseOI`, and synthetic default volumes from all F&O universe definitions and cron sweeper workers (`cron/eod-close/route.ts`, `cron-eod-close.js`, `/api/fno-buildups`, `dhan-fno-buildups.js`). Sweeper functions strictly require authentic DhanHQ quotes for at least 10 active stocks before saving any closing snapshot.
  - **INSTITUTIONAL ZERO-DATA EMPTY STATE**: When markets are closed and no authentic snapshot exists, the application renders strictly the institutional empty card `🌙 MARKET CLOSED • EOD SNAPSHOT PENDING` with zero stocks (`stocksList.length === 0`), never synthetic approximations.
- **Version 1.0 Canonical Default Theme Mandate (Effective October 11, 2026)**:
  - **DEFAULT TO GG LIGHT**: **Golden Gate Light (`goldengate-light` / GG LIGHT)** is the canonical default visual skin for all users on first-time login and initial application launch across the mobile terminal (`AuthGuard.tsx`, `layout.tsx`, `page.tsx`).
  - **ZERO-FLICKER BOOTSTRAP**: Root layout sets `<html className="theme-goldengate-light ...">` with synchronous head script resolving `localStorage.getItem('tlcs_theme') || 'goldengate-light'` to eliminate FOUC before rendering.
- **Version 1.0 F&O Stock Buildups Purge & Zero-Fabrication Mandate (Effective October 10, 2026)**:
  - **PURGE OF ALL FABRICATED/SYNTHETIC BUILDUPS**: All synthetic calculations, modulo shifts (`mod = idx % 4`), sinusoidal formulas, mock percentage changes, and simulated open interest (OI) changes are permanently purged from all F&O endpoints (`/api/fno-buildups`, `dhan-fno-buildups.js`).
  - **ZERO-SPECULATION MONETIZATION STANDARD**: In preparation for platform monetization and strict regulatory compliance, stock trading data MUST NEVER display fabricated, synthetic, or mock numbers under any failure or off-hours scenario.
  - **STRICT DUAL STATUS ONLY (`LIVE` vs `EOD`)**:
    1. **`LIVE`**: When NSE is open (Mon-Fri 09:15-15:30 IST) AND receiving authentic DhanHQ marketfeed ticks, displays `🟣 LIVE F&O • [Time]` with pulsing indicators.
    2. **`EOD`**: When market is closed (weekends, holidays, off-hours), serves strictly authentic closing snapshots from Supabase (`fno_eod_snapshots`). Displays `MARKET CLOSED • EOD SNAPSHOT [Time]` with settled indicator.
    3. **ZERO-DATA INSTITUTIONAL EMPTY STATE**: If the market is closed and no authentic snapshot exists, the UI renders institutional empty card `🌙 MARKET CLOSED • EOD SNAPSHOT PENDING` with zero stocks (`stocksList.length === 0`), never synthetic approximations.
- **Version 1.0 Option Chain Purge & Strict Live or EOD Status Mandate (Effective October 10, 2026)**:
  - **PURGE OF SYNTHETIC FALLBACKS**: All synthetic fallback calculations (`model_baseline`, sinusoidal formulas `Math.sin()`, mock strikes, and fabricated OI/LTP) are permanently purged across all API routes (`/api/option-chain`, `dhan-option-chain.js`).
  - **STRICT DUAL STATUS ONLY (`LIVE` vs `EOD`)**: The mobile application (`HubOptionChain` in `page.tsx`) and web dashboard MUST display strictly either:
    1. **`LIVE`**: When markets are actively open (NSE Mon-Fri 09:15-15:30 IST / MCX Mon-Fri 09:00-23:30 IST) AND receiving live authentic ticks from DhanHQ (`🟢 LIVE OPTION CHAIN • [Time]`, pulsing green spot LTP dot, active auto-refresh every 15s).
    2. **`EOD`**: When markets are closed (weekends, off-hours, holidays, or EOD snapshot). Displays `🌙 MARKET CLOSED • EOD [Time]`, static `EOD CLOSE` spot price with settled indicator, calm non-pulsing status pills, and reduced 60s auto-refresh.
    3. **ZERO-SPECULATION EMPTY STATE**: If market is closed and no snapshot exists yet, the UI displays `🌙 MARKET CLOSED • EOD SNAPSHOT PENDING` with zero strikes (`strikes: []`), never simulated numbers.
  - **DHANHQ TOTP CIRCUIT BREAKER**: Token generation (`generateAccessToken`, `fetchFreshToken`, `dhan_auth.py`) enforces a mandatory 10-minute cooldown (`RENEWAL_COOLDOWN_MS = 600000`) following any failed renewal or Dhan `DH-901` ("Too many attempts") response. Further TOTP requests are strictly suppressed during cooldown, immediately returning cached Supabase tokens to prevent account lockout.
  - **PERSISTENT EOD SNAPSHOT STORAGE**: Authentic closing Option Chain snapshots for `NIFTY`, `CRUDEOIL`, `NATURALGAS`, `GOLD`, and `SILVER` are persisted to Supabase (`system_config` table under `option_chain_eod_${symbol}` and `option_chain_eod_snapshots` table) by EOD cron workers (`cron/eod-close/route.ts` and `cron-eod-close.js`) at 03:30 PM (NSE) and 11:30 PM (MCX). Off-hours requests serve this genuine data (`source: 'dhan_eod_snapshot'`).
- **Version 1.0 Admin Authentication & Zero-Lockout Mandate (Effective October 8, 2026)**:
  - **UNCONDITIONAL ADMIN LOGIN MANDATE**: The platform MUST NEVER block, restrict, or lock out any authenticated admin user from logging in via any authentication method (Google OAuth, OTP, Magic Link, or Email/Password).
  - Whenever any user belonging to `APPROVED_ADMIN_EMAILS` (`owner@tlcs.com`, `vishantmeshram@gmail.com`, `thelioncapitaladvisors@gmail.com`, `connect@thelioncapitalsolutions.com`) authenticates successfully through Supabase Auth, the client applications (`AuthGuard.tsx`, `auth.js`, `page.tsx`, `admin.html`, `dashboard.html`) MUST immediately, unconditionally, and without depending on secondary database queries or profile fetch delays, grant full Owner/Admin privileges (`role: 'admin'`, `subscription_type: 'owner'`, `subscription_status: 'active'`, `isSubscriber: true`, `isAdmin: true`).
  - Neither subscriber paywalls, tier verification gates, missing profile records, nor network latency may ever intercept or display a subscription wall to an authenticated admin email.
  - All OAuth callback flows (including PKCE `?code=` query parameters and Implicit `#access_token=` hash fragments) MUST be seamlessly exchanged and resolved on session initialization.
- **Version 1.0 DhanHQ Shared Token Cache, EOD F&O Snapshots & Daemon Supervisor (Effective October 7, 2026)**:
  - **Shared Supabase DhanHQ Token Cache**: Unified 24-hour token store in Supabase (`dhan_token` and `system_config` tables) synchronizes token state across Next.js (`src/lib/dhanAuth.ts`), Netlify (`dhan-auth.js`), and Python (`algo_engine/dhan_auth.py`). Completely eliminates Dhan's `DH-901` ("Too many attempts") rate limiting by checking Supabase before issuing TOTP requests.
  - **TOTP Automated Authentication**: Both mobile application and deployment environments configure `DHAN_PIN` and `DHAN_TOTP_SECRET` in `.env.local` to enable autonomous token renewals via RFC 6238 HMAC-SHA1.
  - **Persisted 03:30 PM EOD F&O Snapshots (Modulo-4 Eliminated)**: Sweepers in `cron-eod-close.js` and `cron/eod-close/route.ts` execute at 03:30 PM on trading days, fetching authentic closing prices, OI, and volume from DhanHQ and saving snapshots to `fno_eod_snapshots`. Off-hours/nighttime requests serve this genuine data (`source: 'dhan_eod_snapshot'`), permanently eliminating the synthetic modulo-4 fallback.
  - **Refreshed Active MCX Contract Security IDs**: Synchronized with DhanHQ scrip master CSV for current active contracts: `GOLD` (`495213`), `GOLDM` (`571445`), and `ALUMINI` (`574827`) in `dhan-scanner-symbols.json`.
  - **Persistent Python Scanner Daemon Supervisor**: Configured macOS `launchd` plist (`com.tlcs.nse100scanner.plist`), PM2 ecosystem config (`ecosystem.config.js`), and Linux systemd unit (`tlcs-scanner.service`) in `algo_engine/supervisor/` to guarantee 24/7 background operation of `run_nse100_scanner.py --interval 900`.
- **Version 1.0 Native Webhook Tearsheet & Endpoint Anti-Hang Hardening (Effective October 5, 2026)**:
  - **Native SVG Webhook Performance Tearsheet**: Webhook performance telemetry on the `ANALYTICS` tab (`engineSource === 'TV'`) is rendered via the native SVG multi-tab component `DhanHQPerformanceTearsheet` with 3 active tabs (`Equity Curve`, `Drawdowns`, `Trade Waterfall`), explicit SVG text tick visibility (`fill="currentColor"`), and smooth touch/pointer hover readouts.
  - **Endpoint Zero-Hang & Timeout Protection**: All F&O Buildups (`/api/fno-buildups`) and Option Chain (`/api/option-chain`) backend API endpoints enforce `AbortSignal.timeout(4000)` on outbound Dhan HQ requests. Netlify serverless functions (`dhan-option-chain.js`) enforce socket destroy timeout handling (`req.on('timeout')`), and the client `HubOptionChain` component maintains a 15-second background auto-refresh loop (`setInterval(..., 15000)`).
  - **Automated Daily EOD Telegram & Instagram Market Close Broadcaster**: `cron-instagram-stats.js` and `cron-eod-close.js` automatically format and dispatch daily session close outcome reports (Closed Executions, Wins/Losses/BE, Win Rate, Profit Factor, Best Performer, WTD Edge, All-Time Edge) to market-specific Telegram channels (`TELEGRAM_CHAT_ID_NIFTY`, `TELEGRAM_CHAT_ID_MCX`, `TELEGRAM_CHAT_ID_NYMEX`, etc.) and Instagram (@thelioncapitaladvisors) at session close.
- **Version 1.0 VAPT, DAST Security Hardening & Zero-Tamper Guarantee (Effective October 4, 2026)**:
  - **Subscription Duration Tampering Shield**: `/api/subscribe` and payment processing strictly authenticate requests via `supabase.auth.getUser(token)`, verify user ID ownership (`user.id === userId`), and lock subscription duration strictly on the server via canonical plan price map (`2999` -> 30d, `6999` -> 90d, `11999` -> 180d, `19999` -> 365d). Any client-supplied `metadata.days` or altered payload values are strictly discarded.
  - **Database Privilege Escalation Shield (`HARDEN_PROFILES_RLS.sql`)**: PostgreSQL trigger `trg_protect_profile_security_fields` on the `profiles` table guarantees that non-service-role / non-admin users cannot alter `role`, `subscription_status`, `subscription_plan`, or `subscription_end_date`.
  - **Zero Credential Exposure in Repositories**: All DhanHQ PINs, TOTP secrets, Client IDs, and VAPID keys are strictly read from runtime environment variables (`process.env`) with zero hardcoded fallback strings anywhere in codebase or comments.
  - **Anti-Clickjacking & XSS Protection**: `_headers` restricts iframe embedding (`frame-ancestors 'self' https://thelioncapitalsolutions.com https://tlcsterminal.netlify.app`), and `login.html` enforces `sanitizeRedirectUrl()` blocking `http:`, `https:`, `javascript:`, `data:`, and `//` protocol-relative redirects.
  - **Internal Cron & Background Worker Protection**: All backend scanner and auth functions (`dhan-scanner-background.js`, `cron-dhan-scanner.js`, `dhan-auth.js`) enforce internal secret (`x-internal-secret`) or authenticated admin verification before execution.
- **Version 1.0 Crisp Typography & Contrast Architecture (Effective October 4, 2026)**:
  - **Strategy Tearsheet Multi-Theme & High-Contrast Plotly Axis Visibility**:
    - `strategy_tearsheet.html` and Python generator engines (`generate_tearsheet.py`, `backtest_edge.py`) dynamically parse all 7 visual themes (`DARK`, `SLATE`, `LIGHT`, `THE LION`, `GG DARK`, `GG LIGHT`, `AUTO`).
    - X-axis timestamps and Y-axis return percentages (`.1%`), gridlines, outside ticks, and titles enforce explicit high-contrast colors (`#020617` / `#0F172A` in light and golden gate light themes, `#FFFFFF` in dark themes), permanently eliminating invisible white-on-white text.
    - Tab switching between `[Equity Curve]`, `[Drawdowns]`, `[Raw Returns]`, and `[Statistics]` immediately invokes `Plotly.Plots.resize(chartDiv)` and relayout, ensuring crystal-clear parameter visibility across all tabs.
  - **Shiny Card Isolation & Text Clarity**: `.shiny-card` enforces `isolation: isolate` and `> * { z-index: 2; }` while `.shiny-card::before` operates at `z-index: 0` with reduced sheen opacity (`0.15`), permanently eliminating milky/opaque text haze.
  - **High-Contrast Dark Slate Tokens**: Light and Golden Gate Light themes utilize `--text-primary: #020617`, `--text-secondary: #0F172A`, and `--text-dim: #334155` alongside global `-webkit-font-smoothing: antialiased` for crisp rendering.
  - **F&O Stock Buildups Typography**: Font sizes across `HubFnoBuildups` headings, breadth metrics, filter tabs, top active stock cards (LTP, OI, Volume), and interactive analysis modal are increased by 1-2px with bold contrast for optimal readability.
  - **Strategy Tearsheet Statistics Dynamic Height & Zero-Empty-Space Guarantee**:
    - Eliminated legacy hardcoded `min-h-[1100px]` from the statistics iframe container on the `ANALYTICS` tab in `page.tsx`.
    - Integrated real-time height discovery: `strategy_tearsheet.html` in `mode=stats` measures the exact table height (`table.offsetHeight + 24px`) and broadcasts `TLCS_TEARSHEET_HEIGHT` via `postMessage`. `page.tsx` dynamically adapts container height (`statsHeight`, default 625px), eliminating ~480px of dead blank white space beneath the 17-row metrics table while preserving seamless native vertical scrolling.
- **Version 1.0 Clean Start Baseline (Effective October 2, 2026)**:
  - All past historical trade signals and logs across database tables (`signals`, `shadow_signals`, `weekly_performance_logs`), backend scanner state cache (`pivotboss_scans`), and frontend paper-trading stores have been cleanly purged to 0 to start afresh.
  - Multi-market tearsheet (`strategy_tearsheet.html` across `TLCS_Website_Deploy` and `algo_engine`) is regenerated from an empty baseline starting strictly on October 2, 2026 (`2026-10-02T00:00:00+05:30`), with zero historical drawdown residue from past months.
  - User profiles, authenticated accounts (`profiles`), push subscriptions (`push_subscriptions`), and today's intraday pivot levels (`pivots`) are strictly preserved untouched.
- **Version 1.0 Complete Production Backup Anchor (Effective October 16, 2026)**:
  - Version 1.0 serves as the official, complete, production-hardened institutional system baseline.
  - Complete v1.0 codebase, configurations, documentation, and snapshot state are archived at `Backups/TLCS_v1.0_Complete_Backup_20261016_224023`, `Backups/TLCS_v1.0_Complete_Backup_20261016_224023.zip`, and applications package `Backups/TLCS_Applications_v1.0_20261016.zip`.
  - Local mirror continuously synchronized at `Project Backup/`.
  - Secondary external mirror preserved in `/Users/vishant/Documents/Backups/`.
  - Git release tags `v1.0` and `v1.0.0` pushed to GitHub across all four primary repositories (`Tv-Alert-Mobile`, `TLCS_Website_Deploy`, `RemoteURL`, and root repository).
- **Version 7.0 System Fallback Anchor**:
  - Version 7.0 serves as the official frozen, production-hardened fallback system.
  - Complete v7.0 codebase, configurations, and snapshot state are archived at `Backups/TLCS_v7.0_Backup_20261002_145500` and `Backups/TLCS_v7.0_Backup_20261002_145500.zip`.
  - In any recovery or rollback scenario, Version 7.0 remains the reference implementation for dual-engine parity, 6-tab parity navigation, CAGR weekly tables, and admin terminal isolation.
- **Global Version 1.0 Branding Standard**:
  - Mobile terminal header: `TLCS TERMINAL v1.0`.
  - SIEM app init log: `Terminal V1.0 initialized`.
  - Daemon status pill: `Active Daemon v1.0`.
  - Web footers & script cachebusters: `v1.0` / `?v=1.0` across `dashboard.html`, `login.html`, `metrics.html`, `scanner.html`, `products.html`.
  - Service Worker Cache: `tlcs-website-cache-v1.0.0`.
  - Localization & Scanner Engines: `v1.0.0` in `localization.js` and `scanner.js`.
  - Package versions across all repositories: `1.0.0` in `Tv-Alert-Mobile/package.json` and `TLCS_Website_Deploy/package.json`.
  - Paper Trading Storage Keys: `tlcs_paper_portfolio_v1_0` and `tlcs_dhan_paper_portfolio_v1_0` ensuring users begin with a fresh ₹10,00,000 capital baseline and 0 prior trade history.
- **Mobile Terminal Information Architecture & Tab Layout Parity (Effective October 3, 2026)**:
  - **HUB Tab Operational Command Center**: Features the standardized top-of-tab dual-engine toggle bar (`[WEBHOOK SIGNALS]` vs `[BLACK BOX]`) directly beneath the `LIVE OPPORTUNITIES DASHBOARD` header, synchronizing the Parameter Matrix, Trade Sequences, and `NORMALIZED TRADE PERFORMANCE` seamlessly. The redundant in-card toggle buttons inside `NORMALIZED TRADE PERFORMANCE` are eliminated for uniform aesthetic parity with `LOGS`, `MARKETS`, `INSIGHTS`, and `ANALYTICS`. The tab is followed by `F&O STOCK BUILDUPS` and `OPTION CHAIN`, cleanly terminating with the `Educational Disclaimer`. The legacy `ALERT SIGNAL RANKINGS` block is permanently removed from HUB to maintain clean operational focus.
  - **INSIGHTS Tab Strategy Command Center**: `ALERT SIGNAL RANKINGS` is integrated directly below the `Strategy Performance` table. Clicking any strategy row in the Strategy Performance table smoothly scrolls down to the corresponding `id="strategy-card-[strategy-name]"` card within the same tab, dynamically filtering by opening bias, day type, and active strategy triggers (`strategyInsights`). **Strict Dual-Engine Isolation**: When `BLACK BOX` is active (`engineSource === 'SHADOW'`), Strategy Performance, Strategy Filter Chips (`availableStrategies`), Filtered Signals (`matchingStratSignals`), and Alert Signal Rankings (`strategyInsights`) derive strictly from `dhanTodayClosed` and `dhanTodaySignals`. Webhook signals are 100% blocked from bleeding into the Black Box insights telemetry. Toggling between `[WEBHOOK SIGNALS]` and `[BLACK BOX]` cleanly sanitizes all strategy and guidance filter selections to `'ALL'`.
  - **MARKETS Tab Extended Intraday Edge**: Concludes with `THIS WEEK'S SIGNAL PERFORMANCE` (7-day calendar performance breakdown) followed directly by the multi-week institutional `WEEKLY PERFORMANCE EDGE` table (Wk, Date, Win Rate, Net Edge, PF, CAGR, Kelly, with sticky Cumulative row and historical weekly rows). Both tables dynamically respect the market filter pills (`todayTableMarket`: ALL, NIFTY, STOCKS, MCX, NYMEX, CRYPTO, FOREX, WORLD) and active engine (`engineSource`: TV vs SHADOW). Main container features `pb-24` ensuring zero collision with the floating bottom tab bar.
  - **ANALYTICS Tab Streamlined Macro Edge**: `THIS WEEK'S SIGNAL PERFORMANCE` and `WEEKLY PERFORMANCE EDGE` are relocated to the MARKETS tab, allowing Macro KPI cards (Win Rate, PF, Net Edge, Best Trade, Max Drawdown) and the Intraday Trajectory Equity Curve to connect directly to the full-width strategy tearsheet iframes (Equity Growth Chart and Multi-Market Statistical Metrics).
  - **SCREENER Tab View Selector Harmonization**: The 4 view selector buttons (`TLCS SCREENER`, `DHANHQ SCREENER`, `TLCS PAPER`, `DHANHQ PAPER`) are standardized into the unified dual-engine pill architecture (`p-1.5 rounded-2xl bg-card border border-border/80 shadow-sm mb-3` with `grid grid-cols-2 sm:grid-cols-4 gap-1 p-0.5 rounded-xl bg-slate-100 dark:bg-slate-900/90 border border-slate-200 dark:border-slate-800`). Active primary views map to `bg-accent text-white font-black` and active DhanHQ views map to `bg-fuchsia-600 text-white font-black shadow-fuchsia-500/25`, establishing 100% aesthetic parity across all 7 visual themes.
  - **Zero Theme Name Branding in Viewports Mandate**: Visual theme names (such as `GOLDEN GATE 27.0.1`, `GOLDEN GATE LIGHT 27.0.1`, `PLATFORM GUIDE`) are strictly prohibited from rendering as status pills or badges within any terminal cards or section headers (e.g., `TRADE FILTERS` on LOGS tab). The Terminal Menu Visual Skins picker strictly uses clean, compact nomenclature (`GG DARK`, `GG LIGHT`) to ensure zero theme clutter across operational viewports.

## Version 7.0: Platform Baseline & Repository Standardization (Fallback Archive Reference)
- **Version 7.0 Platform Baseline**: The system infrastructure (Mobile Next.js PWA, Web Dashboard, and Netlify background workers) and Pine Script indicator suite (`TLCS AIO INDICAOR v7.0`, `TV_Indicator_Full_Code.txt`) are standardized to Version 7.0.
- **Canonical UI Section Terminology**:
  - **HUB Tab Operational Command Center**: The `LIVE OPPORTUNITIES DASHBOARD` (Parameter Matrix, Trade Sequences, Extreme Reversal, Breakaway) is positioned at the top of the **HUB** tab, followed directly by `NORMALIZED TRADE PERFORMANCE`, `F&O STOCK BUILDUPS`, and `OPTION CHAIN`.
  - **LOGS Tab Execution Command Center**: The `TODAY'S SIGNAL PERFORMANCE` section (Execution metrics, 2-row performance grid, and Data Source toggle) is positioned at the top of the **LOGS** tab, directly above `TRADE FILTERS` (unified chronological execution and audit log).
  - **MARKETS Tab Streamlined Performance**: The **MARKETS** tab opens with `Today's Signal Performance` table, sticky `ALL` summary row, `CONSOLIDATED INTRADAY TRAJECTORY`, and trade audit feed, concluding at the bottom with `THIS WEEK'S SIGNAL PERFORMANCE` (7-day daily breakdown).
- **Mobile Terminal Clean Hardening**:
  - The redundant in-memory evaluation instruction banner (`Viewing Black Box Shadow Engine (Local In-Memory Evaluation • shadow_signals) [SHADOW DB]`) is completely removed from `page.tsx` for cleaner, uninterrupted signal monitoring.
- **Terminal Menu & Autonomous Engine Isolation Mandate**:
  - **Engine Source Placement**: The Autonomous Engine Selector (`TV PROD`, `BLACK BOX LIVE`, `PARITY AUDIT`) is permanently moved from the main terminal header inside the **Terminal Menu** (`TERMINAL MENU`). The main terminal viewport remains clean and free from internal switching chrome for all users.
  - **Parity Audit Navigation**: The Parity Audit Screen features an explicit `Exit Audit` back-button beside `Re-Audit Telemetry`, allowing seamless return to the active terminal.
  - **Compact Visual Skins**: The theme picker grid (`DARK`, `SLATE`, `LIGHT`, `THE LION`, `AUTO`) is structured as a compact 5-column responsive row, reducing vertical height while maintaining full theme capability.
  - **Role-Based Terminal Menu Access Model**:
    - **App Subscribers**: Have access to the `Terminal Menu` restricted exclusively to client personalization, sensory alerting, and session management functions:
      1. **`VISUAL SKINS`** (`DARK`, `SLATE`, `LIGHT`, `THE LION`, `GG DARK`, `GG LIGHT`, `AUTO`).
      2. **`AUDIO ALERT SIGNATURE`** (`TLCS ALARM`, `RISK ISHQ`, `CHIME`, `RADAR`, `DIGITAL`, `SILENT`).
      3. **`HAPTIC FEEDBACK`** (`DEVICE VIBRATION` / `PULSE ON NEW SIGNALS`).
      4. **`SHUTDOWN TERMINAL`** (Secure session sign-out/exit).
    - **Admin-Only Operational Isolation**: App Subscribers are strictly forbidden from viewing or accessing administrative, architectural, or algorithmic execution engine controls. The following sections are strictly gated behind `isAdmin`:
      1. **`ARCHITECT & CREDENTIALS SIGNATURE`** (*Vishant Vyankat Meshram, CFTe, CMT L3 Dec 2024*).
      2. **`EXECUTION ENGINE SOURCE`** (`TV PROD`, `BLACK BOX`, `PARITY AUDIT`).
      3. **`24/7 SUPABASE DATABASE SENTINEL`** (Keep-alive pings, auto-cron monitors).
      4. **`SYSTEM AUTONOMOUS RESOLUTION AGENT`** (Autonomous repair, weekly rollup, outcome healer, session sweeper, tearsheet generator).
      5. **`TERMINAL MAINTENANCE`** (`Force Synchronize State`, `Clear All Alerts`).
- **Weekly Performance Edge Lean Layout & CAGR Architecture Mandate**:
  - In the `Weekly Performance Edge` table on the mobile terminal (`page.tsx`), the redundant `Calmar` column is replaced with the Compounded Annual Growth Rate (**`CAGR`**) column, positioned between `PF` and `Kelly`.
  - The 7-column layout is balanced across 100% table width: `Wk` (7%), `Date` (20%), `Win Rate` (15%), `Net Edge` (15%), `PF` (13%), `CAGR` (15%), `Kelly` (15%). The generous 20% width on `Date` permanently prevents string wrapping (such as 'CUMULATIVE' breaking across lines).
  - **Deterministic CAGR Formulations**:
    - Weekly Rows: Annualized 52-week compounded rate from weekly net percentage $R_w$: $\text{CAGR} = \left[\left(1 + \frac{R_w}{100}\right)^{52} - 1\right] \times 100$.
    - Cumulative Row: Annualized multi-week compounded growth rate from $N$ historical weeks where $G = \prod_{i=1}^{N} \left(1 + \frac{R_{w,i}}{100}\right)$: $\text{CAGR} = \left[G^{\frac{52}{N}} - 1\right] \times 100$.
- **Full 6-Tab DhanHQ Black Box Parity Mandate**:
  - The DhanHQ Black Box comparative analysis data architecture is fully extended across all 6 tabs of the mobile application:
    - **HUB Tab (`DASHBOARD`)**: Parameter Matrix, Trade Sequences, and Normalized Trade Performance toggle between Webhook and DhanHQ engines.
    - **LOGS Tab (`ALERTS`)**: Data source toggle routes execution metrics, 2-row performance grid, and Trade Filters feed to `dhanBlackboxSignals`.
    - **SCREENER Tab (`SCREENER`)**: Screener Matrix and Paper Portfolio provide dedicated sub-views (`DHAN_SCREENER`, `DHAN_PAPER`).
    - **MARKETS Tab (`ANALYSIS`)**: When `engineSource === 'SHADOW'`, Today's Signal Performance table, sticky `ALL` summary row, Intraday Trajectory equity curve, trade audit feed, and bottom Weekly Performance Edge table evaluate DhanHQ executed trades.
    - **INSIGHTS Tab (`INSIGHTS`)**: Evaluates DhanHQ opening prints (`IN RANGE IN VALUE`, `IN RANGE OUT OF VALUE`), day types, and Strategy Trigger performance matrix.
    - **ANALYTICS Tab (`ANALYTICS`)**: Macro KPIs (Win Rate, PF, Net Edge, Best Trade, Max Drawdown) and Intraday Trajectory Equity Curve dynamically synthesize performance from `dhanBlackboxSignals`, directly connecting to institutional strategy tearsheet iframes.
  - **Zero Additional Load Standard**: The full 6-tab parity leverages the existing in-memory client-side cache (`shadowSignals` / `dhanBlackboxSignals`) with zero additional database queries, zero backend API calls, and zero frontend frame-rate degradation.
- **Global Version 7.0 Branding Standard**:
  - Mobile terminal header: `TLCS TERMINAL v7.0`.
  - SIEM app init log: `Terminal V7.0 initialized`.
  - Daemon status pill: `Active Daemon v7.0`.
  - User-Agent headers: `TLCS-Mobile/7.0` (Mobile PWA) and `TLCS-Autonomous-Daemon/7.0` (Netlify background functions).
  - Web footers & script cachebusters: `v7.0` / `?v=7.0` across `dashboard.html`, `login.html`, `metrics.html`, `scanner.html`.
  - Service Worker Cache: `tlcs-website-cache-v7.0.0`.
  - Localization & Scanner Engines: `v7.0.0` in `localization.js` and `scanner.js`.
  - Package versions across all repositories: `7.0.0` in `Tv-Alert-Mobile/package.json` and `TLCS_Website_Deploy/package.json`.
  - Pine Script Indicator: `indicator('TLCS AIO INDICAOR v7.0', ...)` in `TV Indicator/TLCS_Live_Pivot_Alerts.pine` and `TV_Indicator_Full_Code.txt`.
- **macOS Golden Gate 27.0.1 Light (Non-Dark) Theme & RISK ISHQ Sound Theme**:
  - **Golden Gate Light Skin**: Liquid glass specular refraction with frosted 24px blur (`saturate(180%)`), California daylight pearlescent canvas (`#F8F9FC`), frosted white glass surfaces (`#FFFFFF`), high-contrast California slate typography (`#0F172A`), International Orange (`#FF5E3A`) accents. Visual Skins picker features 7 themes (`DARK`, `SLATE`, `LIGHT`, `THE LION`, `GG DARK`, `GG LIGHT`, `AUTO`).
  - **RISK ISHQ Sound Signature**: Themed after Harshad Mehta's iconic *"Risk Hai Toh Ishq Hai"* dialogue from *Scam 1992*, synthesizing the 7-note D-minor blues hook ($\text{D4} \rightarrow \text{F4} \rightarrow \text{G4} \rightarrow \text{G}\sharp\text{4} \rightarrow \text{G4} \rightarrow \text{F4} \rightarrow \text{D4}$) via resonant sawtooth brass oscillator and 146.83 Hz sub-bass sine wave.
- **Universal "BLACK BOX" Autonomous Engine Label Parity**:
  - Legacy `DhanHQ 100 (Black Box)` / `DHANHQ 100 (BLACK BOX ⚡)` naming is globally deprecated across all UI tabs (`HUB`, `LOGS`, `MARKETS`, `INSIGHTS`, `ANALYTICS`, `SCREENER`). The autonomous engine is referenced exclusively as **`BLACK BOX`** (with subtitle `⚡ Standalone Black Box`).
- **Application Window Title & PWA App Name Standard**:
  - Standalone PWA and macOS window title must strictly render **`The Lion Capital Solutions TERMINAL`** (enforced in `layout.tsx` metadata title and `manifest.json` name/short_name).
- **Authorized Admin Whitelist Expansion**:
  - `APPROVED_ADMIN_EMAILS` across Web, Mobile, and Netlify serverless functions strictly recognizes:
    1. `owner@tlcs.com`
    2. `vishantmeshram@gmail.com`
    3. `thelioncapitaladvisors@gmail.com`
    4. `connect@thelioncapitalsolutions.com`

## Strategic Roadmap: Standalone DhanHQ Engine Migration & TradingView Sunset Plan
- **Phase 1: Dual-Engine Comparative Parity (Current Baseline v7.0)**:
  - Both TradingView Webhook Engine and DhanHQ Black Box Shadow Engine operate concurrently across all 6 mobile application tabs (`HUB`, `LOGS`, `SCREENER`, `MARKETS`, `INSIGHTS`, `ANALYTICS`).
  - Zero additional database load: leverages the in-memory React state cache (`shadowSignals` / `dhanBlackboxSignals`) to deliver real-time mathematical parity audits and comparative performance without extra queries or API overhead.
  - Multi-week observation window: rigorously verify execution parity, trigger timing, trailing stop behavior, and zero-ghost invalidation across both live market environments (NSE and MCX) with zero bugs.
- **Phase 2: Autonomous Engine Consolidation & TradingView Sunset (Scheduled: Next Month)**:
  - Following the bug-free parity verification period, the TradingView Webhook ingestion layer will be permanently sunsetted and retired.
  - The architecture will consolidate exclusively around the high-performance **DhanHQ Autonomous Shadow Engine** (`dhan-scanner-background.js` and direct DhanHQ Market Feed API) writing directly to Supabase.
  - **Single Cloud Footprint & Cost Elimination**: TradingView enterprise/premium subscription dependencies and recurrent webhook costs will be eliminated 100%. The entire production platform will run lean on **Netlify** (hosting, serverless background workers, edge CDN) and **Supabase** (PostgreSQL real-time database, auth, storage) exclusively.

## Version 6.0: Platform Baseline & Repository Standardization
- **Version 6.0 Platform Baseline**: The system infrastructure (Mobile Next.js PWA, Web Dashboard, and Netlify background workers) and Pine Script indicator suite (`TLCS AIO INDICAOR v6.0`, `TV_Indicator_Full_Code.txt`) are standardized to Version 6.0.
- **HUB Tab Operational Command Center**: The `TLCS LIVE OPPORTUNITIES DASHBOARD` (Parameter Matrix, Trade Sequences, Extreme Reversal, Breakaway) is positioned at the top of the **HUB** tab, followed directly by `NORMALIZED TRADE PERFORMANCE` (P&L per trade distribution, asymmetric frequency bell curve histogram, and 8 institutional KPIs) and `TLCS LIVE OPTION CHAIN`.
- **LOGS Tab Execution Command Center**: The `TODAY'S TRADE SIGNAL PERFORMANCE` section (Execution metrics, 2-row performance grid, and Data Source toggle) is positioned at the top of the **LOGS** tab, directly above the `TRADE FILTERS` (unified chronological execution and audit log).
- **Global Version 6.0 Branding Standard**:
  - Mobile terminal header: `TLCS TERMINAL v6.0`.
  - SIEM app init log: `Terminal V6.0 initialized`.
  - Daemon status pill: `Active Daemon v6.0`.
  - User-Agent headers: `TLCS-Mobile/6.0` (Mobile PWA) and `TLCS-Autonomous-Daemon/6.0` (Netlify background functions).
  - Web footers & script cachebusters: `v6.0` / `?v=6.0` across `dashboard.html`, `login.html`, `metrics.html`, `scanner.html`.
  - Service Worker Cache: `tlcs-website-cache-v6.0.0`.
  - Localization & Scanner Engines: `v6.0.0` in `localization.js` and `scanner.js`.
  - Package versions across all repositories: `6.0.0` in `Tv-Alert-Mobile/package.json` and `TLCS_Website_Deploy/package.json`.
  - Pine Script Indicator: `indicator('TLCS AIO INDICAOR v6.0', ...)` in `TV Indicator/TLCS_Live_Pivot_Alerts.pine` and `TV_Indicator_Full_Code.txt`.

## Version 3.0: Platform Baseline & Information Architecture
- **Version 3.0 Platform Baseline**: The system infrastructure (Mobile Next.js PWA, Web Dashboard, and Netlify background workers) was historically standardized to Version 3.0.
- **Extreme Reversal Multi-Platform Screener Parity**: Extreme Reversal trades (`LONG EXTREME REVERSAL` / `SHORT EXTREME REVERSAL`) are fully recognized and filtered across all surfaces:
  - **Mobile Terminal (`page.tsx`)**:
    - `signalCategories` in 7-Day Screener Matrix (`id: 'EXTREME_REV'`, matching `EXTREME` and `REVERSAL`).
    - `parameterCategories` in HUB Alerts Dashboard (`id: 'EXTREME_REVERSAL'`).
    - `StrategyBadge`: 🔥 `Flame` icon with Fuchsia styling (`text-fuchsia-400 bg-fuchsia-500/10 border-fuchsia-500/30`).
    - Interface Type Safety: `Signal` interface strictly includes `trade_id?: string;`, `stop_loss?: number;`, and `entry_price?: number;` to ensure strict TypeScript compilation during Netlify CI builds.
  - **Web Dashboard (`dashboard.html` & `screener.js`)**:
    - `signalCategories` in 7-Day Screener Matrix (`id: 'EXTREME_REV'`).
    - Scan key extraction fallback: `r.extRev || (r.bExt ? 'Bullish' : r.sExt ? 'Bearish' : 'NONE')`.
  - **Backend Webhook Scanner Parsing (`process-webhook-background.js`)**:
    - Format 1 (7-Day Matrix): extracts `dayItem.bExt` -> `extRev: 'Bullish'` and `dayItem.sExt` -> `extRev: 'Bearish'`.
    - Format 2 (SessionOpenMatrix): extracts `sigs.bullExt || sigs.bullExtRev` -> `extRev: 'Bullish'` and `sigs.bearExt || sigs.bearExtRev` -> `extRev: 'Bearish'`.
- **Global Version 3.0 Branding**:
  - Mobile terminal header: `TLCS TERMINAL v3.0`.
  - SIEM app init log: `Terminal V3.0 initialized`.
  - Daemon status pill: `Active Daemon v3.0`.
  - Web footers & script cachebusters: `v3.0` / `?v=3.0`.
  - Package versions across all projects: `3.0.0`.

## Version 5.0: Platform Baseline & Day Type Indicator Architecture
- **Version 5.0 Platform Baseline**: The Pine Script indicator infrastructure (`TLCS AIO INDICAOR v5.0`), standalone text backups (`TV_Indicator_Full_Code.txt`), and trading engines are standardized to Version 5.0.
- **Zero DEBUG Guarantee**:
  - The Day Type (`mX`), Opening Bias (`dX`), and Institutional Bias (`c1`) ternary logic must never surface `"DEBUG"` on chart displays, labels, or webhook dispatches.
  - The on-chart table displays buffered persistent variables (`dX_message`, `mX_message`, and `c1_message`) initialized via `var string`.
  - The `mX_message` and `c1_message` update ladders specifically check for canonical status strings (for `c1_message`: `CONFIRMED \n BULLISH`, `CONFIRMED \n BEARISH`, `REJECTED \n BULLISH`, `REJECTED \n BEARISH`, `SIDEWAYS`, `SIDEWAYS/ BREAKOUT`, `BREAKOUT`). Whenever price fluctuates inside the CPR (`close < DTc and close > DBc`), `c1_message` updates to `"WATCH"`. Because there is no assignment branch for `"DEBUG"`, `mX_message` and `c1_message` are immune to transient bar-state fallthroughs and always maintain the verified active status.
- **Single Global Declaration Mandate (CE10095 Prevention)**:
  - `dX_message`, `mX_message`, `c1_message`, `dX_col`, `mX_col`, and `c1_col` must be declared exactly ONCE in the global scope (lines 812–817).
  - Redundant or duplicate re-declarations (e.g., downstream in section 5) are strictly prohibited to prevent Pine Script compiler error `CE10095`.
- **Responsive Table Header Alignment & Typography Standard**:
  - The top header table (`tbl_bias`) must strictly adhere to the following alignment and sizing standard:
    - **Leftmost Text (`dX_message`)**: Right-aligned (`text_halign = text.align_right`, `text_size = size.tiny`).
    - **Middle Text (`c1`)**: Centered and tiny (`text_halign = text.align_center`, `text_size = size.tiny`).
    - **Rightmost Text (`mX_message`)**: Left-aligned (`text_halign = text.align_left`, `text_size = size.tiny`).
- **Pine Script v6 Bold Formatting Parameter Rule**:
  - In Pine Script v6 (`//@version=6`), bold formatting on table cells or labels must strictly use the named parameter syntax: `text_formatting = text.format_bold`.
  - Unnamed positional arguments following named arguments are forbidden by the Pine compiler (`CE10157`).

## Layout Integrity & Zero Overlap Mandate
- **ZERO UI / TEXT OVERLAPPING**: No text, badges, headers, summary rows, or navigational chrome may ever visually collide, truncate unpredictably, or overlap anywhere across the web and mobile applications:
  - **Bottom Navigation Clearance**: All main terminal scrolling containers (`page.tsx`) must strictly feature `pb-20 sm:pb-24` and `min-h-0` flex bounding to guarantee bottom table rows, status pills, and summary cards never scroll beneath or get obscured by floating bottom tab bars.
  - **Horizontal Table Column Integrity**: Data tables on mobile with high column density (such as the Markets performance table) must be wrapped inside responsive horizontal scroll containers (`overflow-x-auto hide-scrollbar w-full`) with a defined minimum inner width (e.g., `min-w-[520px]`).
  - **Summary Row Spacing & Zero Truncation**: Table summary rows displaying both label (`ALL` or filtered market name) and metrics must merge label and count columns (e.g., `col-span-2 flex justify-between`) and omit redundant symbol prefixes (such as `∑`) to prevent horizontal text collision or ellipsis truncation.
  - **Equalized Section Heading Typography Mandate**: Major section headings across all mobile terminal tabs (specifically `TODAY'S SIGNAL PERFORMANCE`, `LIVE OPPORTUNITIES DASHBOARD`, and `TRADE FILTERS`) must maintain strictly equal typography:
    - Heading tag & font sizing: `h2` with `text-xl sm:text-2xl font-bold italic tracking-tighter uppercase leading-[1.1] text-primary flex items-center gap-2`.
    - Section Icon parity: Accent-colored icon (`text-accent shrink-0` with `size={22}`) paired directly with heading title.
    - Subtitle formatting: `text-[10px] sm:text-[11px] font-mono font-bold text-dim uppercase tracking-wider block mt-1`.
    - Centered miniature captions (`h3 text-xs sm:text-sm tracking-widest`) are strictly prohibited for top-level operational sections.

## Strict Netlify Hosting & Single Infrastructure Rule
- **NETLIFY ONLY**: The entire system infrastructure (Web Dashboard, Mobile App backend endpoints, Netlify background workers, and Telegram dispatchers) is hosted **EXCLUSIVELY on Netlify** (`thelioncapitalsolutions.com`).
- **NO VERCEL DEPLOYMENTS EXIST**: Do NOT reference, configure, or troubleshoot Vercel hosting, Vercel routes, or Vercel environment variables. All backend functions (`process-webhook-background.js`, `test-telegram.js`, `cron-heal-outcomes.js`) run as Netlify functions on Netlify servers.

## Market-Wise Telegram Channel Routing (Active Trades Only)
- **MARKET-WISE ROUTING**: Telegram channel notifications are distributed dynamically based on the market category of the symbol (NIFTY, MCX, NYMEX, Crypto, Forex, World Indices). The backend resolves the market and looks up the corresponding environment variable for the Chat ID (e.g., `TELEGRAM_CHAT_ID_NIFTY`, `TELEGRAM_CHAT_ID_CRYPTO`, etc.).
- **ACTIVE TRADES ONLY (No Active Limits)**: Telegram alerts must **NEVER** fire for unexecuted limit orders (`ACTIVE LIMIT` / `OPEN`). Telegram alerts fire **ONLY** when a limit trade actually fills and transitions to a **LIVE ACTIVE** executed trade (`⚡ TRADE ACTIVE`), or when an active trade updates trailing stop / closes (`TARGET` / `SL`).

## DhanHQ Black Box & Shadow Signals Zero-Ghost Invalidation Mandate
- **ZERO GHOST POLICY PARITY**: Just like TradingView signals in `signals` (where invalidated limit orders are hard-deleted via `.delete().eq('id', ...)` in `process-webhook-background.js`), DhanHQ Black Box signals (`shadow_signals`) MUST immediately be hard-deleted upon invalidation or expiry.
- **Immediate Invalidation Gating**:
  - For unexecuted LONG limit orders: If the candle's touch-point/wick breaks the stop loss (`latestCandle.low <= stopPrice`), the pending limit order is invalidated immediately. The backend scanner (`dhan-scanner-background.js`) and engine (`shadow_pipeline.py`) must call `.delete().eq('id', trade.id)` rather than setting status to `CANCELLED`.
  - For unexecuted SHORT limit orders: If the candle's touch-point/wick breaks the stop loss (`latestCandle.high >= stopPrice`), the pending limit order is invalidated immediately and hard-deleted.
  - Zero-ghost gating must evaluate the stop breach BEFORE checking whether `low <= entryPrice` or `high >= entryPrice` to ensure a candle that plunges straight through SL never fills the trade.
- **Market Close Expiry Purge**:
  - At market close (`sweepMarketCloseExits` or `exit_all_live_trades_at_market_close`), unexecuted limit orders must be hard-deleted via `.delete()` from `shadow_signals`. Only executed live trades receive market close/EOD exits.
- **Frontend Active Signal & Limit Filtering**:
  - In `page.tsx` and all dashboards, unexecuted limit orders must never be treated as executed live trades simply because `updated_at` exists in the database. Use `isExecutedTrade(s)` to strictly check for `TRADE ACTIVE`, `⚡`, `real_entry_time`, or `TradeFill`.
  - Unexecuted limit orders outside active session hours or invalidated must never be displayed in active counts (`dhanActiveLimitsCount`), `HUB Alerts Dashboard`, or active signal feeds.

## DhanHQ Live Feed API & Parity Audit Matching Standards
- **DhanHQ API v2 Unnested Payload Handling**: DhanHQ v2 endpoints (`/v2/charts/intraday`) return OHLC arrays directly on `res.data` (`res.data.open`, `res.data.high`, etc.), not wrapped under `res.data.data`. All background scanners (`dhan-scanner-background.js`) and engines (`dhan_feed.py`) must parse `(res.data && res.data.data && res.data.data.open) ? res.data.data : (res.data && res.data.open ? res.data : null)` to guarantee that real live candles are ingested without silent fallback failures.
- **Intraday Bar Aggregation for Daily Levels**: Since `/v2/charts/historical` returns 400 for certain equity security IDs, daily high, low, and close levels are derived by aggregating completed 15-minute intraday bars grouped by calendar date (`YYYY-MM-DD`). Fallback to synthetic constants (e.g. `1500.0` or `1527.75/1478.25`) is strictly prohibited. If live candles cannot be retrieved, the engine returns `null` and skips the symbol cleanly.
- **Session-Aware 1-to-1 Parity Audit Telemetry**:
  - In `page.tsx`, signals between TradingView and Black Box Shadow engines must be matched using session-aware, 1-to-1 matching.
  - Matches must be bounded to the same trading day (IST) or within 4 hours (`deltaSec <= 14400`), matching exact normalized symbols (`replace(/^NSE:|^MCX:/, '').replace(/1!$/, '')`) and strategy triggers (`tvType === bbType`).
  - Matched Black Box IDs are tracked via a `Set` to prevent cross-day duplicate comparisons.
  - Dynamic status indicators in the Parity Audit screen must dynamically display `PASS` (≥99.0%), `EVAL` (≥90.0%), or `AUDIT` (<90.0%) with corresponding semantic badge colors.

## DhanHQ Data Restriction & Feed Stall Mandate (DH-902 & New vs Existing Trades)
- **NEW TRADE RESTRICTION ONLY**: Any DhanHQ Data API restriction (such as HTTP 451 `DH-902: Unsubscribed Data API`, rate limits, or session cutoffs like 14:00 NSE / 22:00 MCX) applies strictly and exclusively to considering and generating **NEW trades**.
- **EXISTING TRADES JOURNEY PRESERVATION**: Existing trades already entered / active (`status` = `⚡ TRADE ACTIVE`, `real_entry_time` populated, or limit filled) MUST continue their complete lifecycle journey without interruption until their natural, verified exits (`Hit Initial SL`, `Trailing SL`, `EMA Exit`, or `EOD Exit`). They must NEVER be abandoned, stalled, or left in an active state indefinitely due to a data feed restriction.
- **DECOUPLED POSITION MANAGEMENT**: Scanners and background workers (`dhan-scanner-background.js`, `shadow_pipeline.py`) must decouple open trade lifecycle management from new candidate scanning. Position management MUST execute first and independently. If live candle fetching fails or is restricted (DH-902), the engine must monitor open positions via standard DhanHQ Market Quote / LTP API (`/v2/marketfeed/ltp` or `/v2/marketfeed/quote`) or execute session EOD closure.
- **EOD MARKET CLOSURE GUARANTEE**: Any executed trade remaining active at market session close (15:30 IST for NSE, 23:30 IST for MCX) MUST be closed deterministically as `EOD Exit` with exact percentage calculation (`exact_pct`). Pending unexecuted limit orders must be hard-deleted (Zero-Ghost policy).
- **FRONTEND ACTIVE VS LIMIT SEPARATION**: In the HUB Alerts Dashboard and active counters, ONLY genuinely executed live trades (`isLiveTrade`) may be displayed. Pending unexecuted limit orders must never be displayed in the active trades table or decorated with `⚡`.

## Exit Categorization (Rigid vs Dynamic Exits)
- Do NOT bucket trades into static levels (e.g., "TP3" or "TP4") based on the highest level they *touched*. This corrupts the data because it hides the actual realized exit.
- A trade belongs in a `TP` bucket ONLY if it *actually closed* at that exact level (e.g., via a limit order, or a step-based trailing stop that precisely locked in that previous level).
- For arbitrary, continuous trailing stops that close between defined levels, do NOT mathematically guess the closest level. The Pine Script should explicitly send `"status": "Trailing Stop"`.
- Both the Web and Mobile UIs have a dedicated `TRAIL` (or `Trailing Stop`) bucket to correctly categorize these dynamic, arbitrary exits without polluting the fixed `TP` buckets.
- **Strict Level vs Outcome Alignment**: If `resolveOutcome(s) === 'LOSS'` (or `exact_pct < 0`), the trade level label MUST NEVER display `TP1`, `TP2`, `TP3`, or `TP4` (even if TradingView payload sent a mismatched `"Completed TP4"` string). If `resolveOutcome(s) === 'LOSS'`, the level label MUST be `SL` (or `EMA`/`DIV`/`EOD`). Conversely, if `resolveOutcome(s) === 'WIN'` (or `exact_pct > 0`), the level label MUST NEVER display `SL` or `B/E`. (Winning trades that hit a breakeven trailing stop should be labeled as `TRAIL`). Level resolution functions (`getExitLevel`, `getDisplayExitLevel`, `outcomePill`) must enforce canonical outcome validation.
- **Pre-Generated Take Profit Priority over EMA Exits**: For winning trades, when TradingView triggers an EMA exit, the application checks if the `exit_price` matches a pre-generated TP level (`TP4`, `TP3`, `TP2`, `TP1`) within the $\pm 0.2\%$ proximity window. If matched, the exact exited level MUST be denoted (e.g. `TP3`, `TRAIL (TP3)`). ONLY when a winning trade exits on dynamic EMA without matching any pre-generated TP level may it be shown as `EMA`.
- **Pre-Defined Limit Level Binding & Deterministic Exit Verification**:
  - **Immutable Pre-Defined Limit Levels**: At signal genesis (limit order creation), all structural levels (`entry_price`, `stop_loss`, `tp1`, `tp2`, `tp3`, `tp4`) are mathematically calculated by the indicator engine and permanently locked into the Supabase database columns on that trade row.
  - **Ground Truth Exit Verification**: When a trade exits, the system never generates or guesses arbitrary levels. Comparing `exit_price` against `s.tp1`, `s.tp2`, `s.tp3`, and `s.tp4` is a direct binding check back to the trade's own pre-defined database columns created at inception.
  - **Zero Heuristics & Deterministic Resolution**: If `exit_price` equals `1.15686`, matching against `s.tp3 (1.15686)` directly links the executed exit to the original pre-defined `TP3` limit column. This removes all external string ambiguities (e.g. generic `TARGET` webhooks or trailing stop triggers) and guarantees that the trade card, badges, and analytics reflect the exact pre-defined target tier with 100% mathematical fidelity.
- **Post-TP4 Trailing Stop Hierarchy**: Once TP4 is reached, the trailing stop is locked at TP3 (`trade.tp3Level`). If price pulls back and hits that stop loss, it evaluates cleanly to `Hit TP3 Trailing`. If price crosses the active EMA before hitting TP3, it evaluates to `Hit EMA`. If closed at regular session end, it evaluates to `EOD Exit`.

## Symbol Normalization and Market Categorization
- ALWAYS normalize symbol names before performing market category checks (e.g., strip exchange prefixes like `NSE:`, `TVC:`, and continuous suffix `1!`). Use the normalized/cleaned symbol for list-based matching.
- Multi-market overlap: Some symbols (such as indices like `NIFTY`) theoretically belong to multiple categories (e.g., domestic equities and world indices). However, to avoid double-counting, ALWAYS assign a trade to exactly ONE primary category (e.g. by using the `getMarket` function and strictly filtering by `getMarket(s) === m.id`). Do NOT populate a single trade into multiple tabs simultaneously.

## Strict Bias and Day Type Parsing
- Prioritize keys sent by the TradingView indicator (`opening_bias` and `day_type`) on the backend and frontend. NO artificial or fictitious guesswork is permitted as a fallback on the website or the mobile application. Rely exclusively on the alert JSONs. Do not implement scripts (like `fetch-tv-fallback`) or perform lookups on previous signals to inject missing values.
- Only apply cosmetic label replacements on the frontend UI:
  - Map `"Double Distribution"` to `"DD"` (and `"Double Distribution Trend"` to `"DD Trend"`) to match the dashboard conventions.
- Maintain column sizing for table containers (`min-width: 180px` for Bias and `min-width: 160px` for Day Type) on the scanner pages to prevent longer text labels from truncating or wrapping.

## Strict Prohibition on Scanner & Day Type Name Alterations
- **NEVER** introduce extra, fictitious, or variant terminology (e.g. `"Failed Breakout"`, `"Retest"`, `"Fade"`, `"Continuation"`) into scanner headers, subtitles, card descriptions, or table labels.
- The ONLY valid, canonical names for Day Type Blueprints and Sequences across the entire Web & Mobile platform are:
  - **Day Type Blueprints**: `Rejection Day Blueprint`, `Absorption Day Blueprint`, `Failed New High/Low Blueprint`, `Outside Day Blueprint`, `Stop Run Day Blueprint`.
  - **Trade Sequences**: `Rejection Day Sequence`, `Stop Run Sequence`, `Failed Absorption Sequence`, `Accumulation / Distribution Sequence`.
- Always keep the original names strictly intact without any alterations or variations.


## Global Market Symbols Memory
This is the definitive truth for symbol-to-market mappings. ALWAYS refer to these sets when categorizing markets or setting up filters.
- **nifty**: ADANIENT, ADANIPORTS, APOLLOHOSP, ASIANPAINT, AXISBANK, BAJAJ-AUTO, BAJAJFINSV, BAJFINANCE, BHARTIARTL, BPCL, BRITANNIA, CIPLA, COALINDIA, DIVISLAB, DRREDDY, EICHERMOT, GRASIM, HCLTECH, HDFCBANK, HDFCLIFE, HEROMOTOCO, HINDALCO, HINDUNILVR, ICICIBANK, INDUSINDBK, INFY, ITC, JSWSTEEL, KOTAKBANK, LT, LTIMindtree, M&M, MARUTI, NESTLEIND, NTPC, ONGC, POWERGRID, RELIANCE, SBILIFE, SBIN, SHRIRAMFIN, SUNPHARMA, TATACONSUM, TATAMOTORS, TATASTEEL, TCS, TECHM, TITAN, ULTRACEMCO, WIPRO
- **mcx**: ALUMINIUM, ALUMINIUMM, COPPER, COTTON, CRUDEOIL, CRUDEOILM, GOLD, GOLDM, GOLDPETAL, LEAD, LEADMINI, MENTHAOIL, NATURALGAS, NATURALGASM, NICKEL, NICKELMINI, SILVER, SILVERM, SILVERMIC, ZINC, ZINCMINI
- **nymex**: CL, GC, HG, HO, NG, PA, PL, RB, SI
- **crypto**: ADAUSDT, APTUSDT, ARBUSDT, ATOMUSDT, AVAXUSDT, BCHUSDT, BNBUSDT, BTCUSDT, DOGEUSDT, DOTUSDT, ETHUSDT, FILUSDT, ICPUSDT, LINKUSDT, LTCUSDT, NEARUSDT, POLUSDT, SHIBUSDT, SOLUSDT, STXUSDT, TONUSDT, TRXUSDT, UNIUSDT, XLMUSDT, XRPUSDT
- **forex**: AUDCAD, AUDINR, AUDJPY, AUDNZD, AUDUSD, CADJPY, EURAUD, EURCAD, EURCHF, EURGBP, EURINR, EURJPY, EURUSD, GBPAUD, GBPCAD, GBPCHF, GBPINR, GBPJPY, GBPUSD, JPYINR, NZDUSD, USDCAD, USDCHF, USDINR, USDJPY
- **world**: AU200, DE40, EU50, FR40, HK50, JP225, NAS100, SPX500, UK100, US2000, US30, NDQ, NDX, NQ, US100, SPX, DJI, RUT, UKX, DAX, CAC40, SX5E, NI225, HSI, XJO (Note: NDQ / Nasdaq is strictly a World Index, NEVER an Indian stock/equity)

## Supabase Metadata Stringification
- Supabase sometimes returns the `metadata` JSONB column as a raw stringified JSON string instead of an object on the frontend.
- When retrieving `metadata` anywhere on the frontend (e.g. `s.metadata.exact_pct`, `s.metadata.day_type`, `s.metadata.opening_bias`), you MUST defensively parse it first.
- ALWAYS use this pattern before accessing keys inside metadata:
  ```javascript
  let meta = s.metadata || {};
  if (typeof meta === 'string') {
      try { meta = JSON.parse(meta); } catch(e) { meta = {}; }
  }
  ```
- Failure to do this will cause silent UI failures (e.g. Day Type and Bias fields turning blank or into `--`) and calculation fallback errors.
## Safe Date Parsing and Formatting
- Always sanitize timestamps before parsing them or passing them into `Intl.DateTimeFormat`.
- If a Date object is instantiated from an empty, null, or corrupted string, it becomes an `Invalid Date`.
- Passing an `Invalid Date` to `Intl.DateTimeFormat.formatToParts()` causes a fatal `RangeError: Invalid time value` that halts all Javascript execution on the page and causes silent UI hangs (like getting stuck on "Analyzing..." loaders).
- Always safeguard against this by verifying the validity of the Date object immediately:
  ```javascript
  let sigTime = new Date(s.created_at);
  if (isNaN(sigTime.getTime())) return false; // Or provide a safe default
  ```

## Supabase v2 Javascript Client Syntax
- When building queries using the Supabase Javascript client, you MUST place `.select()` BEFORE any filter methods (like `.eq()`, `.gte()`, `.ilike()`, etc).
- Incorrect: `client.from('table').gte('column', value).select('*')` (Will throw `TypeError: client.from(...).gte is not a function`)
- Correct: `client.from('table').select('*').gte('column', value)`
- This is a strict requirement of the PostgREST query builder in Supabase JS v2.

## Web Parameter Matrix & Time Boundaries
- All daily parameter performance matrices on web and mobile MUST use the strict 0 Hrs local day boundary (`new Date(now.getFullYear(), now.getMonth(), now.getDate()).getTime()`). Never use UTC ISO string splitting (`toISOString().split('T')[0]`) which misaligns timezone shifts. Web matrix loaders MUST implement client-readiness retry loops to prevent race conditions during initial page load.

## Version 3.0: Platform Baseline & Extreme Reversal Screener Architecture
- **Version 3.0 Platform Baseline**: The system infrastructure (Mobile Next.js PWA, Web Dashboard, and Netlify background workers) is standardized to Version 3.0.
- **Extreme Reversal Multi-Platform Screener Parity**: Extreme Reversal trades (`LONG EXTREME REVERSAL` / `SHORT EXTREME REVERSAL`) are fully recognized and filtered across all surfaces:
  - **Mobile Terminal (`page.tsx`)**:
    - `signalCategories` in 7-Day Screener Matrix (`id: 'EXTREME_REV'`, matching `EXTREME` and `REVERSAL`).
    - `parameterCategories` in HUB Alerts Dashboard (`id: 'EXTREME_REVERSAL'`).
    - `StrategyBadge`: 🔥 `Flame` icon with Fuchsia styling (`text-fuchsia-400 bg-fuchsia-500/10 border-fuchsia-500/30`).
    - Interface Type Safety: `Signal` interface strictly includes `trade_id?: string;`, `stop_loss?: number;`, and `entry_price?: number;` to ensure strict TypeScript compilation during Netlify CI builds.
  - **Web Dashboard (`dashboard.html` & `screener.js`)**:
    - `signalCategories` in 7-Day Screener Matrix (`id: 'EXTREME_REV'`).
    - Scan key extraction fallback: `r.extRev || (r.bExt ? 'Bullish' : r.sExt ? 'Bearish' : 'NONE')`.
  - **Backend Webhook Scanner Parsing (`process-webhook-background.js`)**:
    - Format 1 (7-Day Matrix): extracts `dayItem.bExt` -> `extRev: 'Bullish'` and `dayItem.sExt` -> `extRev: 'Bearish'`.
    - Format 2 (SessionOpenMatrix): extracts `sigs.bullExt || sigs.bullExtRev` -> `extRev: 'Bullish'` and `sigs.bearExt || sigs.bearExtRev` -> `extRev: 'Bearish'`.
- **Global Version 3.0 Branding**:
  - Mobile terminal header: `TLCS TERMINAL v3.0`.
  - SIEM app init log: `Terminal V3.0 initialized`.
  - Daemon status pill: `Active Daemon v3.0`.
  - Web footers & script cachebusters: `v3.0` / `?v=3.0`.
  - Package versions across all projects: `3.0.0`.

## "Today's Trades" and Scanner Time Boundaries
- ALWAYS use the `0 Hrs` strict local boundary (e.g. `startOfToday = new Date(now.getFullYear(), now.getMonth(), now.getDate()).getTime()`) to determine "Today's trades" across all dashboards, metrics, and scanners.
- Do NOT use `globalStartOfWeekISO` or arbitrary time-zone math when computing daily metrics or populating daily scanner lists.
- For AI Scanner pages specifically: they should strictly filter signals to `sigTs >= startOfToday`. Do not show past signals from earlier in the week.
- For active trades logic (dashboards/metrics): Yesterday's open trades must persist as open for today unless they are explicitly closed by their market close time. Always check `if (resolveOutcome(s) === 'OPEN') return true;` to ensure active trades from previous days are not prematurely hidden.

## resolveOutcome — Canonical Implementation (Read This Fully Before Touching resolveOutcome)

> **⚠️ CRITICAL REGRESSION HISTORY — This bug has been fixed and re-broken multiple times. Read before making any change.**
>
> The root cause of every regression: `exact_pct` math was checked **after** keyword string matching. The words "B/E" and "SL" in status strings hijacked the outcome before the math was ever evaluated:
> - `"Hit B/E"` → keyword check returns `BREAKEVEN` — even though `exact_pct = +1.35%` (a WIN)
> - `"Hit Initial SL"` on a SHORT → keyword check returns `LOSS` — even though `exact_pct = +1.33%` (a WIN, since SHORT exit < entry)
>
> **The fix is permanent and must never regress: `exact_pct` math is ALWAYS checked FIRST, before any keyword string.**

### The One Canonical resolveOutcome (copy exactly to all 5 files)

This exact implementation MUST be used in **all five files**:
- `TLCS_Website_Deploy/trade-metrics.js` (as `window.resolveOutcome`)
- `TLCS_Website_Deploy/scanner.js`
- `TLCS_Website_Deploy/commodity-scanner.js`
- `TLCS_Website_Deploy/dashboard.html`
- `Tv-Alert-Mobile/src/app/page.tsx`

```javascript
function resolveOutcome(s) {
    if (!s) return 'OPEN';
    const st = (s.status  || '').toUpperCase();
    const o  = (s.outcome || '').toUpperCase();
    // Step 2: exact_pct is the SINGLE SOURCE OF TRUTH — check it BEFORE any keyword string.
    // This is mandatory. "Hit B/E" with +1.35% exact_pct is a WIN, not BREAKEVEN.
    // "Hit Initial SL" on a SHORT with +1.33% exact_pct is a WIN, not LOSS.
    let meta = s.metadata || {};
    if (typeof meta === 'string') { try { meta = JSON.parse(meta); } catch(e) { meta = {}; } }
    if (meta.exact_pct != null) {
        const pct = parseFloat(meta.exact_pct);
        if (!isNaN(pct)) {
            if (pct > 0)  return 'WIN';
            if (pct < 0)  return 'LOSS';
            return 'BREAKEVEN'; // pct === 0 is a genuine breakeven
        }
    }


    // Step 1: Hard-kill CANCELLED/UNKNOWN first — these are never WIN/LOSS
    if (o.includes('CANCEL') || st.includes('CANCEL') || st.includes('UNKNOWN') || o.includes('UNKNOWN')) return 'CANCELLED';
    // EXPIRED and COMPLETED with no exit → unexecuted limit orders → CANCELLED
    if ((st.includes('EXPIRED') || st.includes('COMPLETED')) && !s.exit_price) return 'CANCELLED';


    // Step 3: Keyword fallback — only reached when exact_pct is genuinely absent
    if (st.includes('ACTIVE') || o === 'OPEN' || st === 'OPEN') return 'OPEN';
    if (o === 'WIN'  || st.includes('WIN'))  return 'WIN';
    if (o === 'LOSS' || st.includes('LOSS')) return 'LOSS';
    // TRAIL with no exact_pct: genuinely ambiguous — do NOT assume WIN
    if ((st.includes('STOP') || st.includes('SL')) && !st.includes('TRAIL')) return 'LOSS';
    return 'OPEN'; // default: treat as still open
}
```

### What MUST NOT happen (these are the recurring regression patterns):
- ❌ `exact_pct` checked after `B/E` keyword → `"Hit B/E"` (+1.35%) becomes BREAKEVEN
- ❌ `exact_pct` checked after `SL` keyword → `"Hit Initial SL"` SHORT (+1.33%) becomes LOSS
- ❌ `TRAIL` keyword mapped to `WIN` → TRAIL with null exact_pct inflates win rate
- ❌ Locally redefining `resolveOutcome` inside inner functions in `trade-metrics.js` — creates divergent copies
- ❌ Using `o === 'CANCELLED'` instead of `o.includes('CANCEL')` — misses `outcome: 'CANCEL'` variant
- ❌ Checking `st.includes('CLOSED')` in the CANCELLED guard — `"Force Closed (Stale)"` is a real executed trade

### Self-Healing Architecture (never needs manual repair):
- `cron-heal-outcomes.js` runs every 30 minutes on Netlify and auto-corrects any row where `outcome` ≠ `exact_pct` math
- `AUTO_CORRECT_OUTCOME_TRIGGER.sql` contains a PostgreSQL trigger (apply once in Supabase SQL Editor) that enforces this at the database write level

## Terminology & Page Name Mappings (V3 Optimization Journey)
- **Website Navigation**:
  - `metrics.html` is referred to as the **AI Research** page.
  - `index.html` is referred to as the **AI Dashboard**.
  - `scanner.html` was previously the AI Scanner / Alerts Scanner.
- **Mobile App Tabs (`page.tsx`)**:
  - Dashboard Tab (`id: DASHBOARD`) is labeled as **HUB**.
  - Alerts Tab (`id: ALERTS`) is labeled as **LOGS**.
  - Analysis Tab (`id: ANALYSIS`) is labeled as **MARKETS**.
  - Insights Tab (`id: INSIGHTS`) remains **INSIGHTS**.
  - Analytics Tab (`id: ANALYTICS`) is labeled as **ANALYTICS**.
- **Scanners**:
  - `PIVOTBOSS COMBINED SCANNER` is renamed and strictly labeled as **TLCS DAY TYPE SCANNER**. It resides on the Web Dashboard and the Analytics tab of the Mobile App.

## Push Notification Dispatch Rules
- **Scanner Aggregation**: Scanners (e.g., TLCS Day Type Scanner) send bulk JSON array payloads. The Netlify `send-push-background` dispatcher MUST parse the array and aggregate active signals to send a single summarized push notification (e.g., "3 Blueprints detected..."). It MUST NOT iterate and fire individual push notifications for every symbol.
- **Empty Scanner Guard**: If a scanner payload arrives with 0 active blueprints, the `send-push-background` dispatcher must forcefully abort and skip sending any push notifications to prevent spam.
## Standard Strategy Filters
- The 6 standard strategy filters (`LONG MISSILE`, `SHORT MISSILE`, `LONG SCALP`, `SHORT SCALP`, `LONG LIGHTNING`, `SHORT LIGHTNING`) are permanently hardcoded in the INSIGHTS tab of the mobile app to ensure they remain visible even on days with 0 active trades.

## Strict Prohibition on Unilateral Logic & Fallback Changes (Zero Artificial Fallbacks Rule)
- **ZERO ARTIFICIAL / HEURISTIC FALLBACKS**: NEVER introduce artificial fallback logic, generic string catch-alls (e.g. `st.includes('TARGET')` mapping to TP1), or synthetic exit assumptions. Absolutely nothing beyond the user's explicit trade logic is permitted in the applications.
- **NO UNILATERAL HEURISTIC ADDITIONS**: Never add heuristic fallbacks without the user's explicit prior permission and knowledge. If data from the source is missing or ambiguous, fail gracefully or leave it blank, but do NOT write scripts or heuristics to arbitrarily guess values or map generic keywords to specific target tiers.
- **EXPLICIT TRADE LOGIC ONLY**: The application must strictly rely on:
  1. Exact mathematical level matching (`exit_price` compared directly with pre-generated `tp4`, `tp3`, `tp2`, `tp1` within $\pm 0.2\%$).
  2. The canonical, rigid Pine Script exit statuses (`Completed TP1..4`, `Hit Initial SL`, `Hit B/E`, `Hit TP1..3 Trailing`, `Hit EMA`, `Divergence Exit`, `EOD Exit`).
- Do NOT unilaterally alter established business logic, categorizations, or definitions without explicit prior approval from the user.
- If an optimization or feature request seems to require fundamentally changing how data is parsed, categorized, or handled, you MUST stop and ask the user for permission and explain the proposed architectural shift before writing any code.

## Hold Duration & "Real Trade" Timestamps
- When calculating Hold Duration or displaying timestamps on the UIs, NEVER base calculations strictly on the limit trade entry time (`signal_ts` or `created_at`). Always prioritize `metadata.real_entry_time` (the exact millisecond the limit order filled). Only fall back to `created_at` if `real_entry_time` is missing.
- For Exit times, prioritize `exit_at` or `updated_at`, but if a trade opens and closes in the exact same webhook (rendering `exit_at` missing/null), you MUST gracefully fallback to `real_entry_time` or `created_at` so that a valid 0-minute or <1m hold duration is calculated and exit dates are rendered instead of displaying `--`.

## Pine Script JSON & Exact Percentage Math (Version 1.1)
- Always enforce that Pine Script webhooks send clean numeric parameters (using `format.mintick` on all prices) and explicitly provide a `"trigger":"TradeClose"` property in the payload.
- The backend should strictly calculate percentages using pure entry/exit math. The backend must NEVER fall back to parsing legacy strings like `profit_pct` or `r_multiple` to mathematically determine an exit price. The Pine Script must bear the sole responsibility of transmitting explicit levels.

## Late Fill & EOD Trailing Exit (TP1 Force)
- Limit signals filled within the last 2 hours of the regular market session (`time_close("D", session.regular) - time <= 7200000`) must be explicitly tagged as a "Late Fill".
- Late fills forcefully exit 100% of their remaining position at TP1.
- Standard and EMA Trailing stop mechanisms must be unconditionally disabled for Late Fill trades to prevent unpredictable overnight gap exposure.

## Intra-Candle Reversal Safeguard (Darth Maul Rule)
- When TP1 is hit within the current candle (`justHitTP`), the engine immediately moves the SL to breakeven.
- To avoid Pine Script's inherent intra-candle high/low ambiguity, the script must check the candle's `close` price against the new breakeven SL (instead of checking `low` or `high`).
- If the candle wicks TP1 and violently reverses to close below breakeven on the exact same bar, the engine forcefully terminates the trade.

## Granular Exit Labeling & Canonical finalizeTrade Block
- The Pine Script must definitively label the specific mechanism of exit in the `status` string instead of a generic "Hit SL".
- The string should be mapped to precise conditions: e.g., `"Hit Initial SL"`, `"Hit B/E"`, `"Hit TP1 Trailing"`, `"Hit TP2 Trailing"`, `"Hit TP3 Trailing"`, `"Trailing Stop"`, `"Hit EMA"`, `"Divergence Exit"`, `"EOD Exit"`, `"Cancelled"`, or `"Completed TP1/2/3/4"`. 
- This removes all ambiguity on the backend and ensures that the exact reason for the mathematically derived WIN/LOSS/BREAKEVEN categorization is explicitly recorded and displayed in the UI logs.
- **Canonical Pine Script `finalizeTrade` Implementation**:
  ```pine
  finalizeTrade(Settings settings, TradeLogic trade, string z1_zone, string dX, string mX, string d1_message) =>
      string _outcome = 'Unknown'
      if not trade.hasHitEntry
          _outcome := 'Cancelled'
      else if trade.slTriggered
          if trade.tp4Triggered
              _outcome := 'Hit TP3 Trailing'
          else if trade.tp3Triggered
              _outcome := 'Hit TP2 Trailing'
          else if trade.tp2Triggered
              _outcome := 'Hit TP1 Trailing'
          else if trade.tp1Triggered
              _outcome := 'Hit B/E'
          else
              _outcome := 'Hit Initial SL'
      else if trade.divExitTriggered
          _outcome := 'Divergence Exit'
      else if trade.emaExitTriggered
          _outcome := 'Hit EMA'
      else if trade.forceClosed
          _outcome := 'EOD Exit'
      else if trade.tp4Triggered
          _outcome := 'Completed TP4'
      else if trade.tp3Triggered
          _outcome := 'Completed TP3'
      else if trade.tp2Triggered
          _outcome := 'Completed TP2'
      else if trade.tp1Triggered
          _outcome := 'Completed TP1'
  ```

## Strict Prohibition on Artificial Logic (No Continuous Trailing SL)
- The system must remain utterly rigid. NEVER introduce artificial backend logic to forcefully overrule definitively granular Pine Script strings (e.g., `"Hit B/E"`, `"Hit TP1 Trailing"`).
- The exact mathematical percentage (`exact_pct`) is ONLY to be used as a backend fail-safe fallback for ambiguous labels.
- **Continuous Trailing SL Deprecation**: The strategy engine permanently relies on mathematically exact rigid levels (Breakeven, TP1, TP2, TP3) or the EMA boundary. The "Standard Distance-Based Trailing SL" block (`trailLevel := high - trailRange`) has been permanently deleted from the Pine Script architecture and should not be reintroduced.

## Trade Distribution Statistical Bell Curve Architecture
- **Canonical Ordering**: The Trade Distribution chart (on `Tv-Alert-Mobile/src/app/page.tsx` and `TLCS_Website_Deploy/blog.html`) must display trade returns as a statistical **Bell Curve** (`/\` shape) centered around the transition boundary between losses and wins.
- **Sorting Logic**:
  - **Losses (`lossTrades`)**: Sorted in ascending magnitude (`Math.abs(a) - Math.abs(b)`), starting with smallest losses on the far left tail and climbing steadily taller towards the central dividing axis.
  - **Wins (`winTrades`)**: Sorted in descending magnitude (`Math.abs(b) - Math.abs(a)`), starting with largest winners adjacent to the central dividing axis and tapering steadily down to smallest winners on the far right tail.
- **Fixed Central 50-50 Split Alignment**: To guarantee maximum visibility across mobile screens and all timeframe selections (`TODAY`, `WEEK`, `MONTH`, `QUARTER`, `YEAR`), the histogram is split into two symmetrical 50% halves with the central vertical dashed line fixed at the exact 50% horizontal center (`left: 50%`), perfectly aligning with the `₹0` / `0.00%` central X-axis boundary.
- **X-Axis Bounds**: Left tail displays `Min Loss`, center displays `0.00%` / `₹0`, right tail displays `Min Win`, with the inspection strip highlighting `↑ largest` winner and interactive hover inspections.

## UI Dynamic State Presentation
- **Active Trade Targets**: When a trade is `ACTIVE`/`OPEN` and has no exit price, the UI MUST NOT display a blank or `---` "EXITED AT" box. Instead, dynamically flip the box to display the upcoming Take Profit level (labeled "TARGET" in amber styling). It should only flip to a green "EXITED AT" box upon trade closure.
- **Risk to Reward Formatting**: The Risk:Reward ratio must always be suffixed with `R` (e.g., `2.00R`) across all UI elements, web dashboards, and mobile views. Never append a percentage `%` to a multiplier ratio.

## Strict Triple-Binding Protocol (`trade_id` + `entryTime` + `direction`) & Co-Existence
- **No Ambiguous Fuzzy Matching**: The backend must NEVER attempt to match or mutate an active trade using loose lookups (e.g. `.eq('symbol', symbol).in('status', ['OPEN', 'Active'])` alone). In multi-session, extended-hours markets (MCX, NYMEX, Forex, Crypto), market structure flips intraday. Opposite setups (`SHORT MISSILE` in morning, `LONG LIGHTNING` in evening) are completely independent and MUST co-exist without mutual interference.
- **Two-Attempt Lookup Pattern**:
  - **Attempt 1 (Exact Identity Anchor)**: Query `metadata->>trade_id = body.trade_id` (where `trade_id = {symbol}_{timestamp}_{type}`). Guarantees 100% deterministic 1:1 match.
  - **Attempt 2 (Strict Direction + Price + Time Anchor)**: If Attempt 1 yields nothing, query `symbol = resolved.symbol` AND `type ILIKE isLongStr%` (MANDATORY DIRECTION LOCK) AND `entry` within $\pm 0.2\%$ AND `signal_ts` temporal window.
- **Safe Fall-Through (Zero Overwriting Rule)**: If both attempts fail to find an open limit, the backend **NEVER mutates or overwrites an unrelated trade**. It cleanly falls through to INSERT a brand-new, independent trade row.
- **Immediate Hard-Deletion of Cancelled Limits**: Whenever an unexecuted limit order is invalidated or cancelled by Pine Script (`trigger: 'LimitCancel'` or `status: 'Invalidated'`), the backend immediately deletes the row (`.delete().eq('id', activeSignal.id)`). 0 ghost records are permitted to linger.

## Non-Destructive EOD & Stale Trade Sweep Rule (Strict Prohibition on Blanket Breakeven)
- **NEVER Mark Blanket Breakeven**: Setting `status = 'EOD Exit', outcome = 'BREAKEVEN', exit_price = entry` across stale or expired trades is STRICTLY PROHIBITED. Blanket breakeven erases genuine profits into 0.00%, erases genuine losses into 0.00%, and dilutes the total closed trades denominator (`wins.length / totalClosed.length`), corrupting Win Rate and Profit Factor.
- **Unexecuted Limits**: MUST be marked `status: 'CANCELLED', outcome: 'CANCELLED'` (or deleted). Because they never filled, they MUST NEVER enter the closed trade denominator.
- **Executed Active Positions**: The sweeper (`cron-eod-close.js`) and any manual cleanup SQL MUST compute the true mathematical percentage using the actual exit price (or `current_price` / trailing stop / market close):
  $$\text{exact\_pct} = \frac{\text{Exit} - \text{Entry}}{\text{Entry}} \times 100 \quad (\text{or } \frac{\text{Entry} - \text{Exit}}{\text{Entry}} \times 100 \text{ for SHORT})$$
  - If `exact_pct > 0.05%` $\rightarrow$ `outcome = 'WIN'` and `status = 'EOD Exit (TP1)'`
  - If `exact_pct < -0.05%` $\rightarrow$ `outcome = 'LOSS'` and `status = 'EOD Exit (SL)'`
  - Only if strictly near $0.00\%$ $\rightarrow$ `outcome = 'BREAKEVEN'` and `status = 'EOD Exit'`

## Universal Metric Sync & Mathematical Fallbacks (Web vs Mobile)
- **Supabase Query Integrity**: The Web Dashboard (`dashboard.html`) and external scripts (`trade-metrics.js`) MUST always strictly include all mathematical boundaries (`target`, `tp2`, `tp3`, `tp4`, `trail_sl`) in their `.select()` queries. Failing to fetch these fields completely destroys the Profit Factor fallback engine for legacy trades or trailing exits.
- **Universal Status Mapping**: Both the Mobile app (`page.tsx`) and the Web Dashboard (`dashboard.html`) must handle ambiguous statuses (e.g. `UNKNOWN`, `CANCEL`) perfectly identically. They must map to `CANCELLED` and be gracefully filtered out of closed trade metrics rather than breaking the state parser.
- **Strict Prohibition on UI Mathematical Fallbacks**: The UI must NEVER artificially deduce or invent an exit price (e.g. by pulling `trail_sl`, `stop`, or a `TP` target) if the `exit_price` column in the database is strictly null. The system must rely purely on empirical data recorded from the webhooks. If the exit price is missing, fail gracefully or leave it blank (e.g. `---`), but do NOT mathematically invent it.

## UI Persistent Market Rendering
- Dashboards and Web Scanners must persistently display all defined market categories (NIFTY, MCX, NYMEX, Cryptocurrency, Global Forex, World Indices) by default. 
- If a market has 0 active or closed trades for the day, the engine must NOT hide or skip rendering the section. It must gracefully render the UI with `0` or `--` metrics.

## Dynamic Payment Localization
- **International vs Domestic Gateways**: The website must dynamically display region-specific payment methods based on the visitor's IP location via `localization.js`. 
- **Indian Traffic**: Must see Razorpay Standard (Card/Intl) and Razorpay UPI buttons. PayPal buttons must remain strictly hidden.
- **International Traffic**: Must see Razorpay Standard (Card/Intl) and PayPal buttons. The script must explicitly hide UPI buttons.
- Pricing tables must automatically toggle between INR (`₹`) and USD (`$`) equivalents.

## Indicator Branding (V3 Standards)
- **Beginner Plan**: TLCS Standard Pivots Indicator
- **Pro Plan**: TLCS Day Type and Opening Bias Indicator
- **Premium Plan**: TLCS Live Alerts Indicator
- **Elite Plan**: TLCS Custom Alerts Indicator

## Pure Exit Level Badging (No Numeric Prices)
- The UI must strictly render the resolved **Level Label** (e.g. `TP1`, `TRAIL (TP2)`, `EOD`, `SL`) in the outcome badges next to the strategy name. 
- The UI MUST NOT dynamically deduce or append the exact numeric exit price (e.g. `64,416.14`) to the badge text under any circumstances. Stick strictly with level labels only.

## Strict UI Misleading Label Override
- When rendering legacy generic labels like `ACTIVE LIMIT`, `ACTIVE`, or `OPEN`, the UI MUST strictly override these if the trade definitively has a resolved outcome (WIN, LOSS, or BREAKEVEN).
- The `isMisleading` function must forcefully identify these legacy open labels as misleading if the underlying trade is closed, to ensure closed trades properly display `SL` or `B/E` instead of indefinitely hanging as `ACTIVE LIMIT`.

## Expired Limit Order Filtration & Unexecuted Close Fallbacks
- A Limit Order is distinctly defined as an `OPEN` trade that lacks an `updated_at` timestamp.
- Limit Orders from previous days MUST be aggressively purged from all active metrics (including `activeSignals`, `activeAlertLogs`, `todaySignals`, and website market snapshots).
- Failing to aggressively hide them causes an artificial inflation of "ACTIVE LIMITS" over time. The condition `!signal.updated_at && !isToday` MUST return false when filtering `OPEN` trades.
- **Unexecuted Closure Safety**: If an unexecuted Limit Order is manually closed, expired, or cancelled in TradingView (sending a TradeClose webhook with `status: 'CLOSED'`, `'EXPIRED'`, or `'COMPLETED'`), the backend webhook will NOT set `updated_at`. To prevent `resolveOutcome` from mathematically failing and categorizing these unexecuted closed trades as `'OPEN'` (which forces the UI to render them as `'ACTIVE LIMIT'`), the `resolveOutcome` engine MUST explicitly catch `'CLOSED'`, `'EXPIRED'`, and `'COMPLETED'` and aggressively fallback to returning `'CANCELLED'`.

## EOD, EMA, and Trail Mathematical Fallback
- Legacy trades or setups that exit via EOD (End of Day), EMA, or TRAIL exits do not inherently provide an `exit_price` or `exact_pct`.
- To prevent these trades from indefinitely hanging as `OPEN`, the `getExactPct` mathematical engine must explicitly check for `EOD`, `EMA`, and `TRAIL` within the status string and aggressively fall back to computing the exit percentage using `trail_sl` or `stop`.

## Strict Prohibition on Deduplication Logic
- Our application NEVER faces deduplication issues because every single trade is definitively time-bound.
- There is zero risk of duplication or new trades leading to the corruption of old trades.
- DO NOT artificially attempt to deduplicate limits, hide "ghost limits," or prune trades based on newer IDs or identical symbols. 
- The real root cause of "inflated Active Limits" comes from Unexecuted Closure Safety (failing to handle CLOSED/EXPIRED strings in `resolveOutcome`) and Market Closure Hiding (failing to prune `!updated_at` limit orders after 15:30 IST / 23:30 IST).

## Strict Timezone and Local 0 Hrs Boundaries (Split-Timezone Bug)
- When calculating `isThisWeek` or any daily/weekly boundaries, NEVER apply arbitrary isolated timezones (like `America/New_York` to US markets and `Asia/Kolkata` to Indian markets) within the same calculation loop.
- Doing so creates a "Split-Timezone Reality" on Monday mornings, where Indian markets correctly wipe their trades for the new week, while US markets erroneously retain all 110+ trades from the previous week, causing extreme distortions in Weekly Metrics.
- ALWAYS strictly enforce a universal local `0 Hrs` boundary (`startOfWeek = new Date(now.getFullYear(), now.getMonth(), now.getDate())`) for ALL markets to ensure the slate is wiped uniformly.

## Metric Protection via resolveOutcome (Mathematical Inflation Bug)
- When computing `Today's Profit Factor` or `Weekly Profit Factor`, NEVER iterate through trades and blindly group them into "Profits" or "Losses" purely based on the raw positive/negative sign of `getExactPct(s)`.
- A bugged webhook (e.g. a SHORT trade hitting a stop loss) will mathematically return a positive percentage (since Exit < Entry). If relying on raw math, this loss is instantly placed into the Profits bucket, massively inflating the overall Profit Factor (e.g. up to 14.07).
- ALL metric generators must strictly filter and group trades by calling `resolveOutcome(s) === 'WIN'` and `resolveOutcome(s) === 'LOSS'` FIRST, and only then applying `Math.abs(getExactPct(s))` to the appropriate numerator or denominator.

## UI Bifurcation (Filtering vs Badging)
- **Bucket Filtering:** `getExitLevel(s)` MUST strictly prioritize dynamic exits (`TRAIL`, `EOD`, `EMA`, `DIV`, `B/E`) over fixed Take Profit buckets (`TP1`, `TP2`, `TP3`, `TP4`). If a trade hits a trailing stop at TP2 or TP3, its bucket filter classification is rigorously **TRAIL**, ensuring it shows up when the user clicks the TRAIL filter.
- **UI Badging:** A separate `getDisplayExitLevel(s)` function MUST be used for generating the visual badge text (e.g., the badge next to the strategy name). This function extracts the *precise mathematical or mapped level* where the dynamic exit occurred.
- For trailing stops: If `status="Hit TP2 Trailing"`, the badge must render as **`TRAIL (TP2)`**. If `status="Hit TP3 Trailing"`, the badge must render as **`TRAIL (TP3)`**. If simply `"Trailing Stop"`, the badge renders as **`TRAIL`**.
- For EMA exits: If a winning trade triggers an EMA exit but `exit_price` matches a pre-generated TP level (`TP4`, `TP3`, `TP2`, `TP1`), the badge MUST denote the exact matched level (e.g. **`TP3`**). Only when no pre-generated TP level is matched does it display **`EMA`**.
- For EOD Exits: If `status="EOD Exit (SL)"`, the badge explicitly extracts and renders **`SL`**. For `"EOD Exit (TP1)"`, the badge renders **`TP1`**. If general EOD, renders **`EOD`**. The trade still fundamentally belongs to the EOD filter bucket.

- The EOD Cron job (`eod-close/route.ts`) must never rely on a narrow, strict array of status strings (`['Active', 'OPEN', 'Open', 'Limit Order Placed']`) to fetch unexecuted limit orders, because UI re-labeling or slight webhook variations (e.g. `status="ACTIVE LIMIT"`) will cause those trades to be completely ignored by the cron, permanently inflating active counts.
- The cron query must broadly fetch all potentially active signals by checking if `outcome` is `'OPEN'` (or null) or `status` contains 'active', 'limit', or 'open' (`.or('outcome.eq.OPEN,outcome.is.null,status.ilike.%active%,status.ilike.%limit%,status.ilike.%open%')`).
- Inside the cron loop, a rigorous local implementation of `resolveOutcome` must validate that the fetched trade is *genuinely* open before processing it. This prevents the cron from improperly forcing an `EOD Exit` onto a valid `TRAIL` trade that hasn't explicitly populated the outcome column yet.

## Webhook Timestamp Precision Mismatch (signal_ts Range Query)
- TradingView sends bar open timestamps as **whole-second Unix milliseconds** (e.g. `timenow = 1753023000000` → `"2026-07-20T18:30:00.000Z"`). However, the backend stores `signal_ts` with **sub-second precision** at the moment the webhook fires (e.g. `"2026-07-20T18:30:00.140+00:00"`).
- Using an exact `.eq('signal_ts', parsedEntryTs)` match will **always fail** in this scenario because `18:30:00.000` ≠ `18:30:00.140`.
- When the lookup fails, the Netlify background function inserts a **duplicate "Hit SL" row** instead of updating the open signal, leaving the original OPEN row permanently stuck as "ACTIVE LIMIT".
- **Fix:** ALL `signal_ts` matching in both the Next.js webhook (`route.ts`) and the Netlify background function (`process-webhook-background.js`) MUST use a **±5-second range query**:
  ```javascript
  const entryMs = new Date(parsedEntryTs).getTime();
  const tsStart = new Date(entryMs - 5000).toISOString();
  const tsEnd   = new Date(entryMs + 5000).toISOString();
  query = query.gte('signal_ts', tsStart).lte('signal_ts', tsEnd);
  ```
  This applies to both `TradeClose` and `TrailingSLUpdate` blocks in both webhook handlers.

## isOutcomeUpdate Must Inspect Status Keywords (Not Just trigger Field)
- The `isOutcomeUpdate` flag in `process-webhook-background.js` MUST NOT rely exclusively on `payload.trigger === 'TradeClose'` or `payload.action === 'EXIT'`.
- TradingView Pine Script alerts sometimes omit the `trigger` field entirely and only send `"status": "Hit SL"` or similar. If `isOutcomeUpdate` is false, the handler falls through to the **new-signal insert path**, creating a duplicate ghost row instead of updating the open signal.
- **Fix:** `isOutcomeUpdate` must also inspect `body.status` for close keywords:
  ```javascript
  const isCloseStatus = statusU.includes('SL') || statusU.includes('TP') || statusU.includes('STOP')
    || statusU.includes('TARGET') || statusU.includes('CLOSED') || statusU.includes('WIN')
    || statusU.includes('LOSS') || statusU.includes('B/E') || statusU.includes('BREAKEVEN')
    || statusU.includes('CANCEL') || statusU.includes('UNKNOWN');
  const isOutcomeUpdate = triggerU === 'TRADECLOSE' || actionU === 'EXIT' || triggerU === 'EXIT'
    || triggerU.includes('TP') || triggerU.includes('TARGET') || triggerU.includes('CLOSE')
    || (isCloseStatus && triggerU !== 'TRAILINGSLUPDATE');
  ```

## resolveOutcome Must Be Identical Across All Files
- The `resolveOutcome` function MUST be **bit-for-bit identical** across all five files.
- See **"resolveOutcome — Canonical Implementation"** section above for the exact code to copy.
- Key requirements enforced by the canonical version:
  - `o.includes('CANCEL')` not `o === 'CANCELLED'` (catches `outcome: 'CANCEL'` variant)
  - `exact_pct` math checked at Step 2, BEFORE keyword strings at Step 3
  - `st.includes('CLOSED')` is NOT in the CANCELLED guard ("Force Closed (Stale)" is a real trade)

## One-Time DB Cleanup for Timestamp-Mismatch Ghost Records
- When the timestamp mismatch bug produces stuck OPEN records alongside duplicate "Hit SL" rows, a targeted Python cleanup script must be run to:
  1. Fetch all OPEN signals with `updated_at: null` and `outcome: null`.
  2. For each, query same-symbol signals for a closed counterpart with the same direction, entry price (within 1%), and `signal_ts` within 10 seconds.
  3. If a match is found, update the OPEN row: copy `status`, compute `exact_pct` from entry/exit math, set `outcome`, `exit_price`, `exit_at`, and `updated_at`.
- This cleanup is a **backend database maintenance operation** — it does NOT violate the Strict Prohibition on Deduplication Logic, which applies only to frontend UI rendering.

## Universal Web & Mobile Metric Synchronization Rule
- Both the Web Dashboard (`dashboard.html`, `trade-metrics.js`) and Mobile App (`page.tsx`) read from the exact same Supabase `signals` table and MUST yield 100% identical metrics down to the second decimal place.
- **Supabase Query Boundary**: Both applications MUST fetch signals without applying restrictive `.gte('created_at', ...)` database query filters that omit trades updated/closed in the current window.
- **Deduplication & Time Binders**: Both applications MUST pre-filter signals using `isRealTrade(s)` (`entry > 0` and valid trade direction) BEFORE calling `dedupeSignals` to prevent non-trade records (pivots/logs with `entry=0`) from overwriting real trades. Both MUST use `getSignalTime(s)` logic (`exit_at` -> `updated_at` (for closed trades) -> `signal_ts` -> `created_at`).
- **Chronological Metrics Sorting**: Sequential calculations (`maxDrawdown`, `consecLosses`, equity curve) MUST sort closed signals using `getSignalTime(a).getTime() - getSignalTime(b).getTime()`, and MUST include a `created_at` tie-breaker (`aCreated - bCreated`) when exit timestamps match. When 100+ trades share identical batch update timestamps (`updated_at`), sorting without a tie-breaker leaves pre-grouped arrays (e.g. `[...wins, ...losses]`) in contiguous blocks, producing false 53+ consecutive loss streaks and false -13.85% drawdowns.
- **resolveOutcome Protection**: `resolveOutcome` MUST NOT contain `st.includes('CLOSED')` in its early `CANCELLED` return condition, as executed trades with status `"Closed"` or `"Force Closed (Stale)"` must resolve to WIN/LOSS via `exact_pct`.
- **Board Metrics Alignment**:
  - `CLOSED TRADES`: Represents `todayClosedSignals.length` (186 closed trades for today).
  - `WIN RATE`: `(todayWins / (todayWins + todayLosses)) * 100` (45.2%).
  - `PROFIT FACTOR`: `todayGrossProfit / todayGrossLoss` (0.19).
  - `WEEKLY TRADES`: `weeklyClosedSignals.length` (226 closed trades).
  - `WEEKLY SUCCESS`: `(weeklyWins / (weeklyWins + weeklyLosses)) * 100` (41.6%).
  - `WEEKLY PROFIT FACTOR`: `weeklyGrossProfit / weeklyGrossLoss` (0.19).
  - `TLCS WEEKLY EXPECTANCY`: Displays the Average Profit % (Avg Return per trade across all closed trades from all past periods till this moment, e.g. +0.54%).



## Pine Script Alert Payload Guarantee (Mandatory Entry Time Binding)
- **Hardcoded Timestamp Guarantee**: `entryTime` / `entry_signal_ts` is strictly hardcoded into every TradingView Pine Script alert payload for both entry and exit webhooks.
- Timestamp will **ALWAYS** be provided by the TradingView indicator payload on exit webhooks.
- Exit matching MUST unconditionally use `entryTime` (parsed as ms 13-digit or sec 10-digit Unix timestamp) combined with `entryPrice` as the primary, mandatory, deterministic time-binder.
- Because `entryTime` is always provided, exit signal resolution is 100% deterministic and unambiguous across all trades.

- When an exit webhook (e.g. `TradeClose` or `Hit SL`) fires, the backend MUST query for an active open signal.
- If NO active signal is found in the database, the handler MUST log a warning and return 200 OK without inserting a new row.
- **NEVER** insert a new signal row on exit webhooks when `activeSignal` is null. Inserting a new row on exit creates phantom duplicate trades with identical entry prices and entry times.

## Single Trade per Symbol at a Point in Time
- Per trading rules: It is acceptable to have multiple trades for a symbol over time across different sessions/candles, but **we cannot have multiple concurrent trades or duplicate cards for a single symbol at the exact same point in time**.
- On the frontend (`page.tsx` and `trade-metrics.js`), signal arrays MUST be deduplicated using `dedupeSignals` based on `(symbol, type, entryPrice, minuteKey)` so that duplicate signal entries or phantom rows for the same entry point are collapsed into a single card.
- On the backend, exit webhooks must never insert duplicate rows, and entry webhooks must not create concurrent active positions for the same symbol at the same time.

## resolveOutcome Must Not Hijack "CLOSED" or "FORCE CLOSED" Trades as CANCELLED
- Trades with status `"CLOSED"`, `"Trade Closed"`, `"Force Closed (Stale)"`, or `"Closed at TP1"` are valid executed closed trades, NOT cancelled trades.
- See the canonical `resolveOutcome` implementation above — the CANCELLED guard checks `EXPIRED` / `COMPLETED` only when `!s.exit_price`, protecting all genuinely-executed closed trades.

- `trade-metrics.js` MUST define exactly **one** `window.resolveOutcome` at the top of the file. All inner function scopes (inside `loadInsightsData`, `renderTodayMarkets`, `loadPerformanceStats`, realtime listener) MUST delegate to it with `const resolveOutcome = window.resolveOutcome;`.
- **NEVER** redefine `resolveOutcome` locally inside any inner function in `trade-metrics.js`. Every time a new inner definition is added, it becomes a separate copy that diverges from future patches.
- The canonical definition MUST use `o.includes('CANCEL')` (not `o === 'CANCELLED'`) to catch all cancelled outcome string variants.

## window.todayClosedSignals Must Contain Only Closed Signals
- `window.todayClosedSignals` (used by `renderTodayMarkets` in `trade-metrics.js`) MUST be assigned from the `todayClosed` array — which is filtered by `resolveOutcome(s) !== 'OPEN'`.
- NEVER assign `window.todayClosedSignals = todaySignals` (which includes OPEN trades). This mislabeling causes the markets grid to render active limit orders as if they are closed trades.

## globalStartOfWeekISO Must Be Built from Local Midnight Milliseconds
- The weekly boundary MUST be computed using `new Date(year, month, date + dist).getTime()` to obtain a strict local-midnight millisecond timestamp.
- NEVER call `.toISOString()` directly on a `Date` object after `setHours(0,0,0,0)` — for IST (+5:30) this pushes the UTC ISO string back by 5.5 hours, leaking data from the previous week into weekly metrics.
- Safe pattern:
  ```javascript
  window.globalStartOfWeekMS = (() => {
      const d = new Date();
      const dist = d.getDay() === 0 ? -6 : 1 - d.getDay();
      return new Date(d.getFullYear(), d.getMonth(), d.getDate() + dist).getTime();
  })();
  window.globalStartOfWeekISO = new Date(window.globalStartOfWeekMS).toISOString();
  ```

## Profit Factor MUST Use resolveOutcome, Not Raw exact_pct Sign
- When computing Profit Factor (both global and per-market/strategy breakdowns), trades MUST be bucketed using `resolveOutcome(s) === 'WIN'` and `resolveOutcome(s) === 'LOSS'`. The magnitude is then `Math.abs(getExactPct(s))`.
- **NEVER** use `if (getExactPct(s) > 0)` to determine profit vs loss. A SHORT trade hitting its stop loss produces a mathematically positive `exact_pct` (since exit < entry → `(e - ex)/e > 0`). Using raw sign grouping inflates Profit Factor to 14+ on days with SHORT SL exits.
- Correct pattern (applies to `page.tsx` global PF, `marketsStats` useMemo, and `strategyInsights` useMemo):
  ```javascript
  const out = resolveOutcome(s);
  const r = Math.abs(getExactPct(s) || 0);
  if (out === 'WIN') grossProfitR += r;
  else if (out === 'LOSS') grossLossR += r;
  ```

## isRealTrade Must Exclude EXPIRED / COMPLETED / CLOSED Status
- `isRealTrade` in `page.tsx` MUST check for `expired`, `completed`, and `closed` in the status field in addition to `cancel`, `invalid`, and `unknown`.
- Failing to exclude these causes limit orders that were expired or force-closed by TradingView to pass into all metric arrays, inflating Active Limits counts and corrupting win rates.

## getSignalTime Must Fall Back to updated_at for Stale-Sweeper Closures
- DB audit (July 21) confirmed that trades force-closed by the stale sweeper cron have `exit_at = NULL` and `signal_ts` from the previous day, but `updated_at` = today.
- These trades are invisible to today's metrics because `getSignalTime` falls through to `created_at` (yesterday), placing them outside the `startOfToday` boundary.
- `getSignalTime` MUST check `updated_at` as a fallback before `signal_ts` for CLOSED trades (i.e., trades where `resolveOutcome !== 'OPEN'`):
  ```javascript
  const getSignalTime = (s) => {
      if (s.exit_at) return new Date(s.exit_at);
      const out = resolveOutcome(s);
      if (out !== 'OPEN' && s.updated_at) return new Date(s.updated_at); // stale-sweeper closures
      if (s.signal_ts) { const ts = Number(s.signal_ts); return !isNaN(ts) && ts > 1e12 ? new Date(ts) : new Date(s.signal_ts); }
      return new Date(s.created_at);
  };
  ```

## Phantom "Hit SL" Duplicate Rows — DB Audit Findings (July 21)
- Live DB query on July 21 confirmed: **21 out of 26 closed trades** had `exit_at=NULL`, `updated_at=NULL`, `exact_pct=NULL`, `outcome=null` — only `status="Hit SL"` was set.
- These are phantom duplicate INSERT rows created when the backend `isOutcomeUpdate` check fails to recognize a close webhook, falling through to the new-signal INSERT path instead of UPDATE.
- Root cause: `signal_ts` precision mismatch (TradingView whole-second vs Supabase sub-millisecond). The range query fix (±5s) in `process-webhook-background.js` and `route.ts` is the permanent solution.
- Additionally: **65 OPEN signals ALL had `updated_at=NULL`** — confirming all 65 are unexecuted stale limit orders, not live trades.

## TRAIL Status Alone Must Not Return WIN
- In the keyword-fallback step of `resolveOutcome` (Step 3, only reached when `exact_pct` is null), TRAIL status MUST NOT be mapped to `'WIN'`.
- If `exact_pct` is null for a TRAIL exit, the outcome is genuinely ambiguous. Return `'OPEN'` so it is excluded from closed-trade metrics.
- See canonical implementation above: `return 'OPEN'` is the last line, TRAIL falls through to it.

## Strict Original Entry Baseline & Trailing SL Principles
- **Original Entry Baseline**: ALL trade percentage returns (`exact_pct`) across web dashboards, mobile applications, and backend webhooks MUST be calculated strictly using the **Original Entry Price** (`entry`).
- **LONG Trades**: `exact_pct = ((Exit Price - Original Entry Price) / Original Entry Price) * 100`
- **SHORT Trades**: `exact_pct = ((Original Entry Price - Exit Price) / Original Entry Price) * 100`
- **Trailed Levels Are Trigger-Only**: Trailing stop levels (`trail_sl` or `stop`) are exclusively used as dynamic execution boundaries to determine when a position should close. Trailed levels MUST NEVER be used as the denominator or baseline price for P&L percentage math.
- **Breakeven Exit Clarification**: Moving a Stop Loss to Breakeven sets the exit price equal to the Original Entry Price (yielding `0.00%`). A trade is categorized as `BREAKEVEN` only if price actually returns to and closes at that exact entry level after hitting TP1. On trading sessions where positions either reach targets (e.g. TP1) or hit initial SLs without returning to entry, 0 trades will exit at Breakeven, which is normal and mathematically sound.

## Today's Market Guidance & Terminal UI Render Guarantee
- **Async Function Declaration**: Function `window.renderTodayMarkets` in `trade-metrics.js` MUST be declared as `async function` (`window.renderTodayMarkets = async function(stats, container)`). Omitting `async` while using `await` inside the body causes a fatal JavaScript `SyntaxError` that completely halts script parsing, leaving "Analyzing strategies..." and "Analyzing today's market performance..." loaders stuck indefinitely.
- **Safe DOM Ready Execution**: `startMetricsEngine()` MUST inspect `document.readyState` (`if (document.readyState === 'loading') ... else startMetricsEngine()`) to ensure initialization functions (`init()`, `localizeExperience()`) execute reliably even if `DOMContentLoaded` has already fired.
- **Market-Wide Performance Statistics**: When loading active trades in `loadAllActiveTrades()`, performance statistics MUST NOT be narrowed to a single symbol (`sig.symbol`). The top metrics card is MARKET-WIDE by design, and should only narrow to a specific symbol when the user explicitly searches for that symbol.

## Webhook Background Worker Variable Ordering (TDZ Rule)
- In `process-webhook-background.js`, ALL payload parsing and condition variables (`calcOpeningBias`, `calcDayType`, `isPivotUpdate`) MUST be fully declared before any guard conditions (such as `if (!isExitOrUpdate && !isPivotUpdate)`).
- Accessing `const` or `let` variables before their declaration line causes a Temporal Dead Zone (TDZ) `ReferenceError: Cannot access 'variable' before initialization` in Node.js, crashing the serverless worker silently on every incoming webhook.

## Telegram Channel Dispatching (HUB Trades & Lifecycle)
- Telegram notifications are automatically dispatched when `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` environment variables are present.
- Dispatches are active across all 3 trade lifecycle events:
  1. **New Trade Entry**: `🚨 LONG / SHORT Signal` with Entry, SL, TP, Bias, and Day Type.
  2. **Trade Close / Outcome**: `🎯 WIN / ❌ LOSS / ⚖️ BREAKEVEN` with Exit Price, Status, and Exact PnL %.
  3. **Trailing SL Update**: `📈 TRAILING SL UPDATED` with new Stop Loss level.
- Must be maintained in both Netlify background functions (`process-webhook-background.js`) and Next.js mobile routes (`route.ts`).

## AI Scanner Statistics Pane & TLCS WEEKLY EXPECTANCY Real System Alignment
- **Default System-Wide Metrics Mode**: The AI Scanner page (`scanner.html` & `scanner.js`) defaults to system-wide mode (`activeTab = 'all'`) where no single market tab is highlighted.
- **Deselect Market Tab Toggle**: Clicking an active market tab toggles it off back to system-wide `'all'` mode.
- **Consolidated Weekly System Edge Calculation**:
  - The default statistics pane (`WIN RATE`, `HALF-KELLY %`, `PROFIT FACTOR`, `AVG PROFIT` / System Edge, `TOTAL TRADES`, `WINS / LOSSES`, `BEST TRADE`) on `scanner.html` and the `TLCS WEEKLY EXPECTANCY` card on `dashboard.html` MUST calculate metrics for **all 6 markets' consolidated metrics for the current week** (starting Monday 00:00 local time).
  - `TLCS WEEKLY EXPECTANCY` on `dashboard.html` and `AVG PROFIT` on `scanner.html` must always produce the exact same mathematical average profit percentage for the current week across all 6 markets consolidated.
  - The scanner table (`tabRows`) strictly retains the daily time boundary (`sigTs >= startOfToday`) for active market symbol tracking, while `cachedData.signals` stores `weeklySignals` for current week consolidated metrics.

## Strict Secrets & Environment Variable Policy (Netlify Build Security)
- **NO Hardcoded Secret Keys**: NEVER hardcode real secret key strings (such as `SUPABASE_SERVICE_ROLE_KEY`, `SUPABASE_SERVICE_KEY`, or `WEBHOOK_SECRET`) into test files, debug scripts, or utility files in the repository.
- Netlify's automated build engine performs strict secrets scanning across all repo files during build and will immediately reject builds if a secret environment variable's exact value is detected in source code.
- ALWAYS retrieve credentials dynamically via environment variables:
  ```javascript
  const SERVICE_KEY = process.env.SUPABASE_SERVICE_KEY || process.env.SUPABASE_SERVICE_ROLE_KEY || process.env.SUPABASE_KEY;
  ```
  ```python
  SUPABASE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY") or os.environ.get("SUPABASE_SERVICE_KEY") or os.environ.get("SUPABASE_KEY")
  ```

## Next.js Client Component Scope Integrity (`page.tsx`)
- All utility functions referenced within Next.js page JSX or component handlers (such as `isNYMEXSymbol`) MUST be explicitly defined at module scope or imported at top of file.
## Automated EOD Market Closure Netlify Scheduled Background Worker
- **15-Minute Netlify Cron (`cron-eod-close.js`)**: Scheduled to run every 15 minutes (`schedule("*/15 * * * *")`) on Netlify background infrastructure (`netlify/functions/cron-eod-close.js`).
- **Market Closure Sweeping**: Automatically scans and closes all open trades across NYMEX, Nifty, MCX, World, and Forex markets upon session close and weekend close:
  - **Unexecuted Limit Orders** (`!s.updated_at`): Marked as `status: 'CANCELLED'`, `outcome: 'CANCELLED'`, `metadata.exit_reason: 'EXPIRED_LIMIT'`.
  - **Executed Active Positions**: Closed at session end with `status: 'EOD Exit'`, `exit_price: closePrice`, `metadata.exact_pct: exactPct`, and resolved outcome (`WIN` / `LOSS` / `BREAKEVEN`).

## Default Mode Symbol Table Exclusion & Weekly Edge Header Pill
- **No Symbol Rows in Default Mode**: In default mode (`activeTab = 'all'`), the scanner table (`#scanner-tbody`) MUST NOT display individual market symbol rows. It renders a clean prompt (`SELECT A MARKET CATEGORY ABOVE TO VIEW SYMBOL SIGNALS`). Symbol rows are displayed ONLY when a specific market tab is active.
- **Weekly Edge Header Market Pill**: The middle of the Weekly Performance Edge header line MUST display a centered, styled theme badge (`#weekly-edge-market-pill`) showing the active market view (e.g., `🌐 SYSTEM-WIDE (ALL MARKETS)` in gold for default mode, `₿ CRYPTO TOP 25` in cyan, `🛢️ NYMEX` in orange, etc.).

## Weekly Performance Edge — Universal Average Metric Rule Across All Views
- **Pure Average Consolidation (Default & Individual Tabs)**: For ALL market views (both system-wide `all` and individual market tabs like `crypto`, `nifty`, `mcx`, `nymex`, `forex`, `world`), all metrics in the Weekly Performance Edge table MUST reflect weekly averages.
- **Cumulative Edge Row (`ALL`)**: The top `ALL - CUMULATIVE EDGE` row MUST ALWAYS compute the mathematical average across recorded weeks (e.g. Average Weekly Net Edge, Average Win Rate, Average Profit Factor, Average Half-Kelly %), ensuring cumulative figures are never inflated by summing multiple weeks together.

## Mandatory Stop, Target & R:R Completeness Rule for Closed & EOD Trades
- **No Missing Levels on Closed Trades**: All closed trades (including `EOD Exit`, `Hit SL`, `Hit TP`, `Hit B/E`, `Divergence`, and legacy signals) MUST display valid numeric values for `STOP`, `TARGET`, and `R:R` (e.g. `1.0R`, `1.5R`).
- **Dynamic Level Deduction Engine (`getTradeLevels`)**: If a trade signal payload lacks explicit `stop` or `target` fields (e.g. EOD force closures or divergence webhooks), the UI layer (`scanner.js`, `commodity-scanner.js`, `page.tsx`) MUST dynamically deduce `stop`, `target`, and `R:R` from `entry`, direction, and asset-class default stop percentages (`0.5%` for Crude/Silver, `0.3%` for Gold, `0.35%` for Nifty, `0.75%` for Crypto, `0.25%` for Forex, `0.4%` for World Indices), ensuring `STOP`, `TARGET`, and `R:R` are NEVER rendered as `--`.

## Zero `--` Display Policy on Real Metrics
- **Strict Formatting Fallbacks**: All metric summary cards (`WIN RATE`, `HALF-KELLY %`, `PROFIT FACTOR`, `AVG PROFIT`, `BEST TRADE`) and symbol table columns (`SYM WIN%`, `HALF-KELLY %`) MUST display valid numeric defaults (`0.0%`, `+0.00%`, `0.00`, `0%`) instead of `--` when no trades exist or when Half-Kelly evaluates to 0/null.

## Official TLCS Automated Social Media & Marketing Architecture Plan
- **Multi-Channel Distribution Funnel**:
  1. **Telegram Channel (`@TLCS_Alerts` / `-1001555378566`)**:
     - **Target Audience**: Active Energy & Metals traders.
     - **Scope**: Exclusive real-time NYMEX trade execution alerts (`CL`, `GC`, `NG`, `SI`).
     - **Conversion Lead Capture**: Reframed landing page callout box on [`index.html`](file:///Users/vishant/Documents/Project/TLCS_Website_Deploy/index.html) (`Join Telegram Channel (@TLCS_Alerts) →`) driving free traffic to Telegram alerts channel.
  2. **Instagram Official Account (`@thelioncapitaladvisors`)**:
     - **Target Audience**: Retail & institutional traders seeking daily/weekly performance transparency.
     - **Session Close Automation**: Automated Netlify background dispatcher [`cron-instagram-stats.js`](file:///Users/vishant/Documents/Project/TLCS_Website_Deploy/netlify/functions/cron-instagram-stats.js) posts performance reports linked to exact market close hours:
       - `Nifty 50`: 15:35 IST (10:05 UTC)
       - `MCX`: 23:45 IST (18:15 UTC)
       - `NYMEX`: 02:35 IST / 17:00 EST (21:35 UTC)
       - `Forex`: 02:40 IST / 17:00 EST (21:40 UTC)
       - `World Indices`: 02:45 IST / 17:00 EST (21:45 UTC)
       - `Crypto`: 05:35 IST (00:05 UTC)
     - **3-Tier Performance Breakdown**: Every post includes Daily Session Close Metrics, Weekly Performance Cards, and All-Time Cumulative Edge.
  3. **Content Marketing & SEO Knowledge Base (`blog.html` & `article.html`)**:
     - **4 Core Publications**:
       1. `🦁 TRADE WHAT YOU SEE, NOT WHAT YOU FEEL` (Trade Management)
       2. `🌪️ NAVIGATING VOLATILITY IN MODERN MARKETS` (Market Psychology)
       3. `🎯 MASTERING THE TLCS TERMINAL` (Trading Tools & Systems)
       4. `🔔 THE PSYCHOLOGY OF ALERTS TRADING` (Trading Automation)
     - **Reader Navigation**: Glassmorphic fullscreen reader modal on `blog.html` + standalone `article.html?id=...` pages with back buttons (`← Back to Blogs and FAQs`) routing back to `#blog-section`.



## Market-Wide Edge % Mathematical Calculation
- **CRITICAL DEFINITION**: The Global "TLCS WEEKLY EXPECTANCY" for the "MARKET-WIDE (ALL ASSETS)" view must ALWAYS be calculated as the **mathematical average of the 6 individual market weekly edges** (NIFTY, MCX, NYMEX, Cryptocurrency, Global Forex, World Indices).
- **NO RAW AVERAGES**: It must NEVER be calculated as the raw average of all closed trades combined across the system, because high-frequency scalping markets (like Cryptocurrency) will disproportionately overwrite and distort the Edge of lower-frequency swing markets (like NIFTY).
- **Weekly Isolation**: The Global Edge % must always be strictly isolated to the current week's closed trades (calculated via `startOfCurrentWeekMS`), preventing the metric from reverting to a lifetime overall value. This applies universally across the Web Dashboard (`dashboard.html`) and the Mobile App (`page.tsx`).

## Dhan HQ Trading & Backtesting Architecture (VectorBT + Supabase)

### 1. VectorBT Backtesting Edge (`algo_engine/backtest_edge.py`)
- **Data Ingestion Philosophy**: Bypasses theoretical OHLC Dhan historical data entirely.
- **Supabase Integration**: Connects directly to the `signals` table via `.env` credentials to fetch actual recorded TradingView webhooks.
- **Outcome Validation**: Strictly enforces `resolveOutcome` to purge invalid limit orders and dynamically extract the true `exact_pct` payload.
- **Performance Output**: Generates `strategy_tearsheet.html` using VectorBT's `ReturnsAccessor` applied directly to the chronological sequence of exact signal returns. The tearsheet is saved directly into `TLCS_Website_Deploy/` and embedded on the `admin.html` page for real-time portfolio analytics.

### 2. Live Dhan Execution (`algo_engine/dhan_executor.py`)
- **Polling**: Polls the Supabase `signals` table every 2 seconds for newly ingested TradingView webhooks.
- **Order Parsing**: Normalizes TradingView symbols into DhanHQ Security IDs.
- **Safety**: Managed by the `PAPER_TRADING = True` flag in `.env`. Must be toggled to `False` to send live execution orders.

## Version 2.0 Architecture Updates
- **Cross-Platform Auto-Refresh Mechanism**: Implemented native auto-reloading intervals for the VectorBT Tearsheet across both platforms to bypass browser caching.
  - **Mobile App**: Included in a new `ANALYTICS` tab, utilizing a React `useEffect` interval (5 minutes) to forcefully remount the iframe via state `key` injection.
  - **Website Dashboard**: Admin panel `admin.html` uses a lightweight Vanilla JS `setInterval` (5 minutes) to append cache-busting timestamp queries to the iframe src.
- **GitHub Actions Cloud Scheduler**: Completely decoupled backtesting from local cron. A dedicated GitHub Action workflow (`generate-tearsheet.yml`) strictly triggers at the 4 distinct global market closes (NIFTY, MCX, US/World, Crypto) to pull Supabase data, compute stats, and push `strategy_tearsheet.html` back to the main branch automatically.
- **VectorBT Comparative Market Analysis**: Updated the backend VectorBT engine (`algo_engine/backtest_edge.py`) to natively plot 6 simultaneous market timelines on a single interface. It restricts the data query to the exact local `startOfToday` boundary, pivots the market returns into a 6-column dataframe, and resamples strictly to a `15min` frequency for granular, synchronous intraday comparison.
- **Cross-Origin Iframe Embedding Security**: Overhauled `_headers` on the live Netlify deployment to fix Capacitor/Expo mobile embedding blocks. Completely removed indented `X-Frame-Options` comments that were misparsed by Netlify. Explicitly added `frame-ancestors *;` to the `Content-Security-Policy` to globally whitelist external webview framing, and whitelisted `https://cdn.plot.ly` in `script-src` to guarantee VectorBT charts render dynamically.
- **Interactive Analytics Tearsheet Interface**: Replaced the static, single-plot VectorBT output with a custom, dark-mode HTML template. The tearsheet now features interactive vanilla JS tab filters to seamlessly toggle between 3 distinct dynamic Plotly visualizations (Full Equity Curve, Drawdowns, and Raw Returns) without reloading the iframe. Admin panel branding was also streamlined by removing specific VectorBT framework references.

## Version 2.1 Architecture Updates
- **Mobile Analytics Table Expansion**: Restructured the `ANALYTICS` tab in the Next.js mobile app to significantly expand the statistics table container height (`min-h-[1100px]`), removing the need for internal scrolling. Users can natively scroll the full list of VectorBT statistics.
- **Sticky Matrix Headers**: Modified the Python tearsheet generation logic (`backtest_edge.py`) to inject custom CSS freezing the top `thead th` row (containing Market Names) alongside the first column, dynamically managing `z-index` so headers remain permanently visible during dense data scrolling.
- **Optimized Sales Funnel via Relocation**: Extracted the "Terminal & Contact" form block from the AI Dashboard and cleanly injected it into the bottom of the `products.html` page to streamline user conversion and inquiries.
- **Public Democratization of Performance Analytics**: Shifted the multi-tab "Alerts Intelligence Edge: Performance Analytics" iframe from the authenticated `admin.html` dashboard directly to the public `dashboard.html` interface. This allows any website visitor full visibility into the real-time AI trading tearsheet.
- **Global Version Bumping**: Standardized the system-wide application version to **v2.1** across the Mobile Application (`Tv-Alert-Mobile/src/app/page.tsx`) and Website Cache/Auth Logic (`sw.js` and `auth.js`).
- **Plotly Binary Compression Glitch (Empty Trades)**: Plotly Python aggressively compresses numpy arrays containing identical numbers (e.g., exactly `0.0` for markets with zero trades today) into binary base64 `bdata` strings. Mobile WebViews fail to decode these strings, causing Plotly to fall back to plotting raw index values (`y = [0, 1, 2, 3...]`), resulting in artificial identical diagonal lines across all empty markets. The architecture strictly intercepts all-zero `0.0` data columns and replaces them with `np.nan` prior to rendering to safely hide inactive markets from the chart.
- **Fluid Mobile Analytics UI**: The Analytics HTML UI dynamically responds to extremely narrow mobile viewport widths without spilling over horizontally. `width: 100vw` is strictly prohibited inside the iframe; it relies solely on `width: 100%` and `box-sizing: border-box`. All generated Plotly traces explicitly inject `config={'responsive': True, 'displayModeBar': False}` to compress horizontally, and UI tabs are styled using a `.tab-container { display: flex }` and `.tab-btn { flex: 1 }` architecture to ensure all options fit evenly on one single line without requiring any touch-scroll logic.

## Instagram Automated Marketing Architecture
- **Market-Specific Triggers**: A serverless background Cron job (`cron-instagram-stats.js`) executes automatically based on the precise daily close time for each of the 6 distinct global markets (e.g. NIFTY at 15:35 IST, MCX at 23:45 IST).
- **Metric Extraction**: The engine queries the Supabase `signals` and `weekly_performance_logs` tables to aggregate Daily (Session Close), Weekly (WTD), and All-Time (Cumulative Edge) statistics including executed trades, win rates, profit factors, average winners/losers, and the best-performing trade of the day.
- **Dynamic Content Generation**: The script automatically constructs a highly readable, emoji-rich Instagram caption injected with market-specific hashtags and performance analytics.
- **Autopilot Meta Dispatch**: The architecture securely dispatches the post directly to the @thelioncapitaladvisors Instagram account utilizing the official Meta Graph API (`INSTAGRAM_ACCOUNT_ID`, `INSTAGRAM_ACCESS_TOKEN`), creating an entirely hands-free, autonomous social media marketing funnel to drive traffic to the web dashboard.

## User Session Management
- **Strict Subscription Enforcement**: Once a user's subscription ends or expires, they MUST be completely cut off and forcefully logged out (e.g. via `client.auth.signOut()`) from ALL access points, including the web dashboard, the mobile application, and Telegram. Do not allow expired users to linger in the system.
- **Free Promotion Access**: If a registered user is offered a free subscription (e.g., a 3-month trial), their `subscription_status` is considered active until the expiry date. During this active period, they MUST receive full, unrestricted access to everything that is otherwise available to paid users (treated as 'Elite'). **Exception:** This free tier equivalence applies ONLY to website/mobile app plans and does NOT include access to premium TradingView Indicator subscriptions.


## Exact UI Exit Price Fallback Logic
- The UI MUST NEVER rigidly default to printing `---` just because the `exit_price` column in the database is strictly null (which occurs heavily on legacy webhooks). 
- The UI layer MUST proactively use the underlying mathematical engine logic to deduce the exit price (by pulling `trail_sl`, `stop`, or the appropriate `TP` target based on the status string) and dynamically inject that calculated value into the `EXIT` or `EXITED AT` visual card.
- Cosmetic string labels (like `B/E` or `SL`) MUST ONLY be rendered in the specific outcome badging pills next to the symbol, NEVER in the primary numeric price output boxes (like Entry or Exit).

## Strict One-Column Tablet UI for Trade Feeds
- The `GLOBAL SIGNAL FEED` (Dashboard/HUB tab) and `LOGS` tab trade feeds must strictly render trade cards in a single column (`grid-cols-1`) across both Mobile and Tablet (iPad) breakpoints.
- Do NOT introduce multi-column `md:grid-cols-2` or `lg:grid-cols-3` layouts for dense trade feed cards, as it violently squishes and vertically stretches the internal 6-box (`Entry`, `Stop`, `Outcome`, `Target`, etc.) matrices.

## INSIGHTS Tab Bulletin Layout
- The `INSIGHTS` tab strategy filter tags (`LONG MISSILE`, `SHORT SCALP`, etc.) must strictly utilize a rigid CSS Grid (`grid-cols-2`) to guarantee exactly two pills per row globally (including iPad). Do not rely on dynamic flex-wrapping for these top-level filters, which could artificially misalign them into 3-tag or 4-tag clusters on wider viewports.


## Plotly BData Glitch (iOS/Android WebViews)
- **UNIVERSAL BYPASS**: Plotly aggressively compresses identically numbered NumPy arrays (e.g. `[0.0, 0.0]`) into binary Base64 `bdata` strings to save memory. Standard iOS/Android WebViews cannot natively decode these binary arrays, causing Plotly to drop the `Y` values and artificially plot sequence indices instead, creating perfectly overlapping diagonal lines up to 9600%.
- **Strict Casting**: To globally circumvent this, ALWAYS explicitly cast Plotly `trace.x` and `trace.y` data from numpy arrays into pure Python lists (e.g., `trace.y.tolist()`) before calling `.to_html()` or `.to_json()`. This forces the Plotly JSON encoder to serialize the arrays as standard JSON lists `[...]` rather than `bdata`, fully immunizing the Mobile App and Web Dashboards against rendering glitches.

## Dynamic Telegram Market Prefixing
- **No Hardcoded Markets**: The Telegram dispatcher (`process-webhook-background.js`) MUST dynamically resolve the market prefix using `getMarketForSymbol(sym).toUpperCase()` instead of hardcoding `NYMEX TRADE ACTIVE` for all channels.

## Supabase CDN Independence
- **Local Vendoring**: Do not rely on external CDNs (like `cdn.jsdelivr.net`) for critical libraries like `supabase-js-v2`. Adblockers or strict network firewalls often block these domains, which causes silent JavaScript failures that break SSO interception and UI updates. Always vendor `supabase-js-v2.min.js` locally in `TLCS_Website_Deploy` and reference the local file.

## Bulletproof DOMContentLoaded Timing
- **readyState Fallback**: Never attach `document.addEventListener('DOMContentLoaded', ...)` without checking `document.readyState === 'loading'` first. If a script executes asynchronously or at the bottom of the body tag, the `DOMContentLoaded` event may have already fired, causing the initialization function (e.g., `bootAuth` or `initMain`) to never execute. Always use the standard fallback pattern: `if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', initFn); } else { initFn(); }`

## Automated NYMEX to MCX Live Trading Integration (Dhan Engine)
- **Symbol Mirroring**: NYMEX active limit alerts (`CL`, `NG`, `GC`, `SI`) are fully integrated into the live Dhan execution engine (`dhan-engine.js`). The backend intercepts these signals and automatically translates them into their MCX counterparts (`CRUDEOIL`, `NATURALGAS`, `GOLD`, `SILVER`).
- **Session Time Guard**: MCX Automated Trading via NYMEX alerts is strictly bounded by live MCX session timings (9:00 AM to 11:30 PM IST, Monday - Friday). If a NYMEX alert fires outside of these hours (e.g. 2:00 AM IST), the engine gracefully aborts execution to prevent rejected API calls and false execution logs.
- **Strike Price Resolution (Option B)**: The Dhan engine fetches the exact At-The-Money (ATM) Option strike by querying the Dhan HQ Marketfeed API (`/marketfeed/ltp`) for the live MCX Futures contract the moment the NYMEX alert fires. This perfectly syncs the strike to the live INR spot price.
- **Mathematical Fallback**: If the Dhan API is slow or unavailable, the engine uses fixed mathematical multipliers (e.g. `$83.5` USD/INR exchange rate, adjusting for Troy Ounce/Gram conversions) on the NYMEX Entry price to instantly compute a safe fallback ATM strike.

## Live Trades vs Active Limits Categorization (V2 — Corrected)
- **Canonical Definition**: A Limit Order is strictly defined as an `OPEN` trade that **lacks an `updated_at` timestamp**. A Live Trade is an `OPEN` trade that **has an `updated_at` timestamp** (meaning the limit order filled and the backend updated the row).
- **DEPRECATED (V1 — Broken)**: The previous approach checked if `status` or `trigger` contained the substring `"LIMIT"` to classify active limits vs live trades. This caused a critical regression: limit signals with `status: "Active"` or `status: "OPEN"` (no "LIMIT" substring) were miscategorized as LIVE trades, breaking the ACTIVE LIMITS filter (showing 0 results) and leaking unfilled limit orders into the LIVE filter.
- **The Correct Implementation** (applied in `page.tsx`, `trade-metrics.js`):
  ```javascript
  // Canonical: updated_at is the SINGLE differentiator
  return !s.updated_at ? 'ACTIVE LIMITS' : 'LIVE TRADES';
  ```
- **What MUST NOT happen** (recurring regression pattern):
  - ❌ Using `(s.status || '').toUpperCase().includes('LIMIT')` to detect limit orders — fails when status is `"Active"` or `"OPEN"`
  - ❌ Using `(s.trigger || '').toUpperCase().includes('LIMIT')` — trigger field is often null or absent
  - ❌ Combining both with `const isLive = !!s.updated_at || (!isLimitStatus && !isLimitTrigger)` — the fallback branch `(!isLimitStatus && !isLimitTrigger)` forces `isLive = true` for ALL signals without "LIMIT" in status, regardless of `updated_at`
- **Dashboard Filter Alignment**: The HUB tab's filter buttons (`ACTIVE LIMITS`, `LIVE`) must use the same canonical check: `outcome === 'OPEN' && !signal.updated_at` for limits, `outcome === 'OPEN' && !!signal.updated_at` for live.

## HUB Tab Exact Percentage Display
- When a trade on the HUB tab (mobile app `page.tsx`) has a resolved outcome of `WIN`, `LOSS`, or `BREAKEVEN`, the card MUST display the `exact_pct` value inline next to the outcome badge pill (e.g., `SL HIT  -0.22%` or `TP1  +1.35%`).
- The percentage uses `getExactPct(signal)` and renders in green for positive values, red for negative.
- Active/open trades do NOT show a percentage (they have no `exact_pct` yet).
- This matches the existing behavior on the LOGS tab, ensuring consistency across all tabs.


## System Reliability & Webhook Hardening
- **Pine Script JSON Sanitization**: TradingView webhooks often contain unescaped control characters (`\n`, `\t`, `\r`, `\f`) within multi-line string fields (like `opening_bias`). The backend webhook (`process-webhook-background.js`) MUST globally intercept and sanitize all literal control characters using `replace(/[\n\r\t\v\f\b]+/g, ' ')` before calling `JSON.parse()` to prevent fatal `400 Invalid JSON` parse errors.
- **Global DB Fetch Timeouts**: Netlify Functions enforce a strict 10-second execution limit. All Supabase JS clients running on Netlify (`process-webhook-background.js`, `razorpay-webhook.js`) MUST inject a global fetch handler with `AbortSignal.timeout(5000)`. This forces the Supabase connection to abort early during transient DB latency spikes, allowing internal error handling to gracefully execute and exit instead of crashing the serverless container with a `502/504 Bad Gateway`.
- **Graceful Payment Degradation**: `razorpay-webhook.js` must strictly wrap its DB RPC lookups (`get_user_id_by_email`) in a `try/catch`. If the DB fetch times out, the script must catch the error and intentionally return a `200 OK` directly to Razorpay. Do NOT return a `500` error, as Razorpay will infinitely retry the webhook every 20 minutes and violently flood the system with duplicate alerts.
- **Mobile Network Resilience**: The mobile app (`Tv-Alert-Mobile/src/lib/supabase.ts`) handles 4G/5G packet loss by injecting a custom Exponential Backoff Retry Engine directly into the Supabase global fetch handler. It silently intercepts 500-level errors and fetch failures, retrying up to 3 times (with 1s, 2s, 4s expanding delays) and enforcing a 10s maximum timeout per attempt to eliminate blank screens.

## Signal Interface Definition
- The `Signal` interface in Next.js (e.g. `page.tsx`) MUST include `trigger?: string;` to ensure the strict Netlify production build compiles successfully when checking for limit order triggers.

## UI Active Limit Signal Time Rule
- Real entry and active limit can never be the same time. For an ACTIVE LIMIT trade (which has not executed yet), the UI MUST dynamically display **SIGNAL TIME** instead of **REAL ENTRY**. Once the limit order actually fills and becomes an executed active trade, the text should dynamically flip back to reading **REAL ENTRY**.

## Supabase CDN Fallback & Webhook Error Resilience
- **Supabase UMD CDN Dependency**: Do NOT rely on locally hosting the `supabase-js-v2.min.js` file if downloaded directly via CLI. CDNs often block raw CLI downloads, resulting in corrupted script files that break the frontend. ALWAYS use the direct CDN link (`https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2`) in `<script>` tags.
- **Netlify Webhook False Positives**: Background functions (`*-background.js`) in Netlify inherently return a `202 Accepted` response before execution. TradingView interprets this as a "Webhook successfully delivered" even if the payload parsing fails. ALWAYS ensure Pine Script `alert()` functions format the string exactly as JSON (e.g. `_divPay`), avoiding generic plain text strings like `"Alert: " + text`, which cause silent 400 Bad Request errors inside the Netlify function.

## PivotBoss Combined Dashboard (V2.2.4)
- The AI Dashboard (`dashboard.html`) and Mobile ANALYSIS tab (`page.tsx`) now include the PivotBoss Combined Scanner table.
- Day-type blueprints (Rejection, FNL/FNH, Absorption, Outside, Stop Run) are sourced from `pivotboss_scans` table (JSONB `scan_data` column).
- Do not break the JSONB parsing logic (`typeof s === "string" ? JSON.parse(s) : s`) when rendering this table.

## Standardized PivotBoss Taxonomy (Blueprints & Sequences)
- **Day Type Blueprints (5 Categories)**:
  1. Rejection Day Blueprint
  2. Absorption Day Blueprint
  3. Failed New High/Low Blueprint
  4. Outside Day Blueprint
  5. Stop Run Day Blueprint
- **Trade Sequences (4 Sequences)**:
  1. Rejection Day Sequence
  2. Stop Run Sequence
  3. Failed Absorption Sequence
  4. Accumulation Sequence
- This taxonomy MUST be kept identical across Pine Script indicators, Supabase table contracts (`pivotboss_scans`), Netlify background workers, Web Dashboard (`dashboard.html`), and Mobile Application (`page.tsx`).

## System Architecture Update (Version 2.2.8 — August 3, 2026)
- **TradingView Webhook Fast-Relayer Routing**:
  - TradingView enforces a strict 3-second HTTP timeout on webhooks. TradingView alerts must point to `https://thelioncapitalsolutions.com/.netlify/functions/webhook` (the fast relayer) which responds with `200 OK` in <100ms and forwards payloads to background functions to prevent `Webhook delivery failed — request took too long and timed out` errors.
- **Dynamic Scanner Table Auto-Hiding (Pine Script & UI)**:
  - The `TLCS Dashboards` Pine Script indicator (`TLCS_Sequence_Dashboard.pine`) and dashboard components dynamically calculate `activeRows` and hide rows with nil data (`-`), maintaining a compact UI.
- **Timeframe & Symbol Independence Engine (`ta.barssince`)**:
  - The `TLCS Dashboards` indicator replaces chart-dependent `bar_index` lookups with `ta.barssince(...)` in sequence state tracking. This ensures the scanner produces 100% identical and consistent blueprint/sequence results whether viewed on a 1m, 5m, 15m, 1h, or 1D chart.

## System Architecture Update (Version 2.2.9 — August 3, 2026)
- **Continuous Multi-Market Closure Refresh**:
  - Pine Script `alert()` in `TLCS_Sequence_Dashboard.pine` is configured to trigger on every bar close (`alert.freq_once_per_bar_close` without blocking on `has_any_alerts`).
  - This ensures that as each of the 6 market categories (NSE at 15:30 IST, MCX at 23:30 IST, Forex/NYMEX at 02:30 IST, Crypto at 05:30 IST, etc.) reaches its market closure, the Supabase `pivotboss_scans` table is immediately updated with a fresh `updated_at` timestamp.
- **Push Notification Filtering**:
  - While Supabase always receives fresh timestamp updates, push notifications via `send-push-background.js` remain strictly guarded (`hitCount > 0`). Push notifications fire ONLY when active blueprints/sequences are detected, preventing 0-hit notification spam.
- **Recommended Chart Setup**:
  - Load `TLCS Dashboards` on an intraday timeframe (e.g., **15-Minute** chart) with TradingView alert set to `Any alert() function call` and frequency `Once Per Bar Close`.

## System Architecture Major Release (Version 3.0 — August 3, 2026)
- **Version 3.0 Standardization**:
  - Global Version 3.0 release for both the Web Application (`TLCS_Website_Deploy`, package version `3.0.0`) and Mobile Application (`Tv-Alert-Mobile`, package version `3.0.0`, header `TLCS TERMINAL v3.0`).
- **PivotBoss Blueprint & Sequence Unified Architecture**:
  - Complete integration of 5 Day Type Blueprints (Rejection, Absorption, Failed New High/Low, Outside, Stop Run) and 4 Trade Sequences (Rejection, Stop Run, Failed Absorption, Accumulation).
- **Timeframe & Resolution Agnostic Pine Engine**:
  - Pine Script `TLCS Dashboards` engine is 100% timeframe and symbol independent via `ta.barssince` state evaluation.
- **Fast-Relayer & Multi-Market Alignment**:
  - 100ms fast-relayer (`/.netlify/functions/webhook`) prevents 3-second TradingView timeouts.
  - Automatic continuous updates after each of the 6 market closures (NSE, MCX, NYMEX, Forex, World Indices, Crypto) with guarded push notification dispatches.




## Pine Script Timeframe Dynamism
- **No Hardcoded Timeframes**: All Pine Script indicators and dashboards that rely on `request.security` MUST pass `timeframe.period` instead of a hardcoded string like `"D"`. This ensures the script is dynamically adaptable to intraday chart selections (e.g. 15m, 1H) without breaking sequence logic or locking the user to daily bars.
- **Agnostic Input Labels**: Any input labels relating to time lookbacks must be labeled neutrally as `bars` rather than `days` (e.g. `ATR Lookback (bars)` instead of `ADR Lookback (days)`).

## UI Theme & Contrast Safety
- UI changes (specifically Tailwind styling) must NEVER assume a single theme across the application. 
- ALWAYS explicitly define utility classes for both light and dark variants (e.g. `text-slate-600 dark:text-slate-300` or `bg-white dark:bg-black/40`) to ensure contrast and legibility are perfectly maintained regardless of the user's active theme. Do not apply the same hardcoded colors for all themes.

## Git Workflow
- AUTOMATIC PUSH: After completing any important optimization, feature implementation, or bug fix, you MUST automatically commit and push all changes to the remote repositories (e.g. `Tv-Alert-Mobile`, `TLCS_Website_Deploy`, `TV Indicator`) at the end of your task. Do NOT wait for the user to explicitly ask you to "push changes".

## UI Display Conventions & Analytics
- **Trade Cards Timestamps**: The UI MUST differentiate between Signal Time and Real Entry. The top-right header of trade cards (or equivalent) MUST strictly display the **SIGNAL TIME** (limit order placement time, `signal_ts` or `created_at`), while the `ENTRY` block inside the card MUST strictly display the **REAL ENTRY TIME** (the exact time the order filled, `real_entry_time`). Do not duplicate `real_entry_time` in both places.
- **Analytics Filtering**: Analytics tables for `Day Type Blueprints` and `Trade Sequences` MUST conditionally hide empty rows. If a sequence or blueprint contains 0 active signals (both Bullish and Bearish values are `--`), the row must NOT render, keeping the UI clean on low-volume days.

## Canonical Sideways Day Gating & Rejection Day Mandate
- In accordance with the user's authentic Pine Script v7.0 source code, `NCPR` has been completely decommissioned from trade gating.
- `dayAllowed` across all indicator engines (`TV_Indicator_Full_Code.txt`, `TV Indicator/TLCS_Live_Pivot_Alerts.pine`, `user_code.pine`), Python BlackBox (`algo_engine/strategies.py`, `algo_engine/pivots.py`), and Netlify scanner (`dhan-scanner-background.js`) strictly adheres to:
  `bool isRejectionDay = REJECTIONDAY`
  `bool dayAllowed = not isSidewaysDay or isRejectionDay`
- `REJECTIONDAY` is deterministically computed from confirmed/rejected bullish/bearish conditions penetrating CPR boundaries:
  `REJECTIONDAY = (CONFIRMEDBULLISH and (close < DBc)) or (CONFIRMEDBEARISH and (close > DTc)) or (REJECTEDBULLISH and (close < DBc)) or (REJECTEDBULLISH and (close > DTc)) or (REJECTEDBEARISH and (close > DTc)) or (REJECTEDBEARISH and (close < DBc))`
- Because `mX` is a dynamic, tick-by-tick evaluation based on `close`, the sideways day label on the final bar may differ from the classification at the moment a trade originally fired. If a trade fires and `mX` later evaluates to `TYPICAL DAY, TRADING RANGE, SIDEWAYS`, the trade remains perfectly valid according to the engine logic at the time of execution.

## Strict Scope Adherence
- **No Unsolicited Additions**: Do NOT add any new features, alerts, logic, or plots unless specifically and explicitly requested by the user. If the user asks for divergence plots to be incorporated, ONLY incorporate divergence plots and do not 'improvise' by adding other webhooks or patterns that were not strictly requested.

## GitHub Actions Cron Resiliency & Fallback Credentials Rule
- **No Unhandled Failures**: All GitHub Actions workflow scripts (e.g., `stale_trades_cron.yml`, `eod_cron.yml`, `close_stale_trades.py`, `eod_closer.py`) MUST include hardcoded production fallback credentials (`https://dwepduvhzuhzeehbeaaz.supabase.co` & `sb_publishable_xl3kUBHckB0hTH8n4k3esA_m1qe0stu`).
- **Graceful Error Handling**: Workflow scripts MUST NEVER call `sys.exit(1)` when environment variables or GitHub Secrets are missing or unconfigured. Scripts MUST log a clear warning and return exit code 0 to prevent GitHub workflow failure email notifications.
- **Workflow Versioning & Dependencies**: Actions workflows MUST use `actions/checkout@v4` and `actions/setup-python@v5` with explicit dependency upgrades (`pip install "numpy<2" yfinance supabase`).



## 7-Day Historical Lookback & Strategy Performance Edge Rules (Version 3.16)
- **Pine Script Dashboards ( & )**:
  - Implement a 7-day historical lookback engine using compressed bitmask tuples ().
  - Keep security calls under 20 calls total (max 40 limit) for all 9 domestic and global symbols (, , , , , , , , ).
  - Table section headers (, , ) MUST be conditional and render ONLY if active signals exist for that section.
- **Mobile App ()**:
  - The  tab MUST feature the 7-Day Strategy Performance Edge Table displaying 7-day cumulative signals, Win Rate %, Total Edge %, and Avg Return % for all 6 strategy filters (, , ).

## Version 1.1: TradeFill Webhook Pipeline & Failproof Trade Identity Binding (V1.1)
- **TradeFill Webhook Route**: A dedicated `TradeFill` route must exist in the backend (`process-webhook-background.js`) to capture the exact limit-order fill timestamp from Pine Script. Upon execution, the status must transition from `OPEN` to `Active` and store `metadata.real_entry_time`.
- **Failproof Trade Identity Binding**: Every signal-updating webhook (`TradeFill`, `TradeClose`, `TrailingSLUpdate`, `TradeUpdate`) MUST use `trade_id` (`metadata->>trade_id`) as the primary query binder. All binders must be additive (AND conditions), never mutually exclusive.
- **Bulk Update Prevention**: The backend must never perform bulk updates on active signals. If no unique identifier (`trade_id` or `entryTime`) is provided in the webhook payload, the update MUST be aborted.
- **Duplicate Trade Prevention Guard**: The backend must query the database before inserting a new signal. If an active trade already exists for the same symbol with the exact same `trade_id` or `signal_ts` within ±5s, the insert must be skipped to prevent duplicates.
- **Strict 2-Candle confirmed Divergence Exit**: The indicator strategy MUST NOT trigger divergence exits immediately on the live bar. To prevent unconfirmed repainting flashes, divergence exits MUST require the divergence signal to be at least 1 or 2 bars old (`[1]` or `[2]`) AND verified by two consecutive closed candles closing against the trade direction.
- **Mobile Analytics Multi-Dashboard Matrix**: The mobile app's `ANALYTICS` tab MUST render both the `Daily Signal Dashboard Matrix` (7-day parameter table) and the `Weekly Signal Performance & Achievement Table` (day-wise targets, net edge, and average returns) directly below the Weekly Performance Edge table.

## Limit Order Signal Candle Invalidation Guard
- **Strict Limit Order Protection**: Limit orders MUST NOT be instantly invalidated by the wick of the exact candle that generated the signal.
- In Pine Script, any invalidation check (`isInvalidated = low <= slLevel` or similar) MUST be strictly gated by `and bar_index > trade.startBarIndex` so that the trade survives the signal candle and has a chance to be sent to the backend as an `OPEN` order. 
- Without this guard, the wick of the signal candle itself can artificially trigger the invalidation condition, causing the limit order to be created and cancelled instantaneously, and subsequently deleted by the backend.

## Late Alert Creation & TradeFill Fallback
- **Problem**: If the user creates a TradingView alert *after* a signal has already generated on the chart, the initial `OPEN` webhook (limit order placement) will never be sent to the backend.
- **Solution**: The `TradeFill` block in `process-webhook-background.js` MUST NOT abort if it fails to find an open signal. Instead, it must gracefully insert the missing trade as a brand new active signal using the comprehensive payload data provided by the `TradeFill` webhook. This ensures late alerts are dynamically caught when price hits the limit entry.

## Version 1.2: Webhook Robustness & Scanner Payload Optimization
- **VAPT Payload Size Limits**: The Netlify `process-webhook-background.js` server MUST maintain a minimum payload size limit of **500KB (512,000 bytes)** (`if (rawBody.length > 512000)`). Do NOT restrict it to 10KB. Bulk PivotBoss Scanner payloads (`scan_data`) easily exceed 10KB across multiple markets, which triggers `413 Payload Too Large` rejections and causes TradingView to permanently halt the alerts.
- **TradeFill Missing Signal Robustness**: Webhooks triggered by `TradeFill` MUST NEVER silently abort (`if (!fillSignal) return;`) if a pre-existing limit order is not found. They must gracefully insert a new trade row as a fallback. 
- **Accumulation Sequence Shorthand**: The TradingView Pine Script outputs the shorthand `Acc/Dist Seq` for the Accumulation / Distribution Sequence. Both the Web Dashboard (`blog.html` / `dashboard.html`) and Mobile App (`page.tsx`) must strictly map this by checking `dt.includes('ACCUMULATION') || dt.includes('ACC/DIST')`. Do not overwrite or alter the Pine Script name, handle the shorthand natively on the frontend.
- **Weekend Scan Persistence & Trading Day Boundaries**: Market close calculators (`getLastMarketCloseTs`) across Web (`dashboard.html`, `trade-metrics.js`) and Mobile (`page.tsx`) must be calendar- and market-aware. On non-trading days (Saturday and Sunday) and Monday morning before session close, the last market close MUST resolve back to Friday's session close (or Saturday 04:00 IST for NYMEX/Forex/World). `isScanValidForMarket` must never invalidate Friday scans over the weekend. Furthermore, `cron-eod-close.js` is strictly forbidden from resetting `pivotboss_scans.scan_data` on weekends (Saturday and Sunday), and weekday reset requires >72 hours of staleness.

## Standby Status Text Standard
- The canonical standby/fallback status label for Day Type Scanners and Pivot scanners across both Web and Mobile is strictly **"Awaiting Market Close"** (e.g. `let lastUpdated = 'Awaiting Market Close'`). Do NOT use "Awaiting Market Open".

## Mobile Navigation Tab Sequence
- The canonical sequence of bottom navigation tabs in the mobile application (`page.tsx`) is strictly:
  1. `HUB` (`id: 'DASHBOARD'`)
  2. `LOGS` (`id: 'ALERTS'`)
  3. `SCREENER` (`id: 'SCREENER'`)
  4. `INSIGHTS` (`id: 'INSIGHTS'`)
  5. `MARKETS` (`id: 'ANALYSIS'`)
  6. `ANALYTICS` (`id: 'ANALYTICS'`)

## Screener Nomenclature Standards
- The canonical header titles on the Screener matrix (`page.tsx`) are strictly:
  - `TLCS SIGNALS`
  - `DAY TYPE BLUEPRINTS`
  - `TRADE SEQUENCES`
- Do NOT append suffixes such as `(DAILY 1D)` or `(Daily Close)` to section headers or column headers.

## Weekly Performance Table Signal Count Rule
- In the `Weekly Signal Performance & Achievement` table on the mobile app (`page.tsx`) and web (`blog.html`), the `SIGS` column count must strictly equal the total number of closed trades: **`wins + losses`** (rendered as `${wins + losses} (${wins}W/${losses}L)`). Never display raw `daySigs.length` which includes unclosed or unexecuted limit signals.

## Multi-Theme Statistics & Tearsheet Skinning
- The statistics tearsheet (`strategy_tearsheet.html`) and generator scripts (`generate_tearsheet.py`, `backtest_edge.py`) MUST dynamically adapt their background, borders, text, and Plotly templates according to the active theme skin:
  - `theme-gray` / `gray` / `slate`: Slate background (`#F1F5F9`), slate headers (`#CBD5E1`), dark slate text (`#0F172A`), `plotly_white`.
  - `theme-light` / `light`: White background (`#FFFFFF`), light gray headers (`#F1F5F9`), black text (`#000000`), `plotly_white`.
  - `theme-lion` / `lion`: Deep black/gold background (`#0a0a0c`), dark headers (`#1a1a1e`), gold accents (`#f2c64b`), `plotly_dark`.
  - `theme-dark` / `dark`: Obsidian background (`#0A0F14`), dark slate headers (`#1A1F26`), amber accents (`#F6AD55`), `plotly_dark`.

## Version 1.0: Strict 3-Tier Access Control & Zero-Data Leakage Architecture
- **Tier 1 — Visitor (Public)**: Full access to Homepage (`/`), Products & Pricing (`products.html`), Blogs & FAQs (`blog.html`), and Dashboard (`dashboard.html`).
- **Tier 2 — Normal User (Registered Free)**: Full access to all Visitor pages + profile/account management.
- **Tier 3 — Paid Subscriber / Owner (`owner@tlcs.com`)**: Full access to all Visitor pages PLUS **Research** (`metrics.html`), **Screener Matrix** (`screener.html`), **Performance Scanner** (`scanner.html`), and **TLCS Terminal** (`market-store.online`).
- **Zero-Data Leakage & Network Gate**:
  - Gated pages (`metrics.html`, `scanner.html`, `screener.html`) MUST wrap all terminal chrome, tables, and metrics inside hidden containers (`style="display:none;"`) until `window.verifyPageAccess()` confirms active subscriber or owner credentials.
  - Data fetching scripts (`trade-metrics.js`, `scanner.js`, `screener.js`, `loadAnalysisSignals()`) MUST NOT dispatch Supabase queries or subscribe to realtime channels if `verifyPageAccess` fails or `window.isSubscriberVerified` is false.
  - Eliminate duplicate legacy auth gates (e.g. `#scanner-auth-gate`) to prevent stacked lock screens.

## Subscriber Mobile Terminal Isolation (`market-store.online`)
- **Subscriber-Only Surface**: `market-store.online` is reserved exclusively for paid subscribers and owner/admins. All public marketing links ("Download App", "Launch App", "Mobile App") are removed from public marketing pages and footers. The `📲 TLCS Terminal` launch button is surfaced strictly inside the logged-in navbar pill when `isSubscriber === true`.
- **AuthGuard Lock**: `AuthGuard.tsx` in `Tv-Alert-Mobile` blocks unauthenticated visitors and free users with an informative "Active Subscription Required" paywall linking to `products.html`.
- **Noindex Protection**: `public/robots.txt` (`Disallow: /`) and `<meta name="robots" content="noindex, nofollow" />` are strictly enforced to prevent search engine indexing of the terminal domain.
- **Unified Nomenclature**: The subscriber application is officially branded **TLCS Terminal**.

## Live Hold Duration & Unentered Trade Suppression Rules
- **Live Active Trades**: Hold duration is dynamically computed from the exact moment the trade entered/filled (`metadata.real_entry_time` or entry timestamp) to the current moment (`Date.now() - liveEntryTs`), reflecting the live accumulating duration (e.g. `<1m`, `15m`, `1h 20m`).
- **Unentered / Skipped / Cancelled / Expired Trades**: Hold duration is strictly suppressed and renders `--`. Limit orders that have not filled (`ACTIVE LIMIT`) must never display hold duration.
- **Active Trade Exit Timestamps**: The `EXIT` timestamp for live active trades must strictly render `--` (never intermediate webhook update timestamps).

## Reverse-Engineering Exit Level & Price Resolution Protocol
When a trade exits but its `exit_price` or canonical exit level was not registered in the incoming webhook payload, the system applies a strict 4-tier reverse-engineering hierarchy:
1. **Tier 1 — Pine Script Status Keyword Direct Binding**:
   - If the status string contains definitive exit terminology (`"Hit TP1"`, `"Hit TP2"`, `"Hit TP3"`, `"Hit TP4"`, `"Hit Initial SL"`, `"Hit B/E"`, `"Trailing Stop"`), directly bind `exit_price` to the corresponding stored database level:
     - `TP1` → `s.target`
     - `TP2` → `s.tp2`
     - `TP3` → `s.tp3`
     - `TP4` → `s.tp4`
     - `B/E` → `s.entry`
     - `SL` → `s.stop`
     - `TRAIL` → `s.trail_sl`
2. **Tier 2 — Exact Percentage Mathematical Inversion**:
   - If `metadata.exact_pct` is recorded on the trade:
     - For Longs: $\text{exit\_price} = \text{entry} \times (1 + \text{exact\_pct} / 100)$
     - For Shorts: $\text{exit\_price} = \text{entry} \times (1 - \text{exact\_pct} / 100)$
   - Proximity Match: Test `exit_price` against canonical levels (`stop`, `entry`, `target`, `tp2`, `tp3`, `tp4`, `trail_sl`) within a $\pm 0.2\%$ tolerance window. If matched, assign the definitive level label (`SL`, `B/E`, `TP1`, `TP2`, `TP3`, `TP4`, `TRAIL`).
3. **Tier 3 — Intraday Yahoo Finance Historical Quote at `exit_at` Timestamp**:
   - Query Yahoo Finance via `fetch_yahoo_price_at_time(ticker, exit_time)` targeting 1-minute / 5-minute intraday bars at the exact exit timestamp (`exit_at` or `updated_at`).
   - If the asset currency/scale matches (within 15% of entry), use the intraday bar close.
   - For currency-mismatched futures (e.g. INR vs USD), calculate the percentage return $\Delta\%$ on Yahoo between `real_entry_time` and `exit_at`, and project it onto the local entry: $\text{exit\_price} = \text{entry} \times (1 + \Delta\%)$.
4. **Tier 4 — Database Healing & Self-Correction**:
   - Automated scripts (`yahoo_helper.py`, `cron-heal-outcomes.js`) write back the resolved `exit_price`, `metadata.exact_pct`, and canonical outcome to Supabase to prevent unclosed trade anomalies and maintain database integrity.

## Version 1.0 Production Milestone & Permanent Trade History Accumulation
- **Release Version**: `v1.0.0` / `v1.0` (Deployed across `thelioncapitalsolutions.com` and `market-store.online`).
- **Permanent Trade Accumulation**: As of August 30, 2026, all historical data reset operations are permanently concluded. Henceforth from today onward, all incoming trade signals, limit orders, fills, closures, and performance metrics are preserved in perpetuity ("till forever") across Supabase tables (`signals`, `weekly_performance_logs`, `strategy_performance`).
- **Virtual Paper Portfolio & Lot-Size Simulator**:
  - Live in the Mobile App **SCREENER Tab** (`Tv-Alert-Mobile` / `market-store.online`).
  - **Fixed Order Sizing**: Strictly 1 lot / position.
  - **Asset Quantities**: `NIFTY1!` Futures = 65 Qty, Indian Equities / Stocks = 100 Shares/Qty, MCX Crude/Gold = 100 Qty, NYMEX = 1000 Qty, Crypto = 1 Unit, Forex = 10,000 Units, World Indices = 1 Contract.
  - **Analytics**: Real-time computation of Paper Expectancy (Currency & R-multiple) and Calmar Ratio (with peak-to-trough Max Drawdown %).
- **Screener Matrix Horizontal Scrolling**:
  - Tables utilize `.table-scroll-container` and `.custom-horizontal-scrollbar` with visible tracks, `overscroll-behavior-x: contain`, and 1-tap `◀ Past Days` / `Today / Recent ▶` quick jump buttons.
- **Top-Level Constant & Function Hoisting (TDZ Safety)**:
  - Global lookup dictionaries (`MARKET_SYMBOLS`, `EXCHANGE_TAB`) and core calculation functions (`resolveOutcome`, `getExactPct`, `isRealTrade`, `formatPrice`, `getMarket`, `getDecimals`) MUST always reside at the very top of `page.tsx` outside all components. This prevents JavaScript `ReferenceError: Cannot access before initialization` (Temporal Dead Zone) when hooks and initial state memos evaluate on mount.

## Deterministic Trade Lifecycle & Ghost Limit Elimination Rules
- **Deterministic Pine Script `trade_id`**: In Pine Script, `initializeTradeSession` MUST initialize `trade.signalTime`, `trade.entryTime`, and `trade.originalEntryTime` using `time` (bar open timestamp), NEVER `timenow` (realtime millisecond clock). Using `time` ensures that `trade_id` (`syminfo.ticker + "_" + str.tostring(trade.signalTime) + "_" + trade.tradeDirection`) remains 100% deterministic and identical between the pending limit order alert, the fill alert, trailing stop updates, and the exit close alert.
- **Two-Tier TradeFill Fallback Matching**: When a `TradeFill` webhook arrives at `process-webhook-background.js`, it first attempts matching by exact `metadata->>trade_id`. If not found, it MUST execute **Attempt 2 Fallback Matching** by querying open records for the same symbol in the last 24 hours (`status IN ('OPEN', 'ACTIVE LIMIT', 'Active Limit', 'Open', 'Active')`) matching the trade direction. Upon finding an open record, it updates the existing pending limit to `Active` rather than inserting a duplicate trade row.
- **Automatic Orphan Cleanup on TradeClose**: When `TradeClose` executes, the backend automatically issues a cleanup query updating any lingering `OPEN` limit rows for that symbol created on the same calendar day to `status = 'CANCELLED'`.
- **Automatic Weekly Performance Logs Synchronization**: `cron-heal-outcomes.js` runs every 30 minutes and automatically aggregates all closed trades into `weekly_performance_logs` across all markets (`nifty`, `mcx`, `nymex`, `crypto`, `forex`, `world`), ensuring the Mobile App **ANALYTICS** tab and Weekly Performance Edge matrix remain synchronized in real-time.
- **Pine Script Bar Replay Memory Optimization**:
  - **No Global `max_bars_back = 2000`**: Indicator declaration must be `indicator('TLCS All Signal Alerts', overlay = true, max_lines_count = 500, max_labels_count = 500)` without `max_bars_back = 2000` to prevent allocating 2,000-element history buffers for every intermediate AST node.
  - **Gate Chart Drawing Loops to `barstate.islast`**: Standard pivot visualization loops (`getPivots`, lines, labels) must be enclosed in `if barstate.islast` so they execute once on the final bar instead of allocating hundreds of thousands of drawing objects across historical bars during bar replay scrubbing.
  - **Zigzag Depth**: Capped to 20 pivots (`Zigzag.new(..., 20, 0)`), reducing User Defined Type (UDT) heap memory by >90%.

## Trailing SL Webhook Payload Key Architecture
- **Canonical Pine Script Trailing Stop Key (`slLevel`)**: Pine Script's `sendTrailingSLAlert` transmits the trailed stop loss under the JSON key `"slLevel"` (and the message under `"tradeMessage"`).
- **Backend Multi-Key Resolution**: All webhook handlers (`process-webhook-background.js` and `Tv-Alert-Mobile/src/app/api/webhook/route.ts`) MUST resolve trailing stop loss levels defensively across all key variations:
  ```javascript
  const trailLevel = body.slLevel || body.stop || body.trail_sl || body.trailing_stop || body.sl || null;
  const trailMsg = body.tradeMessage || body.analysis || (trailLevel ? `Trailing SL moved to ${trailLevel}` : null);
  ```
- **Database & Close Persistence**: Both `TrailingSLUpdate` and `TradeClose` webhook handlers MUST persist `trail_sl` to the Supabase database row.
- **Telegram & Push Dispatch**: Trailing SL notifications MUST use the resolved `trailLevel` and `trailMsg` to ensure alerts fire reliably for Telegram and Web Push.

## Screener Matrix 3-Row Glassmorphic Layout & Header Controls
- **3-Row 6-Column Responsive Market Grid**: In the Mobile App **SCREENER Tab** (`TLCS Screener Matrix`), market selector buttons are arranged in a 6-column grid (`grid grid-cols-6 gap-2 w-full`) forming exactly 3 rows:
  - **Row 1** (`col-span-3` each): `🌐 ALL MARKETS` (`Multi-Asset Matrix`) | `📈 NIFTY 50` (`NSE Equities`)
  - **Row 2** (`col-span-3` each): `⛽ MCX COMMODITIES` (`Crude / Gold / Silver`) | `🛢️ NYMEX & COMEX` (`US Energy & Metals`)
  - **Row 3** (`col-span-2` each): `₿ CRYPTO TOP 25` (`BTC / ETH`) | `💱 FOREX PAIRS` (`Major & Minor`) | `🌍 WORLD INDICES` (`Global Futures`)
- **Header Controls**:
  - **START AFRESH**: Resets the active matrix market filter back to `'ALL'` (`ALL MARKETS`), expands the matrix if collapsed, smoothly resets the 7-day table horizontal scroll back to the initial day view, triggers an immediate data refetch (`fetchStateRef.current()`) with a spinning indicator, and displays an animated confirmation toast.
  - **COLLAPSE / EXPAND**: Toggles `isScreenerExpanded` to minimize or expand the 7-day multi-section matrix table and market chips on mobile.

## Unified Compact Glassmorphic Design System & Multi-Theme Harmonization
- **Unified Compact Glassmorphic Table Pattern**: All tables across the Mobile App (`INSIGHTS`, `ANALYTICS`, `SCREENER`) MUST adhere strictly to the frosted glassmorphic styling:
  - **Glass Container**: `bg-white/70 dark:bg-slate-900/60 theme-gray:bg-slate-200/60 backdrop-blur-md border border-black/10 dark:border-white/10 theme-gray:border-slate-400/30 rounded-2xl overflow-hidden`.
  - **Frosted Headers**: `bg-slate-100/90 dark:bg-slate-800/90 theme-gray:bg-slate-300/90 text-slate-700 dark:text-slate-300 theme-gray:text-slate-800 font-mono font-black text-[9px] sm:text-[10px] uppercase tracking-wider`.
  - **Compact Row Heights**: `py-1.5 px-2.5 sm:px-3` with subtle cell dividers (`divide-black/5 dark:divide-white/5`).
  - **Win / Loss Contrast**: High contrast colors across Light, Dark, and Slate themes (`text-emerald-600 dark:text-emerald-400` / `text-rose-600 dark:text-rose-400`).
- **Analytics Market Filter 3-Row Layout**: In the **ANALYTICS** Tab, market filter chips use the symmetric 6-column / 3-row glassmorphic layout matching the Screener Matrix.
- **Virtual Paper Portfolio Compact Styling**:
  - **3-Row 2-Column Responsive Grid**: Displays all 6 market buttons in a 2-column grid (`grid grid-cols-2 gap-1.5 w-full`) without horizontal overflow.
  - **Compact KPI & Input Tiles**: `py-1 px-2.5 rounded-lg` input controls and `p-2 rounded-xl` metric cards to minimize vertical whitespace.
## Live USD/INR Pair Price Benchmark for Multi-Asset Paper Trading
- **Universal Rupee (`₹`) Consolidation**: The Paper Portfolio Simulator across all markets (`nifty`, `mcx`, `nymex`, `crypto`, `forex`, `world`, and `ALL`) MUST strictly denominate all metrics, virtual balance, P&L, and trade feeds in **Rupees (`₹`)**.
- **Dynamic USD/INR Daily Price**: Never rely on a static/hardcoded USD to INR exchange rate. The frontend (`page.tsx`) and backend utilities (`yahoo_helper.py`) MUST dynamically fetch the live `USD/INR` pair price of the day (querying live daily FX feeds or Yahoo Finance `USDINR=X`, checking local active signals first, and falling back safely).
- **USD-to-INR Conversion Formula**: For all USD-denominated instruments (NYMEX, Crypto, Forex, and World Indices), the P&L in USD is computed with appropriate standard contract units and converted to INR:
  `tradePnL = isUSDAsset ? (rawPnL * usdInrRate) : rawPnL`
- **Standard Lot Sizing Multipliers**:
  - `NIFTY 50`: 65 Qty (NIFTY1!) / 15 Qty (BANKNIFTY) / 100 Shares (Equities)
  - `MCX`: 100 Qty (Crude/Gold), 30 Qty (Silver), 1250 Qty (Natural Gas)
  - `NYMEX`: 100 bbl (CL), 2500 mmBtu (NG), 10 oz (GC), 1000 oz (SI)
  - `Crypto`: 0.1 BTC, 1 ETH, 10 SOL, 10,000 Units (low-priced tokens like DOGE, ADA, XRP)
  - `Forex`: 10,000 Units (0.1 Mini Lot)
  - `World Indices`: 1 Contract ($1/pt)
- **Unified Capital Presets**: Presets must universally offer Rupee tranches: **`1L` (₹1 Lakh)**, **`5L` (₹5 Lakhs)**, **`10L` (₹10 Lakhs)**, and **`25L` (₹25 Lakhs)**.

## Automated Live Active Trade Breach Fallback Scanner
- **Market Data Cross-Check**: When TradingView webhook signals fail or time out, open positions must be cross-checked against live/intraday 1m/5m candle data via `yahoo_helper.py` or fallback routines.
- **SL / TP Level Breach Detection**:
  - For LONG trades: If the session low breaches `stop`, exit as `status = 'Hit Initial SL'`, `outcome = 'LOSS'`, `exit_price = stop`. If high breaches `target`, exit as `status = 'Completed TP1'`, `outcome = 'WIN'`, `exit_price = target`.
  - For SHORT trades: If the session high breaches `stop`, exit as `status = 'Hit Initial SL'`, `outcome = 'LOSS'`, `exit_price = stop`. If low breaches `target`, exit as `status = 'Completed TP1'`, `outcome = 'WIN'`, `exit_price = target`.
- **EOD Session Auto-Close**: Positions remaining open after market session close (NSE 15:30 IST, MCX 23:30 IST, NYMEX 21:00 UTC) must be resolved to `EOD Exit (TP1)` or `EOD Exit (SL)` based on exact session closing prices.

## Metric Pill Containment & Dynamic Text-Scaling Rules
- **Strict Border Containment (`overflow-hidden`)**: All KPI metric pill cards in grids across mobile (`page.tsx`) and web (`dashboard.html`) MUST strictly apply `overflow-hidden` and `w-full max-w-full`. Text or signs (like `%`, `+`, `-`) must NEVER bleed or poke out beyond pill card boundaries or overlap adjacent pills.
- **Length-Based Dynamic Value Scaling (`getPillValueSize`)**:
  - Text length $\le 2$ (e.g. `0`, `2`, `10`, `50`): `text-base sm:text-lg md:text-xl`
  - Text length 3–4 (e.g. `20%`, `1.09`, `1.02`, `0.06`): `text-sm sm:text-base md:text-lg`
  - Text length 5–6 (e.g. `+0.14%`, `-1.25%`, `100%`): `text-xs sm:text-sm md:text-base`
  - Text length $> 6$: `text-[10px] sm:text-xs md:text-sm`
- **Text Truncation**: Value containers must enforce `truncate max-w-full px-0.5` to prevent horizontal line wrapping and overflow on small viewport widths.

## Automated Strategy Tearsheet Generation on Market Closure
- **VectorBT Performance Engine**: The strategy tearsheet (`strategy_tearsheet.html`) is rendered via an embedded iframe in the Analytics tab of the mobile app and web dashboard, showing multi-asset cumulative equity curves, drawdowns, raw return scatter, and performance tables.
- **Automated Market Close Cron Schedule**: GitHub Actions workflow (`.github/workflows/generate-tearsheet.yml`) MUST automatically trigger `generate_tearsheet.py` on all 4 market closing boundaries:
  - **NSE / Indian Equities**: 16:00 IST (10:30 UTC, Mon–Fri)
  - **MCX Commodities**: 00:00 IST (18:30 UTC, Mon–Fri)
  - **US / NYMEX / Global Futures**: 22:30 UTC (Mon–Fri)
  - **Crypto / Daily Universal Close**: 00:30 UTC (Daily)
- **CI/CD Execution Resilience**:
  - `generate_tearsheet.py` MUST contain robust fallback Supabase credentials to prevent CI build failures if secrets are unset in repo settings.
  - The workflow checkout step MUST explicitly pass `token: ${{ secrets.GITHUB_TOKEN }}` and set `permissions: contents: write` so regenerated HTML files are automatically committed and pushed to `TLCS_Website`, immediately triggering Netlify production deployment.
- **Proactive Agent Daily Verification & Auto-Fix**:
  - Whenever the Antigravity assistant/app agent operates in the codebase or on daily sessions, it MUST verify if `strategy_tearsheet.html` in `TLCS_Website_Deploy` is synchronized with the latest closed trade timestamp.
  - If the tearsheet date lags behind the current date, the agent MUST automatically execute `python3 TLCS_Website_Deploy/generate_tearsheet.py`, verify the VectorBT output, and push `strategy_tearsheet.html` to both `TLCS_Website` and `RemoteURL` to keep the Mobile App ANALYTICS tab 100% updated without requiring manual intervention.

## Co-Existence of Opposing Trades (Long & Short Independence) & Mandatory Triple-Binding
- **Opposing Trades Co-Existence**: Short and Long trades can legitimate co-exist for the same symbol on the same calendar day (particularly in extended-hours markets like MCX Commodities, NYMEX, Crypto, and Forex where regime shifts or different strategy blueprints trigger opposing signals, e.g. morning `SHORT MISSILE` vs evening `LONG LIGHTNING`).
- **Strict Position Independence**: A `LONG` signal must **NEVER** overwrite, mutate, fill, trailing-stop-update, or close an active `SHORT` signal (and vice versa). Each trade direction represents an entirely independent position lifecycle.
- **Mandatory Triple-Binding on Webhook Updates (`TradeFill`, `TradeClose`, `TrailingSLUpdate`)**:
  1. **Direction Binding (MANDATORY)**: Direction matching must definitively resolve `LONG` vs `SHORT` by evaluating whether `action` or `type` contains `'LONG'`/`'BUY'` or `'SHORT'`/`'SELL'`. Strict string equality `=== 'LONG'` is prohibited because payloads transmit composite strategy strings (e.g. `LONG LIGHTNING`, `SHORT MISSILE`, `LONG SCALP`). If direction cannot be definitively established, fallback matching is aborted.
  2. **Entry Price Binding (MANDATORY)**: When an incoming webhook provides an entry price (`entryPrice`, `entry`), the candidate record in Supabase must match the price within a strict **±0.2% tolerance**. An order filled at `8,624.00` must **NEVER** match an order placed at `8,548.00`.
- **Preservation of Trade Lifespan (No Arbitrary Time Cutoffs)**: A valid executed trade can run for 5–6 hours, all day, or until its natural EOD exit. The backend must NEVER impose artificial time limits (such as an arbitrary 4-hour cutoff) on `TradeClose`, `TrailingSLUpdate`, `TradeFill`, or `TradeUpdate`. Trades remain active and valid until closed by their explicit exit conditions.
- **Safe Fall-Through to INSERT**: When a `TradeFill` webhook arrives and no open limit order matches on **Direction + Price**, the backend must **NEVER** guess or mutate an unrelated existing trade. It must gracefully fall through to the insert routine, recording the new trade cleanly as its own independent active position.

## Automatic & Immediate Deletion of Invalidated/Expired Limit Orders
- **Zero-Ghost Policy**: Whenever an unexecuted limit order is invalidated or expired in Pine Script (`status` or `trigger` contains `INVALID`, `CANCEL`, or `EXPIRE`), the webhook backend MUST immediately and permanently delete the record from Supabase via `.delete().eq('id', activeSignal.id)`.
- **Complete Removal from Future Consideration**: An invalidated or expired limit order represents an unfilled setup that no longer exists in the market. It must be completely expunged from the database so it can NEVER linger, pollute active signals, or be mistakenly matched or mutated by any subsequent trades (such as a later session trade on the same symbol).
- **No Orphaned Open Limits**: Unexecuted limit orders that do not fill within their market session must never survive across sessions to collide with subsequent trade fills.

## Original Trading Logic Inviolability (Zero Modifications to Entry, Exit, or SL)
- **Absolute Preservation of Original Logics**: Under NO circumstances should any modifications, overrides, artificial buffers (e.g. ATR cushions), bar-close requirements (`barstate.isconfirmed`), or mathematical adjustments be introduced to the user's original Pine Script indicator formulas for **Entry**, **Exits**, or **Stop Loss (SL)** levels.
- **Pure Touch-Based Execution Model**: Entry, Take Profit, and Stop Loss executions MUST remain strictly based on the user's original touch-based price levels (high/low price action). Do NOT alter stop distances or force bar-close delays.
- **Zero Backend Interference**: The backend webhook processors, Netlify functions, mobile application, and web dashboards must strictly record, reflect, and faithfully execute the exact empirical levels and alert payloads transmitted by the user's indicator without modification.

## Rejection Day Trade Consideration: Unconditional Signal Allowance on CPR Rejection Days
- **Validity of Day Type Classification**: Classifying the session into Day Types (`TYPICAL DAY`, `TRADING RANGE`, `EXPANDED TYPICAL DAY`, etc.) is legitimate and vital for market context and structural analysis. Session classification is not flawed.
- **Decommissioning of NCPR Gating**: In previous legacy versions, NCPR was used to override sideways day filters. In the authentic v7.0 master indicator, NCPR has been replaced by authentic `REJECTIONDAY`.
- **REJECTIONDAY Overrides Sideways Day Filter**: When price action rejects or penetrates CPR boundaries (`REJECTIONDAY = true`), trades are allowed even if the session is otherwise classified as sideways or trading range (`dayAllowed = not isSidewaysDay or isRejectionDay`). This ensures signals (`MISSILE`, `SCALP`, `LIGHTNING`) are fully considered on legitimate structural rejections.

## Strict Prohibition on Proposing Logic Alterations (Inviolability of User's Trading System)
- **Zero Counter-Proposals to User Trading Logics**: The assistant must **NEVER** suggest, recommend, or propose modifications, buffers, wider stops, swing-level shifts, or logic redesigns that run contrary to or modify the user's established trading systems and Pine Script rules.
- **Respect for Established System Logics**: The user's entry conditions, exit criteria, stop loss placement methods, and indicator mechanics are intentional, proprietary, and mathematically defined by the user. The assistant must respect them unconditionally without questioning or trying to "re-engineer" the trading rules.
- **Sole Scope of Assistant Responsibilities**: The assistant's responsibility is exclusively engineering excellence: ensuring flawless infrastructure, webhook processing, exact database synchronization, frontend accuracy, and pure fidelity to the user's alerts as transmitted.

## Version 1.5: Indicator Architecture, Zigzag Divergence Engine & Matrix Synchronization Rules
- **1:1 Dashboard Engine Parity**: `TLCS_Main_Dashboard_7Day_Matrix.pine` and `TLCS_Debug_Dashboard.pine` MUST maintain 100% mathematical, functional, and structural parity. When a signal (Missile, Reversals, Blueprints, Sequences, Divergences) triggers on any symbol, both dashboards MUST produce the exact same output.
- **Authentic Zigzag Divergence Engine**:
  - The indicator incorporates the authentic multi-swing Zigzag Divergence Engine supporting 8 selectable oscillator types (`rsi`, `cci`, `cmo`, `cog`, `mfi`, `roc`, `stoch`, `wpr`) with `ZigzagProperties` and `divZigzagLen = 13`.
  - Both **Regular Price Divergences** (`BullishDivergence`, `BearishDivergence`) and **Hidden Divergences** (`BullishHiddenDivergence`, `BearishHiddenDivergence`) are categorized and bitmask-packed into dedicated dashboard rows (`Price Divergences` and `Hidden Divergences`).
  - **4-Stage Filtering Pipeline**:
    1. Zigzag pivot anchor detection (minimum 3 swing pivots).
    2. Opposing slopes disagreement (`priceDirection != oscillatorDirection`).
    3. Sentiment and relative slope magnitude check (`sentiment = math.sign(oscRatio - priceRatio)`).
    4. Strict geometric trendline penetration filter (`for bar = startBar + 1 to endBar - 1`, disqualifying candidate if any intermediate close pierces the theoretical chord: `priceAtBar * dir > priceTheo * dir`).
- **Pine Script Variable Declaration Order**:
  - In `method divergenceSignal`, anchor variables `startBar = llastPivot.point.index`, `endBar = lastPivot.point.index`, `startPrice = llastPrice`, and `endPrice = lastPrice` MUST ALWAYS be declared BEFORE evaluating `if divergence != 0 and endBar > startBar` to avoid the fatal TradingView compiler error `Undeclared identifier 'endBar' (CE10272)`.
- **Per-Symbol Security Isolation (No Cross-Contamination)**:
  - In Pine Script v6, calling a single shared function containing series functions (`ta.ema`, `ta.sma`, `ta.highestbars`) or mutable state types (`SeqState`) across multiple `request.security()` calls causes cross-symbol state bleeding.
  - Dashboards MUST isolate each monitored symbol into its own dedicated calculation pipeline (`f_calc_sigs_1..9` and `f_calc_dt_1..9`) to ensure 100% independent series histories and state machines.
- **Uniform Matrix Row Background Aesthetics**:
  - Matrix data cells (columns 1 to 7) MUST uniformly share the left-side label cell background (`cellBg = c_label_bg`), eliminating harsh black background boxes.
  - High-contrast text colors MUST be enforced on cream/light backgrounds: bold dark emerald green (`color.rgb(0, 130, 0)`) for `▲`, bold crimson red (`color.rgb(204, 0, 0)`) for `▼`, bold dark amber (`color.rgb(190, 85, 0)`) for `▲▼`, and clean slate gray (`color.rgb(120, 120, 120)`) for empty cells (`-`).

## Version 1.0 Mobile Terminal: Analytics Hierarchy & Market Filters Standards
- **Analytics Tab Scroll Hierarchy (`activeTab === 'ANALYTICS'`)**:
  1. **Daily Signal Dashboard Matrix (Apex Position)**: Today's active parameter signals (`MISSILE`, `SCALP`, `LIGHTNING`, Day Type Blueprints, Trade Sequences) across active symbols MUST be positioned at the very top of the scrollable Analytics view (`space-y-3`) for immediate visibility without scrolling.
  2. **TLCS Signal Performance Metrics (EDGE) Header**: An institutional section header directly precedes the 7 market selection buttons:
     - **Title**: `TLCS Signal Performance Metrics (EDGE)` (rendered with canonical theme heading: `text-xs sm:text-sm font-black uppercase tracking-widest text-primary`).
     - **Subtitle**: `Filter active signals, win rates & performance metrics across markets.` (`text-[10px] sm:text-[11px] font-mono text-dim leading-tight`).
  3. **Market Filter Grid**: 3-row glassmorphic buttons for market segment filtering (`SYSTEM-WIDE`, `NIFTY 50`, `MCX COMMODITIES`, `NYMEX & COMEX`, `CRYPTO TOP 25`, `FOREX PAIRS`, `WORLD INDICES`).
  4. **Summary Stats Bar**: Realized performance KPI cards (Win Rate, Expectancy, Profit Factor, Calmar, Half-Kelly, Total Trades, W/L/BE).
  5. **This Week's Signal Performance & Achievement**: 7-day day-wise TP1-TP4 achievement metrics & returns.
  6. **Weekly Performance Edge**: Historical weekly performance edge logs.
  7. **Strategy Tearsheet**: Automated VectorBT performance equity curves and metrics iframe.

## Version 1.0: TLCS Screener Matrix START AFRESH & Intraday Signal Removal Protocol
- **START AFRESH Behavior**: Tapping **START AFRESH** on the TLCS Screener Matrix (`activeTab === 'SCREENER'`) MUST immediately and cleanly remove all TLCS Intraday Signals for the current week (`MISSILE`, `PRICE_DIV`, `SCALP`, `LIGHTNING`), allowing traders to start afresh from the current session.
- **Persistent Reset Timestamp (`screenerSignalsResetTs`)**:
  - The reset timestamp is recorded as `nowTs = Date.now()` and persisted to `localStorage` under `'tlcs_screener_signals_reset_ts'`.
  - In Section 1 (**TLCS SIGNALS 7-DAY MATRIX**), both `pivotBossScans` and incoming `daySigs` prior to `screenerSignalsResetTs` are filtered out.
  - When no new signals exist post-reset, Section 1 renders: `"No active Intraday Signals in the last 7 days."`.
- **Strict Preservation of Blueprints & Sequences**: Section 2 (**DAY TYPE BLUEPRINTS**) and Section 3 (**TRADE SEQUENCES**) are closed daily candle scans and MUST remain strictly preserved and unaffected by the Intraday Signal reset.
- **Bidirectional RESTORE Capability**:
  - Whenever `screenerSignalsResetTs` is active, an amber **`[RESTORE]`** button MUST be displayed in the matrix header and notification banner.
  - Tapping `[RESTORE]` purges the reset timestamp from state and `localStorage`, immediately restoring all historical intraday signals.
- **View Reset & Auto-Scroll**: Tapping **START AFRESH** automatically resets the market filter back to `ALL MARKETS`, expands the matrix if collapsed, triggers a background data refetch (`fetchStateRef.current()`), and smoothly scrolls horizontally to the `Today / Recent` view (`el.scrollWidth`).

## Version 1.0: Virtual Paper Portfolio Simulator Single 10 Lacs (₹10,00,000) Baseline
- **Single Standardized Preset Option**: The Virtual Capital selection panel MUST provide exclusively **`[10L]`** as the single preset button. All variant presets (`1L`, `5L`, `25L`) are permanently deprecated.
- **Uniform Market Baseline**: All market configurations in `DEFAULT_LOT_CONFIG` (`NIFTY 50`, `MCX COMMODITIES`, `NYMEX & COMEX`, `CRYPTO TOP 25`, `FOREX PAIRS`, `WORLD INDICES`, and `ALL MARKETS`) MUST initialize with `defaultCapital: 1000000` (₹10,00,000).
- **Default Forex Lot Size (100 Units)**: The default lot size and contract multiplier for all Global Forex pairs (`EURUSD`, `GBPUSD`, `USDJPY`, etc.) in `DEFAULT_LOT_CONFIG` and `paperSimulatedTrades` is strictly configured to **100 Units** (`mult = 100`, `qtyLabel = '100 Units'`), replacing legacy 10K units for institutional micro-lot simulation consistency.
- **Paper Portfolio Reset Baseline**: When the user taps **START AFRESH** in the Virtual Paper Portfolio, the simulated account balance MUST cleanly reset to **₹10,00,000**.

## Version 1.0: Sequential Metrics Sorting Parity & Disaster Recovery Backups
- **Canonical Sequential Sorting Anchor**: All chronological metric calculations across web (`dashboard.html`, `trade-metrics.js`) and mobile (`page.tsx`)—including **Consecutive Losses** and **Maximum Drawdown**—MUST sort closed trades using the canonical signal entry timestamp (`getSignalTime`), with `created_at` as the mandatory fallback tie-breaker.
- **System-Wide Metric Parity**: Enforces identical performance metrics across both platforms (**2 Consecutive Losses**, **-0.56% Max Drawdown**).

## Version 1.0: Strict Theme Uniformity for Headings & Subheadings and Sunday 00:00 IST Weekly Cron Schedule
- **Strict Theme Heading Uniformity**: All main headings across all tabs (`HUB`, `LOGS`, `MARKETS`, `INSIGHTS`, `ANALYTICS`, `SCREENER`, `Terminal Menu`) must uniformly use `text-primary` (`var(--text-primary)`), which dynamically maps to crisp white (`#ffffff`) on `THE LION` and `DARK`, and deep obsidian black (`#000000` / `#0f172a`) on `LIGHT` and `GRAY`. Rogue hardcoded colors (`#d5a342`, `text-blue-600 dark:text-blue-400`, `text-slate-900 dark:text-white`) are strictly prohibited.
- **Strict Theme Subheading Uniformity**: All subheadings throughout the application must uniformly use `text-dim` (`var(--text-dim)`), providing clean, readable contrast (`#475569` on Light/Gray, `#888899` / `#a0aec0` on Lion/Dark).
- **Weekly Cron Execution**: Scheduled aggregation in `TLCS_Website_Deploy/netlify/functions/cron-weekly-logs.js` and `.github/workflows/weekly-performance-cron.yml` is anchored to **`30 18 * * 0`** (Sunday 18:30:00 UTC = Sunday 24:00:00 / Monday 00:00:00 IST), automatically finalizing and publishing the completed calendar week's performance edge to `weekly_performance_logs` every Sunday at midnight IST without fail, with a pre-close sweep for traditional markets on Saturday (`30 18 * * 6`).
- **Disaster Recovery Repository Backups**: Complete uncompressed mirror trees and standalone `.zip` archives (excluding disposable dependencies and build caches) are permanently archived in `Project/Backups/` and mirrored to `Documents/Backups/`.

## Version 1.0: Institutional Trade Distribution Section (Web & Mobile Parity)
- **Apex Positioning**: Positioned prominently at the apex of the Website Knowledge Base (`blog.html`) directly above the live parameter tables, and inside the mobile app (`page.tsx`).
- **Bold Main Heading & Dynamic Theme Background**:
  - The header **`TRADE DISTRIBUTION`** is rendered as a prominent, bold main title (`font-size: 2.2rem; font-weight: 900; font-style: italic; uppercase; color: var(--text-primary, var(--text-main, #ffffff))`).
  - The card background strictly binds to theme CSS variables (`background: var(--card-bg, rgba(15, 20, 30, 0.9)); border: 1px solid var(--card-border, rgba(255, 255, 255, 0.12));`). The background dynamically morphs across all user-selected theme skins (`THE LION`, `DARK`, `LIGHT`, `GRAY`), strictly avoiding rigid static black or white backgrounds.
- **Interactive Multi-Timeframe & Multi-Unit Controls**:
  - Timeframe toggles: **`TODAY`**, **`WEEK`**, **`MONTH`**, **`QUARTER`**, **`YEAR`**.
  - Metric Unit toggles: **`₹`** (Rupee P&L based on market lot multipliers and USD/INR exchange rate `87.5`) and **`%`** (Exact Percentage Return from `metadata.exact_pct`).
- **Upright Baseline Alignment & Loss Portion Flipped Above Line**:
  - The legacy downward-hanging loss layout is permanently deprecated. Both **Losses (Red)** and **Wins (Green)** now rise **upwards above the horizontal dashed baseline line** (`border-t border-dashed border-zinc-400/80` or `rgba(255,255,255,0.25)`).
  - Every bar column is anchored to the bottom baseline (`items-end` / `justify-content: flex-end`), eliminating the previous split where losses hung downward below the line.
  - Flipped loss bars (`isLoss`) extend upward with top rounded corners (`rounded-t-md` / `border-radius: 4px 4px 0 0`), upward gradient (`from-rose-600 via-rose-500 to-rose-400`), and red glow highlights.
  - Breakeven trades (`0.00%`) sit directly on the baseline as a clean flat indicator pill (`3px` height).
  - **Direct Side-by-Side Asymmetric Comparison**: Traders can immediately compare the flat, controlled ceiling of the loss tail against tall green winners on the exact same scale, eliminating 50% dead vertical space.
  - **Bounds & Pills Placement**: X-axis bounds (`Min: -X%`, `0.00%`, `Max: +Y%`) and `W / L / BE` pills row sit directly beneath the horizontal baseline line.
- **KPI Callouts & Footnote**:
  - Real-time trade count summary badge: `X trades (YL / ZW / BE)`.
  - Largest winning trade callout: `↑ largest +₹... / +X.XX%`.
  - Institutional trend-following signature footer: *"Many small losses, a few large winners — the trend-following signature"*.

## Version 1.0: LOGS Tab Uniformity & HUB Styling Parity (Mobile App)
- **Header Uniformity**: The LOGS tab (`activeTab === 'ALERTS'`) must strictly match the HUB tab header hierarchy (`TLCS AI (ALERTS INTELLIGENCE)` subtitle, `RECENT TRADES` with glowing `<Bell />` icon, and `🎓 Novice Mode: OFF/ON` toggle button).
- **Executive 10 Stats KPI Cards Strip**: Added to the apex of the LOGS tab matching HUB tab's 2-row × 5-column layout (`ACTIVE LIMITS`, `LIVE TRADES`, `CLOSED TRADES`, `TODAY'S SUCCESS`, `TODAY'S PROFIT FACTOR`, `WEEKLY TRADES`, `WEEKLY SUCCESS`, `WEEKLY PROFIT FACTOR`, `WEEKLY EXPECTANCY`, `WEEKLY CALMAR`) using `getGridCardTheme` glass gradient styling.
- **Trade Distribution 8 KPI Cards**: Rendered with identical HUB glass gradient backgrounds, subtle borders, and smooth rounded corners (`rounded-[14px] sm:rounded-2xl`).
- **Interactive Filter Pills**: Category filters (`ALL`, `NIFTY`, `MCX`, `NYMEX`, `CRYPTO`, `FOREX`, `WORLD`) and Level filters (`B/E`, `SL`, `TRAIL`, `TP1`, `TP2`, `TP3`, `TP4`, `EMA`, `DIV`, `EOD`, `ACTIVE LIMITS`, `LIVE TRADES`) use HUB tab's glowing blue/emerald glass pill styles with pulsing live dot for `LIVE TRADES`.
- **Recent Trade Audit Logs Micro-Cards Grid**: Every trade log card is rendered with the full **6-microcard layout**:
  1. `ENTRY`: Green glass micro-card with entry price and fill timestamp.
  2. `STOP LOSS`: Red glass micro-card with price and risk distance.
  3. `OUTCOME`: Color-coded micro-card with percentage return pill (`exact_pct`) and hold duration.
  4. `TRAIL SL`: Blue glass micro-card with dynamic trail level and secured profit/breakeven state.
  5. `TARGET / EXITED AT`: Amber (`TARGET`) during active state, flipping to Green (`EXITED AT`) upon trade close.
  6. `PAYOUT (R)`: Purple glass micro-card with realized or projected R:R multiplier.
- **Multi-Device Responsiveness**: The micro-card grid must use `grid-cols-2 min-[380px]:grid-cols-3 sm:grid-cols-3 md:grid-cols-6 gap-1.5` to adapt cleanly across compact mobile screens, standard smartphones, tablets, and desktop displays.

## Version 1.0: Canonical Manifest & Release Architecture
- **Canonical Package Manifests**: All repository package manifests (`Tv-Alert-Mobile/package.json`, `TLCS_Website_Deploy/package.json`) are locked to canonical version **`1.0.0`**.
- **Git Release Tagging**: Official Git Tag **`v1.0`** is anchored to the release commit across `Tv-Alert-Mobile`, `TLCS_Website_Deploy`, and the root `Project` repository.
- **Zero-Ambiguity Single Source of Truth**: Production Netlify deployments automatically deploy and serve this release.

## Version 1.0: Universal Multi-Skin Design System & Cross-Tab Architectural Parity
- **Cross-Tab Design System Parity**: All 5 tabs of the mobile application (`HUB`, `LOGS`, `MARKETS`, `INSIGHTS`, `ANALYTICS`) are governed by the canonical `.wc-card-*` and `.wc-table-*` universal theme framework.
- **Theme-Adaptive Micro-Cards (`.wc-card-*`)**:
  - `wc-card-green`: Jade/emerald gradient with glowing green borders. In **The Lion** skin, infused with rich `#070d08` obsidian and `#27c93f` reflections; in **Slate**, high-contrast forest green; in **Light**, crisp translucent mint.
  - `wc-card-red`: Ruby crimson styling for drawdowns, losses, and negative metrics.
  - `wc-card-blue`: Cyan/sapphire glow for execution metrics, trades counts, and Sharpe/Sortino ratios.
  - `wc-card-amber`: Infused with Lion Gold (`#f2c64b`) reflections for Profit Factor and Expectancy.
  - `wc-card-neutral`: Sleek obsidian/slate frosted card with subtle ambient borders for neutral breakdowns (e.g. `WIN / LOSS / B/E`, Equity Curve).
- **Institutional Table System (`.wc-table-card` & `.wc-table-thead`)**:
  - Replaces flat borders with high-depth blurred glass containers, gold-tinted headers in **The Lion**, crisp slate headers in **Slate**, and bright clean cards in **Light**.
- **MARKETS Tab Parity**: Both `MARKET WIDE PERFORMANCE` and all individual market cards (`NIFTY`, `MCX`, `NYMEX`, `CRYPTO`, `FOREX`, `WORLD INDICES`) strictly use the 14-metric micro-card grid layout with zero plain unbordered text boxes.
- **ANALYTICS & INSIGHTS Tab Parity**: All statistical summary bars, parameter filter buttons, and data tables bind directly to the canonical `.wc-card-*` and `.wc-table-*` definitions across all visual skins (`THE LION`, `DARK`, `LIGHT`, `GRAY`, `AUTO`).

## Version 1.0: Pine Script Indicator Architecture (`TLCS_Live_Pivot_Alerts.pine`) & Header Layout
- **Single Unified Top Header Bar (`tbl_bias`)**: The top header text MUST use a single responsive 3-column table configured at `position.top_center` (3 rows, 0 border, with Row 0 as a 1-line blank spacer to prevent collision with top indicator status lines):
  - **Row 0**: Blank spacer line (`" "` in `size.small`) shifting the entire display down by one line.
  - **Row 1 Left (35% width)**: `dX` (Market Position / Value Area Bias, e.g. `IN RANGE / OUT OF VALUE`) in `size.tiny` text, left-aligned (`text.align_left`).
  - **Row 1 Right (35% width)**: `mX` (Day Type Blueprint, e.g. `TREND DAY / DOUBLE DISTRIBUTION TREND / EXPANDED TYPICAL`) in `size.tiny` text, right-aligned (`text.align_right`).
  - **Row 2 Center (30% width)**: `c1` (Opening Bias, e.g. `REJECTED BEARISH`) in `size.normal` text, centered (`text.align_center`).
- **Prohibition on Duplicate Header Tables**: Standalone tables on `position.top_right` (e.g. `perfTablecX`) or `position.top_left` are strictly prohibited to prevent text overlay duplication on TradingView.
- **6 Decoupled Trade Execution Arrays**: The indicator execution engine processes 6 decoupled strategy sessions:
  1. `missileSessions`: `LONG MISSILE` / `SHORT MISSILE` (`JustMissileBuy` / `JustMissileSell`)
  2. `scalpSessions`: `LONG SCALP` / `SHORT SCALP` (`JustScalpBuy` / `JustScalpSell`)
  3. `currentSessions`: `LONG LIGHTNING` / `SHORT LIGHTNING` (`LightningBuy` / `LightningSell`)
  4. `divergenceSessions`: `LONG DIVERGENCE` / `SHORT DIVERGENCE` (`DivergenceBuy` / `DivergenceSell`)
  5. `hiddenDivSessions`: `LONG HIDDEN DIVERGENCE` / `SHORT HIDDEN DIVERGENCE` (`HiddenDivBuy` / `HiddenDivSell`)
  6. `extremeRevSessions`: `LONG EXTREME REVERSAL` / `SHORT EXTREME REVERSAL` (`ExtremeReversalBuy` / `ExtremeReversalSell`)
- **Divergence Strategies Exemption (Regular `D` & Hidden `H`)**:
  - **No H4 / L4 Boundary Constraints**: Divergence signals do **NOT** follow any H4 / L4 level rules or Camarilla boundary gating. They are pure oscillator-to-price momentum divergence patterns.
  - **Exempt from Day Types**: Strictly **EXEMPT** from day types, sideways filters, and breakout level filters (`dayAllowed` / `longAllowed` / `shortAllowed`).
  - **Hidden Divergence (`H`)**: Initiated when candle structure develops within CPR boundaries (`hBullInsideCPR` / `hBearInsideCPR`).
  - **Regular Divergence (`D`)**: Decoupled standalone strategy triggered directly upon confirmed multi-swing momentum divergence.
- **Power Candle Midpoint Bounce & Scalp Architecture**:
  - Power Candles (`GrS` / `ReS`) are discrete reaction candles triggered by momentum + support/resistance rejection (`Gr1..Gr15` / `Ra1..Ra15`).
  - Midpoints (`grsMid` / `resMid`) persist and can signal **multiple trades** on successive pullbacks/bounces until explicitly **invalidated**.
  - `grsMid` is invalidated and cleared (`grsMid := na`) only when price closes below the level (`close < grsMid`) or on a new day session reset (`new_day`).
  - `resMid` is invalidated and cleared (`resMid := na`) only when price closes above the level (`close > resMid`) or on a new day session reset (`new_day`).
  - `ScalpBuy` / `ScalpSell` entries strictly require price to test and bounce off an active Power Candle 50% midpoint (`bouncedOffActualGrsMid` / `bouncedOffActualResMid`).

- **On-Chart Plot Markers Standard**:
  - Regular Divergence: Lime/Maroon `D` text labels (`shape.labelup` / `shape.labeldown`)
  - Hidden Divergence (CPR): Teal/Orange `H` text labels (`shape.labelup` / `shape.labeldown`)
  - Lightning: Teal/Maroon Stars (`★`) and Lime Bolts (`⚡`)
  - Extreme Reversal: Aqua/Fuchsia `EXT REV` text arrows (`shape.arrowup` / `shape.arrowdown`)
  - Missile: Green Triangle Up (`shape.triangleup`) / Red Triangle Down (`shape.triangledown`)
  - Scalp: Green Diamond (`shape.diamond`) / Red Diamond (`shape.diamond`)
  - Bounce: Large Green Arrow Up (`BounceUp`) / Large Red Arrow Down (`BounceDown`)
  - Active Trade Level Visuals: Entry level (`⏳ ` when pending unfilled limit, flipping to `🔰 ` or `⚡ ` upon fill), Stop Loss level (`⛔ `), Target level (`🎯 `), and Trailing Diamond (`◆`).

## Virtual Paper Portfolio Simulator & P&L Engine Architecture
- **Dual P&L Modeling Principles**:
  - **`NET P&L` (Logs / Edge Intelligence Tab)**: Evaluates a **Normalized Percentage Edge** (`(metadata.exact_pct / 100) × ₹1,00,000`). Standardizes strategy performance to an invariant ₹1 Lakh notional allocation per trade to isolate strategy quality from physical contract multiplier differences.
  - **`REALIZED P&L` (Screener / Virtual Paper Portfolio Tab)**: Evaluates a **Physical Lot Multiplier Model** (`Points Diff × Contract/Share Multiplier × FX Rate`) across an account balance of ₹10,00,000. Accurately simulates cash returns using actual instrument contract quantities (e.g. 0.1 BTC for Crypto, 65 Qty for NIFTY, 100 Shares for Equities, 100 bbl for MCX/NYMEX Crude, 10,000 Units for Forex).
- **Paper Portfolio Reset & Signal Integrity (`paperResetTs`)**:
  - `paperResetTs` MUST default to `null` on mount. It must **NEVER** auto-initialize to `Date.now()` on page load, as doing so erroneously filters out all historical and intraday signals generated before the user opened the browser.
  - The Paper Portfolio header includes a dedicated **`RESTORE`** button whenever `paperResetTs` is active, allowing users to restore full signal history and undo a previous reset.
- **Harmonized 6-Metric KPI Tiles**:
  - All 6 KPI cards across both heading rows in the Virtual Paper Portfolio (`Net Worth`, `Realized P&L`, `Win Rate`, `Expectancy`, `Calmar`, `Avg Win/Loss`) MUST share identical title styling (`text-blue-600 dark:text-blue-400 font-mono font-black uppercase`) and consistent glassmorphic container aesthetics.

## Standalone Black Box Signal Engine & Parity Verification Protocol
- **Autonomous Python Core (`algo_engine/`)**: The system includes a fully standalone, tick-by-tick Python algorithmic engine operating independently of TradingView webhook dependencies:
  - **Pivots & CPR Core (`pivots.py`)**: Camarilla $H_1\text{–}H_5, L_1\text{–}L_5$, Central Pivot Range (Pivot, TC, BC), and triple Typical Price EMAs (8, 21, 34).
  - **Day Type Classifier (`day_types.py`)**: Port of all 5 Day Type Blueprints (*Rejection Day, Absorption Day, Failed New High/Low, Outside Day, Stop Run Day*) and 4 Trade Sequences.
  - **12 Strategy Triggers (`strategies.py`)**: All 6 Long and 6 Short setups with strict touch-point gating (`low < H4` for buy / `high > L4` for sell).
  - **Stateful Trade Manager (`trade_manager.py`)**: Immutable limit order level locking, fill gating on subsequent bars (`bar_index > signal_bar_index`), TP1 break-even stop shifts, step trailing to TP3, dynamic EMA exits, and EOD session closures.
- **Institutional Shadow Mode Protocol**:
  - Parallel execution: TradingView alerts remain the primary production stream on the `signals` table.
  - Shadow execution: The standalone engine streams signals in real time to the `shadow_signals` table in Supabase.
  - Zero subscriber disruption: Regular users receive uninterrupted production data while internal auditing occurs simultaneously.
- **Parity Benchmarking Criteria (`parity_audit.py`)**:
  - Parity Score target: $\ge 99.0\%$ overall match across triggers, timestamps, and outcomes.
  - Level Fidelity target: $\ge 99.0\%$ within a $\pm 0.1\%$ pricing error bound.
  - Exact Percentage Single Source of Truth: Injected directly to `metadata.exact_pct` upon signal resolution.

## Admin-Only Gating Protocol for Engine Controls & Parity Tooling
- **Strict Public / Subscriber Isolation**:
  - The Engine Source Selector (`⚡ TV PROD`, `🔲 BLACK BOX LIVE`, `⚖️ PARITY AUDIT`), Shadow Mode telemetry banner, and Parity Audit Screen must **NEVER be visible to regular subscribers, public visitors, or unauthenticated users**.
  - Access is restricted exclusively to administrators and platform owners.
- **Canonical Admin Authorization Model**:
  - Evaluated on mobile (`page.tsx`) and web (`dashboard.html`, `auth.js`, `admin.html`):
    - Whitelisted strictly to the authorized admin user accounts:
      1. `owner@tlcs.com`
      2. `vishantmeshram@gmail.com`
      3. `thelioncapitaladvisors@gmail.com`
      4. `connect@thelioncapitalsolutions.com`
    - No other user or email domain (including `@thelioncapitaladvisors.com` or `admin@thelioncapitaladvisors.com`) may EVER be granted admin status without explicit prior owner instruction.
    - All Menu / Admin Panel options, clear alerts controls, database sentinels, autonomous repair agents, and parity tools are strictly restricted to these approved admin users.
- **Zero UI Leakage & Client-Side Fail-Safe**:
  - **Web Dashboard**: `#engine-source-selector` MUST have default CSS `style="display: none;"`. It is revealed via `display: flex;` only after async Supabase authentication verifies admin status.
  - **Mobile App**: UI elements are wrapped inside `{isAdmin && ( ... )}` guards.
  - **Automated Client Fallback**: Both clients must enforce an automatic reset back to `'TV'` feed if a non-admin client state is tampered with or resolves with `engineSource !== 'TV'`.

## Cumulative Equity Curve & Tearsheet Container Standards
- **Plotly Axis & Margin Padding**:
  - To prevent X-axis time labels and Y-axis equity percentages from clipping into table headers or bottom navigation bars, charts must enforce:
    - Minimum height: `min-h-[440px] sm:min-h-[460px]` with matching explicit height `h-[440px] sm:h-[460px]`.
    - Margins: `margin: { l: 48, r: 24, t: 36, b: 75, pad: 4 }`.
    - Automargin: `xaxis: { automargin: true }` and `yaxis: { automargin: true }`.
    - Legend position: `y: -0.22` with horizontal orientation to stay well below X-axis tick labels.

## Market Filter Pills Visual Standards
- **Zero Ghost Vertical Spacing**:
  - Market filter buttons across Analytics, Screener, and Paper Portfolio must eliminate line-height inflation:
    - Container line height: `leading-none`.
    - Icon emoji and title labels: explicit `leading-none`.
    - Subtitle badge wrapper: `flex items-center w-full min-w-0 overflow-hidden` without margin-top (`mt-0`).

## Version 2.0 Security Hardening, Menu Gating & Canonical Baseline (20 Sept 2026)
- **Strict Authorized Admin Whitelist Mandate**:
  - The entire platform across Web (`TLCS_Website_Deploy`), Mobile (`Tv-Alert-Mobile`), and Netlify serverless functions recognizes authorized admin accounts:
    1. `owner@tlcs.com`
    2. `vishantmeshram@gmail.com`
    3. `thelioncapitaladvisors@gmail.com`
    4. `connect@thelioncapitalsolutions.com`
  - **Zero Wildcard or Unregistered Admins**: All wildcard domain checks (e.g. `@thelioncapitaladvisors.com` or `admin@thelioncapitaladvisors.com`) are strictly eliminated.
  - **No Admin Self-Registration**: `AuthGuard.tsx` enforces `role: 'user'` for all non-approved accounts upon registration or login, preventing unauthorized privilege escalation.
- **Top Header Menu & Admin Panel Gating**:
  - **Mobile Terminal (`page.tsx`)**: The top header `<Target /> Menu` button is rendered **exclusively** when `isAdmin === true`. Standard subscribers and public users see only the Logout button.
  - **Web Dashboard (`auth.js`)**: The desktop header `⚙️ Admin Panel` button and mobile drawer `Admin Panel` / `🗑 Clear Alerts` links are rendered **exclusively** when `isAdmin === true`.
  - **Settings Drawer Internal Gating**: Within the settings drawer, sensitive maintenance controls (`24/7 Database Sentinel`, `Autonomous Audit Agent`, and `Clear All Alerts`) are wrapped inside `{isAdmin && ( ... )}`.
- **Backend Netlify & Next.js API Route Security**:
  - All administrative and mutating endpoints (`system-audit`, `test-telegram`, `test-instagram`, `admin-clear-signals`, `admin-delete-item`, and their Next.js API routes) verify that the authenticated caller's email strictly matches `APPROVED_ADMIN_EMAILS`.
  - All automated scheduled crons (`cron-heal-outcomes`, `cron-eod-close`, `cron-weekly-logs`, `cron-keep-alive`) require a valid `CRON_SECRET` bearer token in the `Authorization` header.
  - Error messages rendered in HTML or alerts are strictly sanitized against cross-site scripting (XSS).
  - Security headers are enforced in `_headers` (Content-Security-Policy, HSTS, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`).
- **Canonical Day Type Blueprint Standardization (`Failed New High/Low Blueprint`)**:
  - The 5 Day Type Blueprints across Pine Script, Web Dashboard, Mobile PWA, and Python Algo Engine are strictly:
    1. `Rejection Day Blueprint`
    2. `Absorption Day Blueprint`
    3. `Failed New High/Low Blueprint`
    4. `Outside Day Blueprint`
    5. `Stop Run Day Blueprint`
  - **Unification of FNL and FNH**: "Failed New Low Blueprint" and "Failed New High Blueprint" are permanently merged into the single canonical row **`Failed New High/Low Blueprint`**:
    - Pine Script (`TLCS_Main_Dashboard_7Day_Matrix.pine`): `f_render_matrix_row(dash1, currentRow, "Failed New High/Low Blueprint", bullFnl, bearFnh, txtSize)` displays green ▲ for Bullish FNL and red ▼ for Bearish FNH.
    - Web Dashboard (`screener.js`, `dashboard.html`, `blog.html`): `blueprintCategories` `FNH_FNL` label is `'Failed New High/Low Blueprint'`.
    - Mobile Terminal (`page.tsx`): 7-Day Matrix and Alerts Dashboard label is `'Failed New High/Low Blueprint'` (short badge: `FNH/L`).
    - Black Box Engine (`day_types.py`): Returns `"Failed New High/Low Blueprint (Bullish)"` and `"Failed New High/Low Blueprint (Bearish)"`.
  - **Zero Terminology Alterations**: Variant terminology (`Failed Breakout`, `Retest`, `Fade`, `Continuation`) is strictly prohibited.
- **Platform Version 2.0 Baseline**:
  - All project packages standardized to Version `2.0.0` (`TLCS_Website_Deploy/package.json` and `Tv-Alert-Mobile/package.json`).
  - Terminal header: `TLCS TERMINAL v2.0`.
  - Script cachebusters and web footers: `v2.0` / `?v=2.0`.

## Version 3.0 Unified Signal Architecture & Platform Baseline (22 Sept 2026)
- **Unified Global Signal Feed on LOGS Tab**:
  - The previous split between "LIVE ACTIVE TRADES" and "DISPATCHED SIGNALS & ALERTS" on the LOGS tab is consolidated into a single unified `GLOBAL SIGNAL FEED & EXECUTION LOG` stream.
  - Active trades, filled limits, pending limit orders, and closed executions are unified into a single chronological feed with clear status badges, eliminating fragmentation and improving mobile user experience.
- **Platform Information Architecture & Reorganization (HUB & LOGS Tabs)**:
  - The `TLCS ALERTS DASHBOARD` section (showing today's Parameter Matrix, Trade Sequence matrix, Extreme Reversal, and Breakaway metrics) is positioned at the top of the **HUB** tab.
  - The `NORMALIZED TRADE PERFORMANCE` section (P&L per trade distribution, asymmetric frequency bell curve histogram, and institutional KPI strip) is positioned directly below `TLCS ALERTS DASHBOARD` on the **HUB** tab, followed by `TLCS LIVE OPTION CHAIN`.
  - The `TRADE GUIDANCE` section (Execution metrics, 2-row performance grid, and Data Source toggle) is positioned at the top of the **LOGS** tab, directly above the `GLOBAL SIGNAL FEED`.
  - **Equalized Section Headings**: Standardized `TRADE GUIDANCE`, `TLCS ALERTS DASHBOARD`, and `GLOBAL SIGNAL FEED` to identical `h2 text-xl sm:text-2xl font-bold italic tracking-tighter uppercase leading-[1.1]` typography with `size={22}` accent icons and matching monospace subtitles, eliminating typography disparity.
- **Global Version 3.0 Branding**:
  - Mobile terminal header: `TLCS TERMINAL v3.0`.
  - SIEM app init log: `Terminal V3.0 initialized`.
  - Daemon indicator: `Active Daemon v3.0`.
  - Web footers & script cachebusters: `v3.0` / `?v=3.0`.
  - Package versions across all projects: `3.0.0` (`TLCS_Website_Deploy/package.json` and `Tv-Alert-Mobile/package.json`).

## Version 3.1 Top 100 Liquid NSE Stocks 15-Minute Black Box Scanner Integration (23 Sept 2026)
- **Top 100 NSE Liquid Universe via Black Box**:
  - Top 100 liquid NSE stocks are evaluated via the standalone Python Black Box algo engine (`algo_engine`) and NOT via TradingView webhook alerts.
  - Official Dhan Scrip Master (`https://images.dhan.co/api-data/api-scrip-master.csv`) is mapped in `algo_engine/data/dhan_nse100_symbols.json` and `algo_engine/data/nse_top100_master.py`.
  - Corporate actions & renames mapped: Tata Motors (`TMPV`/`TMCV`), Zomato (`ETERNAL`), LTIMindtree (`LTM`).
- **DhanHQ 15-Minute Market Data Feed**:
  - `algo_engine/feeds/dhan_feed.py` implements `fetch_intraday_candles(symbol, interval=15)` querying `POST https://api.dhan.co/v2/charts/intraday`.
  - `fetch_daily_levels(symbol)` calculates Camarilla (H4/L4) and CPR levels from previous session OHLC.
  - Graceful fallback/simulation mode active when credentials are absent or outside market hours.
- **Autonomous Multi-Strategy Scanner**:
  - `algo_engine/nse100_scanner.py` and `algo_engine/run_nse100_scanner.py` scan all 100 stocks across 13 strategy categories with strict H4/L4 touchpoint gating (`low < H4` for buys, `high > L4` for sells).
  - Detected active signals sync into Supabase `shadow_signals` with `source: 'blackbox_dhan'`.
- **HUB Tab Alerts Dashboard Integration**:
  - Mobile terminal (`Tv-Alert-Mobile/src/app/page.tsx`) merges active Black Box detections from `shadow_signals` into the `TLCS ALERTS DASHBOARD` on the HUB tab.
  - Black Box stock tickers display a high-visibility `⚡` lightning badge in the `Current Signal` cell.
  - Webhook signals, trade guidance cards, execution logs, and live portfolio metrics remain 100% untouched and isolated.
- **Authentication & Deployment**:
## Version 4.0 Platform Baseline: Standalone DhanHQ Mini-Project & Dual-Feed Synchronization (23 Sept 2026)
- **Global Version 4.0 Baseline**:
  - Standardized across mobile app (`Tv-Alert-Mobile`), web app (`TLCS_Website_Deploy`), and quant algo engine (`algo_engine`) to Version `4.0.0` / `v4.0`.
  - Mobile terminal header: `TLCS TERMINAL v4.0`.
  - Daemon status pill: `Active Daemon v4.0`.
  - SIEM init log: `Terminal V4.0 initialized`.
  - Web footers and engine badges: `Deterministic Engine v4.0` / `v4.0`.
  - Service worker cache: `tlcs-website-cache-v4.0.0`.
  - Algo engine version tag: `"engine_version": "4.0.0"` in `algo_engine/shadow_pipeline.py`.
- **HUB Tab Standalone DhanHQ 100 Mini-Project**:
  - **Strict Multi-Layer Isolation Mandate**: The Top 100 Liquid NSE Black Box Scanner powered by DhanHQ is strictly visible on the HUB tab (`activeTab === 'DASHBOARD'`) and LOGS tab of the mobile application.
  - **Zero Web Exposure**: The web application (`TLCS_Website_Deploy`) NEVER queries or renders DhanHQ blackbox signals.
  - **Zero Cross-Tab Bleed on Webhook Production Tabs**: DhanHQ signals are strictly excluded from calculations in `MARKETS`, `ANALYTICS`, `ADMIN`, and `RESEARCH`. Production portfolio KPIs, win rates, and trade cards remain 100% bound to TradingView webhooks.
  - **Interactive Filter Toggle Button**: Positioned above the `TRADE GUIDANCE` section on the HUB tab, enabling instant toggling between `📡 WEBHOOK SIGNALS` and `⚡ DHANHQ 100 (BLACK BOX ⚡)`.
  - **Dynamic TRADE GUIDANCE 10-KPI Performance Grid**:
    - When `WEBHOOK SIGNALS` is active: displays canonical TradingView webhook performance.
    - When `DHANHQ 100` is active: the 10 KPI metric cards dynamically compute isolated performance for the 100 liquid stocks (Active Limits, Live Trades, Today's Closed Trades, Today's Success Rate, Today's Profit Factor, Weekly Trades, Weekly Success Rate, Weekly Profit Factor, Weekly Expectancy, and Weekly Calmar).
    - **Weekly Calmar Ratio Parity**: The 10th card displays `WEEKLY CALMAR` across both data sources (`Weekly Gain % / Max Drawdown %`), replacing arbitrary static universe counts with a mathematically rigorous risk-adjusted performance metric.
  - **Standalone Parameter Status Card**: Displays universe size (Top 100 Liquid NSE), timeframe (15-Min intervals), gating rule (H4/L4 touchpoint), and isolation status.
  - **Source-Gated TLCS ALERTS DASHBOARD**: When `DHAN` mode is selected, the parameter matrix and blueprint tables display strictly active Black Box signals; when `WEBHOOK` mode is selected, they display strictly active webhook signals.
  - **Light Theme Contrast & Lucid Readability Mandate**: All standalone DhanHQ cards, info banners, and KPI labels strictly enforce dual-theme high contrast (`text-fuchsia-800 dark:text-fuchsia-300`, `bg-fuchsia-50 dark:bg-fuchsia-950/40`, `border-fuchsia-300 dark:border-fuchsia-800`, `text-slate-900 dark:text-white`), completely eliminating washed-out or low-contrast text in Light Mode.
- **LOGS Tab Dual-System Global Signal Feed & Histogram Synchronization**:
  - **Dual-System Interactive Toggle**: Integrated directly atop the `GLOBAL SIGNAL FEED & EXECUTION LOG` on the LOGS tab: `[ 📡 TV PROD | ⚡ BLACK BOX LIVE ]`.
  - **Synchronized Global Signal Feed**: Dynamically filters signal cards, execution badges, and status counters strictly based on the chosen system toggle (`dhanFeedMode === 'DHAN' ? isBlackBox : !isBlackBox`).
  - **Interactive Normal Distribution Toggle**: Toggle between live execution trade feeds and statistical bell-curve distribution data for both TV Prod and DhanHQ Black Box engines.
  - **Enhanced Typography on Distribution Histogram**: Category headers formatted with `text-[11px] font-black uppercase tracking-wider text-slate-800 dark:text-white` and metric values with `text-xs font-black tracking-tight` for lucid readability across desktop and mobile.
- **Quantitative Execution Safeguards & Mathematical Rigor**:
  - **2:00 PM IST (14:00 IST) Entry Cutoff Mandate**: The autonomous DhanHQ Black Box scanner (`algo_engine/nse100_scanner.py`) strictly halts signal generation at 14:00 IST to prevent late-session gamma whipsaws and liquidity decay. No new limit orders or active trades may be initiated after 14:00 IST.
  - **Automated Market Close (15:30 IST) Limit Order Cancellation**: All unexecuted limit orders remaining open at 15:30 IST are transitioned to `status: 'CANCELLED'`, `outcome: 'CANCELLED'`. Unexecuted limits MUST NEVER count as breakeven or closed trades in win rate calculations.
  - **Strict Fill Verification Mandate**: Only signals that recorded an actual fill (`TRADE ACTIVE`, `⚡`, `real_entry_time`, or `TradeFill`) qualify as live active or closed trades.
- **Strict Trade Lifecycle Timestamping & Anti-Future Datestamp Mandate (24 Sept 2026)**:
  - **Deterministic Lifecycle Milestones**: Every trade across both Webhook and Black Box pipelines MUST be strictly time- and date-stamped across every state transition:
    1. **Genesis / Signal Trigger**: `signal_ts` (ISO string from Pine Script `timenow` / engine bar timestamp).
    2. **Order Placement**: `created_at` (Supabase insertion timestamp).
    3. **Execution Fill**: `metadata.real_entry_time` (recorded upon `TradeFill`, `TradeUpdate`, or active fill confirmation).
    4. **Trailing SL Adjustments**: `updated_at` / `metadata.trail_sl_updated_at` (recorded upon each dynamic trailing ratchet).
    5. **Target Touches**: `metadata.tp1_hit_at`, `metadata.tp2_hit_at`, etc.
    6. **Realized Exit**: `exit_at` / `metadata.closeDate` (exact timestamp of exit fill).
  - **Zero Future Timestamps Rule**: Under NO circumstances may an exit timestamp (`exit_at`) or status update be stamped in the future (`> Date.now()`). Fabricating future session close datestamps (e.g. stamping `15:30 IST` on a trade when the current time is `07:35 AM IST`) is strictly prohibited. If an automated script processes a trade, its timestamp must be capped strictly at `Date.now()`.
  - **Early Morning Session Protection (GIFT NIFTY & MCX)**: Continuous contracts such as `NIFTY1!` (GIFT NIFTY / NSE IX) initiate trades as early as `06:30 AM IST`. EOD market closure sweeps (`cron-eod-close.js`) MUST verify that any trade created on the current calendar day (`isCreatedToday`) is NEVER force-closed during morning hours (`istHours < 9.0`). Trades created today may ONLY be closed after their official session close (`istHours >= 15.5` for NSE, `istHours >= 23.5` for MCX).
  - **Ab-Initio Limit Invalidation Protection Rule**: When a limit order is placed, if the price immediately opens or gaps beyond the stop loss on the subsequent bar without an execution fill (`TradeFill`, `TradeUpdate`, or `real_entry_time`), the limit is invalidated ab-initio. The backend and frontend must treat such signals as `CANCELLED` and purge them under the ghost-trade cleanup rule, strictly preventing phantom losses from penalizing portfolio win rates.
- **Quant Strategy Pipeline Ingestion**: `algo_engine/nse100_scanner.py` streams 15m OHLC candles from DhanHQ, evaluates Camarilla H4/L4 touchpoints, CPR, EMAs, ATR, and Value Area, and streams detections into Supabase `shadow_signals` with `source: 'blackbox_dhan'` and full metadata.

## Version 4.0 Platform Baseline: Complete UI Source Synchronization & DhanHQ Safe Simulation Architecture (24 Sept 2026)
- **Bidirectional Engine & UI Source Synchronization Mandate**:
  - The top Stage 4 Engine Selector (`TV PROD` vs `BLACK BOX` vs `PARITY AUDIT`) and the HUB / LOGS data source filters (`hubDataSource` and `distDataSource`) MUST operate in complete, atomic synchronization.
  - When the user selects `TV PROD`, `hubDataSource` and `distDataSource` must immediately flip to `'WEBHOOK'`.
  - When the user selects `BLACK BOX`, `hubDataSource` and `distDataSource` must immediately flip to `'DHAN'`.
  - Decoupled or divergent state that displays 0 trades on the HUB tab while `TV PROD` is highlighted is strictly prohibited.
- **Strict Safe Simulation & Paper Trading Rule (Zero Financial Risk)**:
  - `DHAN_SIMULATION_MODE=true` (in `Tv-Alert-Mobile/.env.local` and Netlify environment variables) and `PAPER_TRADING=True` (in `algo_engine/.env`) are strictly locked ON.
  - The AI assistant and developers are strictly forbidden from disabling simulation mode or executing live orders without explicit instruction.
  - In simulation mode, order IDs are generated as virtual identifiers (`SIM_XXXXXX`), filled at real-time LTP, and tracked through their full mathematical lifecycle without sending live broker orders.
- **Dynamic Active MCX Contract Binding**:
  - MCX Commodity contract security IDs must never rely on stale, hardcoded numbers. Active monthly contract IDs must be queried or bound dynamically via Dhan's Scrip Master (`api-scrip-master.csv`):
    - `CRUDEOIL`: `569900` (rollovers: `[569900, 573422, 576264, 580377]`)
    - `GOLD`: `483079` (rollovers: `[483079, 495213, 559933, 569424]`)
    - `SILVER`: `495214` (rollovers: `[495214, 564619, 572772, 579304]`)
    - `NATURALGAS`: `570750` (rollovers: `[570750, 574319, 578249, 581135]`)
- **DhanHQ Market Feed & Integer Security ID Standard**:
  - DhanHQ `/marketfeed/ltp` payloads require numeric integer security IDs (e.g. `[569900]`, not `["569900"]`).
  - Response parsing in `lib/dhan.ts` must defensively support both `data.data[segment][id].last_price` and `data.data.data[segment][id].last_price`.
- **Trade Distribution Histogram Bounds & Summary Hierarchy Mandate**:
  - **Row-Wise Pill Categorization (Similar Kinds on the Same Row)**:
    - **Top Row (Extreme Bounds)**: `Max Loss` (left) and `Max Win` (right). Both metrics represent the strategy's extreme peak outcomes and must strictly share the top row.
    - **Bottom Row (Baseline Bounds & Zero Line)**: `Min Loss` (left), `₹0` / `0.00%` (center), and `Min Win` (right). All smallest-magnitude outcomes adjacent to the zero baseline must strictly share the bottom row.
    - Mixed configurations (e.g. `Min Loss` paired with `Max Win` on the same row) are strictly prohibited.
  - **Typography & Touch Target Standard**:
    - Bounds Pills (`Max Loss`, `Min Loss`, `₹0`, `Max Win`, `Min Win`): Strictly `text-xs sm:text-[13px] md:text-sm font-black` with `px-2.5 py-0.5 sm:py-1` padding.
    - Summary Distribution Pills (`WINS`, `LOSSES`, `B/E`, `TOTAL`): Strictly `text-[11px] sm:text-xs md:text-[13px] font-mono font-black` with `w-2.5 h-2.5` status dot indicators.
    - Synchronized with 100% parity across `Tv-Alert-Mobile/src/app/page.tsx` and `TLCS_Website_Deploy/blog.html`.
- **GIFT NIFTY Continuous Futures Protection in Automated EOD Sweeps**:
  - Symbols containing `1!` (such as `NIFTY1!`, `BANKNIFTY1!`) represent continuous international futures contracts operating under GIFT NIFTY market hours (06:30 AM to 02:45 AM IST next morning).
  - Automated EOD close workers (`cron-eod-close.js` and mobile cron `/api/cron/eod-close`) MUST NOT collapse `NIFTY1!` into domestic `NIFTY` or force-close active positions at 15:30 IST.
  - Continuous GIFT contracts remain protected and live through the entire European and US evening trading windows, and are only eligible for EOD closure if `hoursAgo > 22` or during the daily maintenance break (02:45 AM to 06:30 AM IST).
- **Platform Version 4.0 Branding Standard**:
  - Mobile terminal header: `TLCS TERMINAL v4.0`.
  - SIEM initialization log: `Terminal V4.0 initialized`.
  - Daemon status indicator: `Active Daemon v4.0`.
  - Package versions across all repositories: `4.0.0`.

## Version 5.0 Platform Baseline: Autonomous Zero-Touch DhanHQ Engine, Live Option Chain & Intraday Performance Trajectory (25 Sept 2026)
- **Autonomous Zero-Touch DhanHQ Token Engine (RFC 6238 TOTP Handshake)**:
  - 24-hour DhanHQ access tokens are generated and renewed autonomously via `dhan-auth.js` (Netlify serverless) and `dhan_auth.py` (Python `algo_engine`).
  - Uses Client ID (`1100428069`), 6-digit Dhan PIN (`871346`), and Base32 TOTP Secret Key (`N5ZUIALJCBGJ63YS2DUB3BLW7EEPBJU2`) via standard HMAC-SHA1 RFC 6238 cryptographic calculation.
  - In-memory caching with a 5-minute safety threshold eliminates redundant auth calls.
  - **401 Self-Healing Auto-Retry**: If DhanHQ ever returns `401 Unauthorized` during any scan or option chain request, the engine automatically forces dynamic token regeneration and transparently retries the request once. Manual daily token logins and Netlify environment variable editing are globally eliminated.
- **Live Real-Time Option Chain on HUB Tab**:
  - Embedded directly below `TLCS ALERTS DASHBOARD` on the **HUB** tab (`Tv-Alert-Mobile/src/app/page.tsx`).
  - Asset filters: `NIFTY 50` (NSE Index), `CRUDE OIL` (MCX), `NATURAL GAS` (MCX), `GOLD` (MCX), and `SILVER` (MCX).
  - Strictly locked to **current expiry only** (`currentExpiry`). Displays ATM strike spotlighting, real-time Put-Call Ratio (PCR), Max Pain, and Total OI.
  - Multi-tier reliability: Direct Dhan API call $\rightarrow$ live Netlify proxy (`/.netlify/functions/dhan-option-chain`) $\rightarrow$ high-fidelity synthesized mathematical fallback for zero downtime.
- **Consolidated & Market-Wise Intraday Equity Trajectory Curves**:
  - Injected into the System-Wide Performance Grid, Consolidated Market-Wide Performance Table, and Today's Signal Performance Table.
  - Vector SVG rendering with interactive crosshairs, cumulative P&L percentage, 0.00% baseline, high-watermark, and max drawdown indicators.
- **Dual-Session Market Coverage & Pine Script Exit Hierarchy Parity**:
  - **NSE Equities**: Active session 09:15 to 15:30 IST; new entries cut off strictly at 14:00 IST.
  - **MCX Commodities**: Active session 09:00 to 23:30 IST; new entries cut off strictly at 22:00 IST.
  - Full exit hierarchy parity for trades post TP4 (`Hit EMA`, `Hit TP3 Trailing`, `EOD Exit`, `Hit Initial SL`).
- **Strict Table Separation (Black Box Shadow Parity)**:
  - TradingView alerts write to `signals`; DhanHQ Black Box scanner writes to `shadow_signals`.
  - Side-by-side verification enabled via `SHADOW` engine toggle and `PARITY` audit mode on the mobile terminal (`market-store.online`).
- **Platform Version 6.0 Branding Standard**:
  - Mobile terminal header: `TLCS TERMINAL v6.0`.
  - SIEM initialization log: `Terminal V6.0 initialized`.
  - Daemon status indicator: `Active Daemon v6.0`.
  - Package versions across all repositories: `6.0.0`.

## Version 5.0 Architecture: MCX Commodities DhanHQ Binding, Weekly Performance Edge Schedule & Zero Exit Price Invariance (28 Sept 2026)
- **Zero Exit Price Invariance in Pine Script**:
  - Intraday expired trades or force-closed trades (`isPastDay`) MUST always set `trade.closeLevel := close` upon closure.
  - Any trade closed by the indicator MUST NEVER dispatch an `exit_price` of `0.00`. An exit price of `0.00` corrupts `exact_pct = ((Exit - Entry) / Entry) * 100` into `-100.0%`, distorting Win Rate, Profit Factor, Expectancy, and Drawdown across all surfaces.
  - Defensive fallbacks inside `terminateTrade`, `finalizeTrade`, and `processTradeArray` across all indicator codebases (`TV_Indicator_Full_Code.txt`, `TLCS_Live_Pivot_Alerts.pine`) must assign current candle `close` if `trade.closeLevel == 0.0 or na(trade.closeLevel)`.

- **Weekly Performance Edge Schedule & Sunday 00:00 IST Boundary Mandate**:
  - The Weekly Performance Edge reflects **completed historical weekly performance**. The ongoing/active current week must NEVER be evaluated, aggregated, or inserted into `weekly_performance_edge` until that week has officially closed (Sunday 23:59:59 IST).
  - Netlify scheduled cron expression is anchored strictly to: `30 18 * * 0` (Sunday 18:30 UTC = Monday 00:00:00 IST).
  - All backend crons (`cron-heal-outcomes.js`, `cron-weekly-logs.js`, `system-audit.js`), mobile Next.js app (`page.tsx`, `api/system-audit`), and Python scripts (`sync_weekly_performance.py`) must enforce:
    ```javascript
    const currentWeekStartISO = getStartOfWeekISO(now);
    if (weekStartISO === currentWeekStartISO) return; // Skip in-progress week
    ```
  - Premature current week rows (e.g. `2026-09-28`) and legacy invalid `market_type: 'stocks'` rows are strictly prohibited in `weekly_performance_edge`.

- **MCX Commodities Ingestion via DhanHQ Black Box Engine**:
  - **Mandatory Instrument & Segment API Binding**:
    - For MCX commodity futures, DhanHQ API requires `instrument: 'FUTCOM'` and `exchangeSegment: 'MCX_COMM'`. Passing `'COMMODITY'` triggers Dhan HTTP 400 `DH-905 Input_Exception`.
  - **Verified Scrip Master Security IDs for MCX Futures**:
    - `GOLD`: `483079` | `GOLDM`: `569003`
    - `SILVER`: `495214` | `SILVERM`: `483080`
    - `CRUDEOIL`: `569900` | `CRUDEOILM`: `569901`
    - `NATURALGAS`: `570750`
    - `COPPER`: `571298`
    - `ZINC`: `571303`
    - `ALUMINIUM`: `571297` | `ALUMINI`: `571296`
  - **Cross-Runtime Token Persistence via Disk Cache**:
    - Token cache location: `/tmp/dhan_token_cache.json`.
    - Python engine (`algo_engine/dhan_auth.py`) and Node.js serverless functions (`netlify/functions/dhan-auth.js`) must share this disk cache.
    - Prevents Dhan's strict 2-minute token regeneration limit (`DH-901 Multiple IP or Rapid Auth`) and guarantees seamless 24-hour token reuse across independent execution runtimes.
  - **Supabase `shadow_signals` Schema Integrity Mandate**:
    - The market column in `shadow_signals` is strictly named **`exchange`** (values: `'mcx'`, `'nifty'`).
    - Querying or inserting with `market` column triggers PostgREST error `42703: column shadow_signals.market does not exist`. All filters and writes must use `exchange`.
    - Column `updated_at` has a `NOT NULL` database constraint and must always be provided (`new Date().toISOString()`).
  - **Dual-Market Operating Sessions & Sweeps**:
    - **NSE Equities**: Active session `09:15` to `15:30 IST`; new entries cut off strictly at `14:00 IST` (`mins < 840`); session close sweep at `15:30 IST`.
    - **MCX Commodities**: Active session `09:00` to `23:30 IST`; new entries cut off strictly at `22:00 IST` (`mins < 1320`); session close sweep at `23:30 IST`.

## Version 5.0 Production Baseline: DhanHQ Black Box Multi-Session Invariance & Background Dispatch Mandate (29 Sept 2026)
- **Netlify Cron Worker Execution Mandate**:
  - Scheduled Netlify crons (e.g. `cron-dhan-scanner.js`) that dispatch work to background functions (`*-background.js`) MUST NEVER use un-awaited "fire-and-forget" HTTP requests.
  - In serverless / AWS Lambda environments, exiting the handler immediately tears down runtime execution and closes open sockets, dropping the connection before the background worker receives the payload.
  - All cron dispatchers MUST wrap the HTTP request in a Promise, provide explicit headers (`Content-Type`, `Content-Length`, `User-Agent`), handle timeouts defensively, and explicitly `await` the HTTP 202 Accepted response from the background function before returning `statusCode: 200`.
- **Multi-Session Market Hours Invariance for Black Box Engine**:
  - The UI and log filters across the mobile terminal (`page.tsx`) and web dashboard MUST NEVER enforce a single blanket market hours check (such as `isNseMarketHours()` / `nseOpen`) across multi-market engines.
  - Active limit orders, live active trades, and log feeds for DhanHQ Black Box signals must evaluate market hours on a per-symbol basis using `isDhanSignalMarketOpen(signal)`.
  - While Indian equities close at 15:30 IST, MCX commodity instruments (`CRUDEOILM`, `SILVERM`, `GOLDM`, `NATURALGAS`, `COPPER`, `ZINC`, `ALUMINIUM`, `LEAD`, `NICKEL`) operate until 23:30 IST. Applying `nseOpen` to MCX instruments falsely hides active limits or marks active trades as premature `EOD CLOSE`.
  - Level and outcome badges for unclosed MCX trades during MCX hours (09:00 to 23:30 IST) MUST remain `ACTIVE LIMIT` or `OPEN` until official market close.

## Version 5.0 Production Baseline: DhanHQ Black Box Master Pine Script Engine Alignment & Zero-Ghost Architecture (30 Sept 2026)
- **Master Pine Script Indicator Parity Mandate**:
  - The DhanHQ serverless Black Box engine (`dhan-scanner-background.js`) must strictly mirror the mathematical logic and indicator definitions of `TLCS PivotBoss Indicator v6.0` (3,539 lines).
  - Approximations, synthetic pivots, or arbitrary level calculations are strictly prohibited.
- **Dual CPR & Normalized NCPR (< 5.0%) Mandate**:
  - Daily historical levels must extract both D-1 (Today's CPR) and D-2 (Yesterday's CPR).
  - Central Pivot: $\text{DP} = (H + L + C) / 3.0$, $\text{Bcy} = (H + L) / 2.0$, $\text{Tcy} = 2 \cdot \text{DP} - \text{Bcy}$.
  - Bounds: $\text{DTc} = \max(\text{Tcy}, \text{Bcy})$, $\text{DBc} = \min(\text{Tcy}, \text{Bcy})$.
  - Yesterday's CPR: $\text{YP}, \text{YTc}, \text{YBc}$ derived identically from D-2 daily bar.
  - Normalized CPR Width: $\text{ncprPct} = (|\text{DTc} - \text{DBc}| / (H_{d1} - L_{d1})) \times 100 < 5.0\%$.
- **TPO 68% Value Area Profile Mandate**:
  - Constructed using a 20-bin frequency distribution across previous session 15-minute intraday candles.
  - $\text{POC}$ is the highest-frequency bin. Outward expansion until cumulative frequency $\ge 68\%$ of total TPO sum defines $\text{VAH}$ (Value Area High) and $\text{VAL}$ (Value Area Low).
- **Market Profile Range States & Biases Mandate**:
  - Range States: $\text{INRANGEINVALUE}$ ($OO \in [VAL, VAH]$ within prior day range), $\text{INRANGEOUTOFVALUE}$, $\text{OUTOFRANGEVALUE}$.
  - Opening Bias ($\text{dX}$): `IN RANGE IN VALUE`, `IN RANGE OUT OF VALUE`, `OUT OF RANGE OUT OF VALUE`, `BULLISH`, `BEARISH`.
  - Institutional Bias ($\text{c1}$): Inside CPR evaluates to `"WATCH"`. Confirmed extremes evaluate to `"CONFIRMED BULLISH"`, `"CONFIRMED BEARISH"`, `"REJECTION"`, `"SIDEWAYS"`, or `"BREAKOUT"`.
  - Day Type ($\text{mX}$): Evaluates `TYPICAL DAY, TRADING RANGE, SIDEWAYS`, `BIG MOVE`, `TREND DAY, DOUBLE DISTRIBUTION TREND, EXPANDED TYPICAL`, etc.
  - `isSidewaysDay` & `dayAllowed`: Authentic `REJECTIONDAY` overrides sideways day filter for trend strategies (`dayAllowed = !isSidewaysDay || isRejectionDay`); Divergence strategies are exempt from `dayAllowed`.
- **Technical Subsystems & Dynamic Pivot S/R Swings**:
  - Dual Exponential Moving Averages: DEMA 5 and DEMA 13 calculated on typical price $(H+L+C)/3$.
  - 14-period DMI (+DI / -DI) using Wilder's RMA.
  - 92-bar normalized oscillator with 21-bar EMA ($m0$) and 96-bar SMA ($m10$).
  - Up to 15 pivot high and low swings for bounce validation (`isValidBounceUp`, `isValidBounceDown`).
  - Extreme Reversal System (L02): Previous candle range $> 2.0 \times \text{avgCandle}$, body $\ge 0.75 \times \text{range}$, body $> \text{avgBody}$, opposite close, gated by DEMA slope.
- **Decoupled 6-Strategy Priority Ladder**:
  - Strict priority order: `LIGHTNING` $\rightarrow$ `EXTREME REVERSAL` $\rightarrow$ `DIVERGENCE` $\rightarrow$ `HIDDEN DIVERGENCE` $\rightarrow$ `MISSILE BREAKOUT` $\rightarrow$ `SCALP`.
  - Canonical touch-point gating: Long trades strictly require **`low < H4`**, Short trades strictly require **`high > L4`**.
- **Session Midpoint Limit Pricing & ATR Risk-Reward Grid**:
  - Limit entry order placed deterministically at active session midpoint: $\text{trendLine} = (\text{highestHigh} + \text{lowestLow}) / 2.0$.
  - Multipliers: Stop $0.75 \times \text{ATR}$, TP1 $2.5 \times \text{ATR}$, TP2 $4.0 \times \text{ATR}$, TP3 $6.5 \times \text{ATR}$, TP4 $8.0 \times \text{ATR}$.
- **Zero-Ghost Parity Mandate for Shadow Signals**:
  - Evaluated pending limit orders MUST test stop-loss breach BEFORE checking entry fill.
  - If a pending Long limit order sees $\text{low} \le \text{stopPrice}$ or Short limit order sees $\text{high} \ge \text{stopPrice}$, the order is invalidated immediately and hard-deleted via `.delete().eq('id', trade.id)`.
  - Market close sweeps (`sweepMarketCloseExits` and `cron-eod-close.js`) MUST hard-delete unexecuted limit orders from `shadow_signals`. Unexecuted limit orders must never persist as cancelled or ghost rows.



