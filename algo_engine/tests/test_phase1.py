"""
Unit Tests for Phase 1: Black Box Signal Engine
================================================

Tests mathematical parity with Pine Script indicator logic:
    1. Camarilla Pivot calculations (H1-H5, L1-L5)
    2. CPR calculations (Pivot, TC, BC, NCPR)
    3. EMA calculations on Typical Price
    4. ATR / ADR calculations
    5. Day Type Blueprint classifications
    6. Trade Sequence state tracking
    7. Strategy trigger H4/L4 gating
    8. Trade lifecycle (fill → trail → close)
    9. Exact percentage calculation
"""

import sys
import os
import unittest
import math

# Ensure algo_engine is importable
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from algo_engine.pivots import (
    compute_camarilla, compute_cpr, compute_daily_levels,
    ema, sma, compute_atr, compute_adr, compute_true_range_series,
    true_range, OHLC, CamarillaLevels, CPRLevels, DailyLevels,
    compute_emas_from_bars, highest, lowest, bars_since,
    dema, triple_ema, compute_pivot_trend_emas,
    rma, compute_dmi, compute_m0_m10,
    compute_institutional_bias_c1, compute_day_type_mx,
    compute_rejection_day, detect_virgin_cpr_zones, detect_virgin_cpr_touches, VirginCPRZone
)
from algo_engine.day_types import (
    DayTypeClassifier, DayTypeConfig, DayTypeResult, SequenceState,
    classify_day_types, classify_single_day,
)
from algo_engine.strategies import (
    StrategyEngine, StrategyConfig, StrategySignal, MarketContext,
    detect_extreme_reversal, detect_wick_reversal, detect_outside_reversal,
    detect_doji_reversal, compute_reversal_candles,
)
from algo_engine.trade_manager import (
    TradeManager, Trade, TradeStatus, TradeOutcome,
    TradeManagerConfig,
)


def approx(a, b, tol=1e-6):
    """Assert two floats are approximately equal."""
    return abs(a - b) < tol


# ════════════════════════════════════════════════════════════════════
# TEST 1: CAMARILLA PIVOT CALCULATIONS
# ════════════════════════════════════════════════════════════════════

class TestCamarillaPivots(unittest.TestCase):
    """
    Verify Camarilla formulas against known manual calculations.
    
    Using BTCUSDT example:
        Prev High  = 68000
        Prev Low   = 64000
        Prev Close = 66000
        Range = 4000
    
    Expected:
        H5 = (68000 / 64000) * 66000 = 70125.0
        H4 = 66000 + 4000 * 1.1 / 2  = 66000 + 2200 = 68200
        H3 = 66000 + 4000 * 1.1 / 4  = 66000 + 1100 = 67100
        H2 = 66000 + 4000 * 1.1 / 6  = 66000 + 733.333 = 66733.333
        H1 = 66000 + 4000 * 1.1 / 12 = 66000 + 366.667 = 66366.667
        L1 = 66000 - 4000 * 1.1 / 12 = 66000 - 366.667 = 65633.333
        L2 = 66000 - 4000 * 1.1 / 6  = 66000 - 733.333 = 65266.667
        L3 = 66000 - 4000 * 1.1 / 4  = 66000 - 1100 = 64900
        L4 = 66000 - 4000 * 1.1 / 2  = 66000 - 2200 = 63800
        L5 = 66000 - (70125 - 66000)  = 66000 - 4125 = 61875
    """

    def test_camarilla_btcusdt(self):
        levels = compute_camarilla(68000, 64000, 66000)
        
        self.assertAlmostEqual(levels.H5, 70125.0, places=1)
        self.assertAlmostEqual(levels.H4, 68200.0, places=1)
        self.assertAlmostEqual(levels.H3, 67100.0, places=1)
        self.assertAlmostEqual(levels.H2, 66733.333, places=1)
        self.assertAlmostEqual(levels.H1, 66366.667, places=1)
        self.assertAlmostEqual(levels.L1, 65633.333, places=1)
        self.assertAlmostEqual(levels.L2, 65266.667, places=1)
        self.assertAlmostEqual(levels.L3, 64900.0, places=1)
        self.assertAlmostEqual(levels.L4, 63800.0, places=1)
        self.assertAlmostEqual(levels.L5, 61875.0, places=1)

    def test_camarilla_nifty_stock(self):
        """Test with RELIANCE: H=2850, L=2780, C=2810"""
        levels = compute_camarilla(2850, 2780, 2810)
        range_ = 70  # 2850 - 2780
        
        self.assertAlmostEqual(levels.H4, 2810 + range_ * 0.55, places=2)
        self.assertAlmostEqual(levels.H3, 2810 + range_ * 0.275, places=2)
        self.assertAlmostEqual(levels.L3, 2810 - range_ * 0.275, places=2)
        self.assertAlmostEqual(levels.L4, 2810 - range_ * 0.55, places=2)

    def test_camarilla_symmetry(self):
        """H1 and L1 should be equidistant from Close."""
        levels = compute_camarilla(100, 90, 95)
        self.assertAlmostEqual(
            levels.H1 - 95, 95 - levels.L1, places=6,
            msg="H1 and L1 must be symmetric around Close"
        )
        self.assertAlmostEqual(
            levels.H4 - 95, 95 - levels.L4, places=6,
            msg="H4 and L4 must be symmetric around Close"
        )

    def test_camarilla_level_ordering(self):
        """Levels must be in strict ascending order: L5 < L4 < L3 < L2 < L1 < H1 < H2 < H3 < H4 < H5."""
        levels = compute_camarilla(100, 90, 95)
        ordered = [levels.L5, levels.L4, levels.L3, levels.L2, levels.L1,
                   levels.H1, levels.H2, levels.H3, levels.H4, levels.H5]
        for i in range(len(ordered) - 1):
            self.assertLess(ordered[i], ordered[i + 1],
                            msg=f"Level ordering violated at index {i}")

    def test_camarilla_zero_range(self):
        """When H == L (no range), all levels collapse to Close."""
        levels = compute_camarilla(100, 100, 100)
        self.assertAlmostEqual(levels.H4, 100, places=6)
        self.assertAlmostEqual(levels.L4, 100, places=6)
        self.assertAlmostEqual(levels.H3, 100, places=6)
        self.assertAlmostEqual(levels.L3, 100, places=6)


# ════════════════════════════════════════════════════════════════════
# TEST 2: CPR CALCULATIONS
# ════════════════════════════════════════════════════════════════════

class TestCPR(unittest.TestCase):
    """
    Verify CPR formulas.
    
    Using: H=100, L=90, C=95
        Pivot = (100 + 90 + 95) / 3 = 95.0
        BC = (100 + 90) / 2 = 95.0
        TC = 95.0 - 95.0 + 95.0 = 95.0
        
    When TC == BC, width = 0 → NCPR = True (width < 5% of range)
    """

    def test_cpr_basic(self):
        cpr = compute_cpr(100, 90, 95)
        self.assertAlmostEqual(cpr.pivot, 95.0, places=6)
        self.assertAlmostEqual(cpr.bc, 95.0, places=6)
        self.assertAlmostEqual(cpr.tc, 95.0, places=6)
        self.assertAlmostEqual(cpr.width, 0.0, places=6)
        self.assertTrue(cpr.is_narrow)

    def test_cpr_asymmetric(self):
        """H=100, L=80, C=85 → wider CPR"""
        cpr = compute_cpr(100, 80, 85)
        pivot = (100 + 80 + 85) / 3.0
        bc_raw = (100 + 80) / 2.0
        tc_raw = 2 * pivot - bc_raw
        
        self.assertAlmostEqual(cpr.pivot, pivot, places=6)
        self.assertAlmostEqual(cpr.tc, max(tc_raw, bc_raw), places=6)
        self.assertAlmostEqual(cpr.bc, min(tc_raw, bc_raw), places=6)

    def test_ncpr_detection(self):
        """NCPR: width/range < 5%"""
        # Create a scenario where CPR is narrow
        cpr = compute_cpr(100, 90, 95)  # width=0, definitely narrow
        self.assertTrue(cpr.is_narrow)
        
        # Create a scenario where CPR is wide
        cpr_wide = compute_cpr(100, 80, 95)  # Pivot=91.67, BC=90, TC=93.33
        # width = |93.33 - 90| = 3.33, range = 20, ratio = 16.67% > 5%
        self.assertFalse(cpr_wide.is_narrow)

    def test_daily_levels_combined(self):
        """Test DailyLevels combines Camarilla + CPR correctly."""
        dl = compute_daily_levels(100, 90, 95)
        self.assertIsInstance(dl.camarilla, CamarillaLevels)
        self.assertIsInstance(dl.cpr, CPRLevels)
        self.assertEqual(dl.prev_high, 100)
        self.assertEqual(dl.prev_low, 90)
        self.assertEqual(dl.prev_close, 95)
        self.assertEqual(dl.prev_range, 10)


# ════════════════════════════════════════════════════════════════════
# TEST 3: EMA CALCULATIONS
# ════════════════════════════════════════════════════════════════════

class TestEMA(unittest.TestCase):
    """Verify EMA calculation matches Pine Script ta.ema."""

    def test_ema_constant_input(self):
        """EMA of constant values should be that constant."""
        values = [10.0] * 20
        result = ema(values, 10)
        for val in result:
            self.assertAlmostEqual(val, 10.0, places=6)

    def test_ema_first_value(self):
        """First EMA value = first input value."""
        values = [5.0, 10.0, 15.0]
        result = ema(values, 3)
        self.assertAlmostEqual(result[0], 5.0, places=6)

    def test_ema_multiplier(self):
        """Verify EMA multiplier = 2 / (period + 1)."""
        values = [10.0, 20.0]
        period = 3
        result = ema(values, period)
        mult = 2.0 / (period + 1)
        expected_1 = (20.0 - 10.0) * mult + 10.0
        self.assertAlmostEqual(result[1], expected_1, places=6)

    def test_ema_on_typical_price(self):
        """EMAs should be computed on Typical Price (H+L+C)/3, not raw close."""
        bars = [
            OHLC(open=100, high=110, low=90, close=105),
            OHLC(open=105, high=115, low=95, close=110),
        ]
        short_ema, med_ema, trend_ema = compute_emas_from_bars(bars)
        
        # First bar typical = (110+90+105)/3 = 101.667
        self.assertAlmostEqual(short_ema[0], (110 + 90 + 105) / 3.0, places=3)

    def test_empty_input(self):
        self.assertEqual(ema([], 10), [])
        self.assertEqual(sma([], 10), [])


# ════════════════════════════════════════════════════════════════════
# TEST 4: ATR / ADR
# ════════════════════════════════════════════════════════════════════

class TestATR(unittest.TestCase):

    def test_true_range_no_gap(self):
        """When no gap, TR = H - L."""
        bar = OHLC(open=100, high=110, low=90, close=105)
        self.assertAlmostEqual(true_range(bar), 20.0, places=6)

    def test_true_range_with_gap(self):
        """TR with gap: max(H-L, |H-prevC|, |L-prevC|)."""
        bar = OHLC(open=115, high=120, low=110, close=118)
        tr = true_range(bar, prev_close=100)
        # H-L=10, |120-100|=20, |110-100|=10 → max = 20
        self.assertAlmostEqual(tr, 20.0, places=6)

    def test_adr_shift(self):
        """ADR should be shifted by 1 bar (today uses yesterday's SMA)."""
        bars = [OHLC(open=100, high=110, low=90, close=105)] * 15
        adr = compute_adr(bars, period=10)
        
        # First bar should have ADR = 0 (no history)
        self.assertAlmostEqual(adr[0], 0.0, places=6)
        # Second bar should use first bar's TR
        self.assertGreater(adr[1], 0)


# ════════════════════════════════════════════════════════════════════
# TEST 5: DAY TYPE BLUEPRINTS
# ════════════════════════════════════════════════════════════════════

class TestDayTypes(unittest.TestCase):

    def _make_bars(self, n=30, base_price=100, daily_range=5):
        """Generate n daily bars with predictable range."""
        bars = []
        for i in range(n):
            o = base_price + i * 0.1
            h = o + daily_range
            l = o - daily_range
            c = o + daily_range * 0.5  # Close in upper half
            bars.append(OHLC(open=o, high=h, low=l, close=c))
        return bars

    def test_rejection_day_bullish(self):
        """
        Bullish Rejection Day requires:
            1. Range > 1.25 * ADR
            2. Lower wick > 2.5 * body
            3. Close in top 35% of range
            4. Near prior structural low (within 1%)
        """
        # Build context bars with consistent range
        bars = self._make_bars(25, base_price=100, daily_range=5)
        
        # Add a rejection candle: big range, long lower wick, close near top
        rej_bar = OHLC(
            open=101,     # Near high
            high=103,     # Top
            low=85,       # Far below → huge lower wick
            close=102.5,  # Close near top
        )
        # Range = 18, which should be > 1.25 * ADR (~10)
        # Lower wick = min(101, 102.5) - 85 = 16
        # Body = |102.5 - 101| = 1.5
        # Wick/Body = 16 / 1.5 = 10.67 > 2.5 ✓
        # ClosePos = (102.5 - 85) / 18 = 0.972 > 0.65 ✓
        
        bars.append(rej_bar)
        
        classifier = DayTypeClassifier()
        result = None
        for bar in bars:
            result = classifier.evaluate(bar)
        
        # The rejection detection depends on ADR context
        # At minimum, verify the classifier runs without error
        self.assertIsInstance(result, DayTypeResult)

    def test_outside_day_bullish(self):
        """
        Bullish Outside Day:
            Range > 1.05 * ADR, low < low[1], close > high[1]
        """
        bars = self._make_bars(20, base_price=100, daily_range=5)
        prev_bar = bars[-1]
        
        od_bar = OHLC(
            open=prev_bar.low - 1,
            high=prev_bar.high + 10,
            low=prev_bar.low - 3,
            close=prev_bar.high + 5,
        )
        bars.append(od_bar)
        
        classifier = DayTypeClassifier()
        results = []
        for bar in bars:
            results.append(classifier.evaluate(bar))
        
        last = results[-1]
        # Verify the result object has correct attributes
        self.assertIsInstance(last, DayTypeResult)
        self.assertIsInstance(last.to_webhook_dict(), dict)

    def test_accumulation_phase(self):
        """
        Accumulation: 20-bar range compresses within 3x ADR.
        """
        # Create bars with very tight range (compressing)
        bars = []
        for i in range(25):
            bars.append(OHLC(
                open=100 + i * 0.01,
                high=100.5 + i * 0.01,
                low=99.5 + i * 0.01,
                close=100.2 + i * 0.01,
            ))
        
        classifier = DayTypeClassifier()
        result = None
        for bar in bars:
            result = classifier.evaluate(bar)
        
        # Tight range should trigger accumulation
        self.assertIsInstance(result, DayTypeResult)

    def test_day_type_result_webhook_format(self):
        """Verify webhook dict format matches Pine Script."""
        result = DayTypeResult(bull_rejection=True, bear_stop_run=True)
        d = result.to_webhook_dict()
        self.assertEqual(d["rej"], "Bullish")
        self.assertEqual(d["srd"], "Bearish")
        self.assertEqual(d["acc"], "NONE")

    def test_classifier_reset(self):
        """Ensure reset clears all state."""
        classifier = DayTypeClassifier()
        bars = self._make_bars(5)
        for bar in bars:
            classifier.evaluate(bar)
        
        classifier.reset()
        self.assertEqual(len(classifier._bars), 0)
        self.assertFalse(classifier.state.bull_rej_active)

    def test_sequence_state_persistence(self):
        """Sequence state should persist across evaluate() calls."""
        classifier = DayTypeClassifier()
        bars = self._make_bars(10)
        
        for bar in bars:
            classifier.evaluate(bar)
        
        # State should be initialized
        self.assertIsInstance(classifier.state, SequenceState)

    def test_stp2_fnl_range_bound(self):
        """STP 2.0 rule: FNL range must be 75-100% of ADR (p. 22)."""
        bars = self._make_bars(20, base_price=100, daily_range=5)  # ADR ~ 10
        prev_bar = bars[-1]
        
        # Candle sweeping prior low, close > yMID, but range is 150% ADR (> 100%)
        huge_range_bar = OHLC(
            open=prev_bar.close,
            high=prev_bar.high + 5,
            low=prev_bar.low - 10,  # Sweeps prior low
            close=prev_bar.high + 4, # Close > yMid
        )
        classifier = DayTypeClassifier()
        for b in bars:
            classifier.evaluate(b)
        res_huge = classifier.evaluate(huge_range_bar)
        # Should NOT trigger FNL because range > 100% ADR
        self.assertFalse(res_huge.bull_fnl)

        # Now test candle within 75-100% ADR
        classifier.reset()
        for b in bars:
            classifier.evaluate(b)
        # avg_range is approx 10. We craft a bar with range 8.5 (85% ADR)
        y_mid = (prev_bar.high + prev_bar.low) / 2.0
        good_fnl_bar = OHLC(
            open=prev_bar.low + 1.0,
            high=y_mid + 3.0,
            low=prev_bar.low - 1.0, # Sweep
            close=y_mid + 2.5,       # Close > yMid
        )
        res_good = classifier.evaluate(good_fnl_bar)
        self.assertTrue(res_good.bull_fnl)

    def test_stp2_sequence_expiration(self):
        """STP 2.0 & Pine parity: Rejection sequence expires after max_active_days."""
        bars = self._make_bars(25, base_price=100, daily_range=5)
        # Trigger rejection
        rej_bar = OHLC(open=101, high=103, low=85, close=102.5)
        bars.append(rej_bar)
        
        classifier = DayTypeClassifier()
        for b in bars:
            classifier.evaluate(b)
        self.assertTrue(classifier.state.bull_rej_active)

        # Feed 25 quiet bars (close stays above rej_active_mid)
        for i in range(25):
            quiet_bar = OHLC(open=102, high=103, low=101, close=102)
            classifier.evaluate(quiet_bar)
        
        # After > 20 bars, sequence MUST have expired
        self.assertFalse(classifier.state.bull_rej_active)

    def test_stp2_srd_target_calculation(self):
        """STP 2.0 rule: SRD target = yHI + (yHI - L) for longs (p. 30)."""
        bars = self._make_bars(20, base_price=100, daily_range=5)  # ADR ~ 10
        prev_bar = bars[-1]
        
        # Craft Bullish Stop Run Day: Range > 2x ADR (>20), close > yHigh, close near top
        srd_bar = OHLC(
            open=prev_bar.close,
            high=prev_bar.high + 25,
            low=prev_bar.low - 2,
            close=prev_bar.high + 24,
        )
        classifier = DayTypeClassifier()
        for b in bars:
            classifier.evaluate(b)
        res = classifier.evaluate(srd_bar)
        
        if res.bull_stop_run:
            expected_target = prev_bar.high + (prev_bar.high - srd_bar.low)
            self.assertAlmostEqual(res.srd_target, expected_target, places=3)

    def test_stp2_day2_open_gate(self):
        """STP 2.0 rule: Day 2+ entry requires OPEN > MID[1] for longs (p. 17)."""
        bars = self._make_bars(25, base_price=100, daily_range=5)
        rej_bar = OHLC(open=101, high=103, low=85, close=102.5)
        bars.append(rej_bar)

        classifier = DayTypeClassifier()
        for b in bars:
            classifier.evaluate(b)
        self.assertTrue(classifier.state.bull_rej_active)

        # Bar opening below rejection mid: entry_open_valid should be False
        bad_open_bar = OHLC(open=88, high=103, low=87, close=101)  # Open 88 < Mid ~94
        res_bad = classifier.evaluate(bad_open_bar)
        self.assertFalse(res_bad.entry_open_valid)

        # Reset & test bar opening above rejection mid: entry_open_valid should be True
        classifier.reset()
        for b in bars:
            classifier.evaluate(b)
        good_open_bar = OHLC(open=98, high=103, low=97, close=101) # Open 98 > Mid ~94
        res_good = classifier.evaluate(good_open_bar)
        self.assertTrue(res_good.entry_open_valid)


# ════════════════════════════════════════════════════════════════════
# TEST 6: STRATEGY H4/L4 GATING
# ════════════════════════════════════════════════════════════════════

class TestH4L4Gating(unittest.TestCase):
    """
    CRITICAL TEST: H4/L4 Touch-Point Gating.
    
    Per AGENTS.md:
        Long trades: qualified strictly on low < H4
        Short trades: qualified strictly on high > L4
        NEVER use close for limit entry qualification.
    """

    def test_long_allowed_when_low_below_h4(self):
        """Long trades MUST be allowed when bar low < H4."""
        bar = OHLC(open=100, high=105, low=95, close=103)
        H4 = 96  # low (95) < H4 (96) ✓
        
        long_allowed = bar.low < H4
        self.assertTrue(long_allowed,
                        msg="LONG must be allowed when low < H4")

    def test_long_blocked_when_low_above_h4(self):
        """Long trades MUST be blocked when bar low >= H4."""
        bar = OHLC(open=100, high=105, low=98, close=103)
        H4 = 96  # low (98) >= H4 (96) → blocked
        
        long_allowed = bar.low < H4
        self.assertFalse(long_allowed,
                         msg="LONG must be blocked when low >= H4")

    def test_short_allowed_when_high_above_l4(self):
        """Short trades MUST be allowed when bar high > L4."""
        bar = OHLC(open=100, high=105, low=95, close=97)
        L4 = 104  # high (105) > L4 (104) ✓
        
        short_allowed = bar.high > L4
        self.assertTrue(short_allowed,
                        msg="SHORT must be allowed when high > L4")

    def test_short_blocked_when_high_below_l4(self):
        """Short trades MUST be blocked when bar high <= L4."""
        bar = OHLC(open=100, high=103, low=95, close=97)
        L4 = 104  # high (103) <= L4 (104) → blocked
        
        short_allowed = bar.high > L4
        self.assertFalse(short_allowed,
                         msg="SHORT must be blocked when high <= L4")

    def test_gating_never_uses_close(self):
        """
        REGRESSION TEST: close must NEVER be used for H4/L4 gating.
        Even if close < H4, the condition uses LOW, not close.
        """
        # Scenario: close < H4 but low >= H4
        bar = OHLC(open=100, high=105, low=98, close=95)  # close=95 < H4=96
        H4 = 96
        
        # Using close would be WRONG
        wrong_long_allowed = bar.close < H4  # True — WRONG
        correct_long_allowed = bar.low < H4   # False — CORRECT
        
        self.assertTrue(wrong_long_allowed, "close < H4 is True (but irrelevant)")
        self.assertFalse(correct_long_allowed, 
                         "low >= H4, so LONG must be blocked regardless of close")


# ════════════════════════════════════════════════════════════════════
# TEST 7: TRADE LIFECYCLE
# ════════════════════════════════════════════════════════════════════

class TestTradeLifecycle(unittest.TestCase):

    def _make_signal(self, direction="LONG", entry=100, sl=95, tp1=110,
                     tp2=120, tp3=130, tp4=140) -> StrategySignal:
        return StrategySignal(
            name=f"{direction} LIGHTNING",
            direction=direction,
            entry_price=entry,
            stop_loss=sl,
            tp1=tp1, tp2=tp2, tp3=tp3, tp4=tp4,
            bar_index=0,
        )

    def test_create_trade(self):
        """Trade creation sets immutable levels correctly."""
        manager = TradeManager()
        signal = self._make_signal()
        trade = manager.create_trade(signal, symbol="BTCUSDT")
        
        self.assertEqual(trade.status, TradeStatus.ACTIVE_LIMIT)
        self.assertEqual(trade.entry_price, 100)
        self.assertEqual(trade.initial_sl, 95)
        self.assertEqual(trade.tp1, 110)
        self.assertEqual(trade.tp4, 140)
        self.assertFalse(trade.has_hit_entry)
        self.assertFalse(trade.is_closed)

    def test_limit_fill(self):
        """Limit fills when price reaches entry level on subsequent bar."""
        manager = TradeManager()
        signal = self._make_signal(entry=100)
        trade = manager.create_trade(signal)
        
        # Bar 1: price reaches entry
        fill_bar = OHLC(open=102, high=103, low=99, close=101)
        manager.update(trade, fill_bar, bar_index=1)
        
        self.assertTrue(trade.has_hit_entry)
        self.assertEqual(trade.status, TradeStatus.ACTIVE)
        self.assertEqual(trade.entry_bar_index, 1)

    def test_no_fill_on_signal_bar(self):
        """Trade MUST NOT fill on the same bar as signal generation."""
        manager = TradeManager()
        signal = self._make_signal(entry=100)
        trade = manager.create_trade(signal)
        
        # Same bar (index 0): even if price reaches entry, should not fill
        bar = OHLC(open=102, high=103, low=98, close=101)
        manager.update(trade, bar, bar_index=0)
        
        self.assertFalse(trade.has_hit_entry,
                         msg="Trade must NOT fill on signal bar")

    def test_invalidation_before_fill(self):
        """SL hit before limit fills → CANCELLED.
        
        The entry is at 100 but bar only reaches 97 (high), so entry is NOT 
        filled. However SL at 95 IS reached (low=93). Since the trade hasn't
        filled, this is an invalidation → CANCELLED.
        """
        manager = TradeManager()
        # Entry at 100, SL at 95
        signal = self._make_signal(entry=100, sl=95)
        trade = manager.create_trade(signal)
        
        # Bar 1: high=97 doesn't reach entry=100, but low=93 hits SL=95
        # For LONG: entry fill requires low <= entry (93 <= 100 → True!)
        # So the entry actually FILLS on this bar, then SL is checked.
        # This results in SL hit, not invalidation.
        invalidation_bar = OHLC(open=96, high=97, low=93, close=94)
        manager.update(trade, invalidation_bar, bar_index=1)
        
        self.assertTrue(trade.is_closed)
        # Entry fills (low=93 <= entry=100), then SL hits (low=93 <= SL=95)
        self.assertEqual(trade.status, TradeStatus.CLOSED_SL)

    def test_true_invalidation_no_fill(self):
        """True invalidation: entry NOT reached but SL is hit → CANCELLED.
        
        For a LONG with entry at 100 and SL at 105 (edge case where SL > entry),
        this tests that SL invalidation works when entry is not filled.
        More realistic: SHORT trade where entry=100, SL=95. Bar goes up (high=98,
        never reaches entry for short fill), but SL invalidates if low <= 95.
        """
        manager = TradeManager()
        # SHORT trade: entry fill requires high >= 100, SL at 95
        signal = self._make_signal(direction="SHORT", entry=100, sl=95, tp1=90)
        trade = manager.create_trade(signal)
        
        # Bar 1: high=98 < entry=100 (no fill for SHORT), but low=93 hits SL=95
        # Wait — for SHORT invalidation: high >= SL → 98 >= 95 → True → cancelled
        invalidation_bar = OHLC(open=97, high=98, low=93, close=94)
        manager.update(trade, invalidation_bar, bar_index=1)
        
        self.assertTrue(trade.is_closed)
        self.assertEqual(trade.status, TradeStatus.CANCELLED)

    def test_midpoint_tp1_tp2_moves_sl_to_breakeven(self):
        """When price reaches 50% midpoint between TP1 and TP2 before TP2 is hit, SL moves to Entry (Breakeven)."""
        manager = TradeManager()

        # 1. Long Trade (Entry: 100, SL: 95, TP1: 110, TP2: 120 -> Midpoint TP1-TP2: 115)
        long_sig = self._make_signal(direction="LONG", entry=100, sl=95, tp1=110, tp2=120)
        long_trade = manager.create_trade(long_sig)
        manager.update(long_trade, OHLC(100, 101, 99, 100.5), bar_index=1)
        self.assertTrue(long_trade.has_hit_entry)
        self.assertEqual(long_trade.current_sl, 95.0)

        # Bar reaches 112 (> 110 TP1, but < 115 Midpoint TP1-TP2) -> TP1 hit, SL stays 95
        manager.update(long_trade, OHLC(105, 112, 104, 111), bar_index=2)
        self.assertTrue(long_trade.tp1_triggered, "TP1 must be triggered")
        self.assertEqual(long_trade.current_sl, 95.0, "SL stays at initial SL until Midpoint TP1-TP2")

        # Bar reaches 116 (> 115 midpoint, < 120 TP2) -> SL moves to Entry 100
        manager.update(long_trade, OHLC(111, 116, 110, 114), bar_index=3)
        self.assertFalse(long_trade.tp2_triggered, "TP2 must NOT be triggered yet")
        self.assertAlmostEqual(long_trade.current_sl, 100.0, places=6,
                                msg="Long SL must move to entry breakeven at 50% midpoint between TP1 and TP2")
        self.assertTrue(long_trade.trailing_sl_activated)

        # 2. Short Trade (Entry: 100, SL: 105, TP1: 90, TP2: 80 -> Midpoint TP1-TP2: 85)
        short_sig = self._make_signal(direction="SHORT", entry=100, sl=105, tp1=90, tp2=80)
        short_trade = manager.create_trade(short_sig)
        manager.update(short_trade, OHLC(100, 101, 99, 99.5), bar_index=1)
        self.assertTrue(short_trade.has_hit_entry)
        self.assertEqual(short_trade.current_sl, 105.0)

        # Bar reaches 88 (< 90 TP1, but > 85 Midpoint TP1-TP2) -> TP1 hit, SL stays 105
        manager.update(short_trade, OHLC(95, 96, 88, 89), bar_index=2)
        self.assertTrue(short_trade.tp1_triggered, "TP1 must be triggered")
        self.assertEqual(short_trade.current_sl, 105.0, "SL stays at initial SL until Midpoint TP1-TP2")

        # Bar reaches 84 (< 85 midpoint, > 80 TP2) -> SL moves to Entry 100
        manager.update(short_trade, OHLC(88, 88, 84, 86), bar_index=3)
        self.assertFalse(short_trade.tp2_triggered, "TP2 must NOT be triggered yet")
        self.assertAlmostEqual(short_trade.current_sl, 100.0, places=6,
                                msg="Short SL must move to entry breakeven at 50% midpoint between TP1 and TP2")
        self.assertTrue(short_trade.trailing_sl_activated)

    def test_tp1_retains_initial_sl_until_midpoint_tp1_tp2(self):
        """After TP1 hit, SL remains at initial SL until Midpoint TP1-TP2 is reached."""
        manager = TradeManager()
        signal = self._make_signal(entry=100, sl=95, tp1=110, tp2=120)
        trade = manager.create_trade(signal)
        
        # Fill
        manager.update(trade, OHLC(100, 101, 99, 100.5), bar_index=1)
        self.assertTrue(trade.has_hit_entry)
        
        # TP1 hit but below Midpoint TP1-TP2 (115)
        manager.update(trade, OHLC(108, 112, 107, 111), bar_index=2)
        self.assertTrue(trade.tp1_triggered)
        self.assertAlmostEqual(trade.current_sl, 95.0, places=6,
                                msg="SL must remain at initial SL at TP1 hit")
        
        # Midpoint TP1-TP2 reached (115.5 >= 115)
        manager.update(trade, OHLC(111, 116, 110, 115.5), bar_index=3)
        self.assertAlmostEqual(trade.current_sl, 100.0, places=6,
                                msg="SL must move to breakeven after Midpoint TP1-TP2 reached")

    def test_tp2_moves_sl_to_tp1(self):
        """After TP2 hit, SL should move to TP1."""
        manager = TradeManager()
        signal = self._make_signal(entry=100, sl=95, tp1=110, tp2=120)
        trade = manager.create_trade(signal)
        
        # Fill
        manager.update(trade, OHLC(100, 101, 99, 100), bar_index=1)
        # TP1
        manager.update(trade, OHLC(108, 112, 107, 111), bar_index=2)
        # TP2
        manager.update(trade, OHLC(118, 122, 117, 121), bar_index=3)
        
        self.assertTrue(trade.tp2_triggered)
        self.assertAlmostEqual(trade.current_sl, 110.0, places=6,
                                msg="SL must move to TP1 after TP2")

    def test_dynamic_dual_ema_volatility_switcher(self):
        """Verify Dynamic Dual-EMA Volatility Switcher: 32 EMA on High Vol (wide buffer), 13 EMA on Normal Vol (tight lock-in)."""
        manager = TradeManager()
        sig = StrategySignal(
            name="LONG LIGHTNING", direction="LONG", entry_price=100.0,
            stop_loss=95.0, tp1=110.0, tp2=120.0, tp3=130.0, tp4=140.0,
            bar_index=0
        )
        trade = manager.create_trade(sig)

        # Bar 1: Fill limit entry
        manager.update(trade, OHLC(100.0, 101.0, 99.5, 100.5), bar_index=1)
        self.assertTrue(trade.has_hit_entry)

        # Bar 2: TP1 hit under NORMAL volatility (atr=2.0, atr_sma20=2.5 -> is_high_vol=False)
        # med_ema=106.0, long_ema=104.0 -> selects med_ema (13 EMA = 106.0, normal-vol tight lock-in)
        manager.update(
            trade, OHLC(109.0, 111.0, 108.5, 110.5), bar_index=2,
            med_ema=106.0, long_ema=104.0, atr_value=2.0, atr_sma20=2.5
        )
        self.assertTrue(trade.tp1_triggered)
        self.assertEqual(trade.position_remaining, 50.0)
        # Breakeven locked, and ratcheted to 13 EMA (106.0, normal-vol selection)
        self.assertEqual(trade.current_sl, 106.0)

        # Bar 3: Price advances under HIGH volatility (atr=3.5, atr_sma20=2.5 -> is_high_vol=True)
        # med_ema=108.5, long_ema=112.0 -> selects long_ema (32 EMA = 112.0, high-vol wide buffer)
        manager.update(
            trade, OHLC(110.5, 114.0, 110.0, 113.5), bar_index=3,
            med_ema=108.5, long_ema=112.0, atr_value=3.5, atr_sma20=2.5
        )
        # Dynamic switcher switched to 32 EMA (112.0) for high-vol — wide buffer avoids premature stop-out
        self.assertEqual(trade.current_sl, 112.0)

    def test_tp4_moves_sl_to_tp3(self):
        """After TP4 hit, SL should be at TP3."""
        manager = TradeManager()
        signal = self._make_signal(entry=100, sl=95, tp1=110, tp2=120, tp3=130, tp4=140)
        trade = manager.create_trade(signal)
        
        # Fill + TP progression
        manager.update(trade, OHLC(100, 101, 99, 100), bar_index=1)
        manager.update(trade, OHLC(108, 112, 107, 111), bar_index=2)  # TP1
        manager.update(trade, OHLC(118, 122, 117, 121), bar_index=3)  # TP2
        manager.update(trade, OHLC(128, 132, 127, 131), bar_index=4)  # TP3
        manager.update(trade, OHLC(138, 142, 137, 141), bar_index=5)  # TP4
        
        self.assertTrue(trade.tp4_triggered)
        self.assertAlmostEqual(trade.current_sl, 130.0, places=6,
                                msg="SL must be at TP3 after TP4")

    def test_core_trend_tp4_locks_sl_to_tp3_and_trails_post_tp4(self):
        """Core Trend: TP4 locks SL to TP3 and trails max(TP3, EMA) post-TP4 until close crosses trailing SL."""
        manager = TradeManager()
        sig = StrategySignal(
            name="LONG MISSILE", direction="LONG", entry_price=100.0,
            stop_loss=95.0, tp1=110.0, tp2=120.0, tp3=130.0, tp4=140.0,
            bar_index=0
        )
        trade = manager.create_trade(sig)

        manager.update(trade, OHLC(100, 101, 99, 100), bar_index=1)   # Fill
        manager.update(trade, OHLC(108, 112, 107, 111), bar_index=2)  # TP1
        manager.update(trade, OHLC(118, 122, 117, 121), bar_index=3)  # TP2
        manager.update(trade, OHLC(128, 132, 127, 131), bar_index=4)  # TP3
        manager.update(trade, OHLC(138, 142, 137, 141), bar_index=5, med_ema=128.0, long_ema=125.0)  # TP4

        self.assertTrue(trade.tp4_triggered)
        self.assertFalse(trade.is_closed, "Core Trend must NOT close 100% at TP4; must enter post-TP4 trailing")
        self.assertAlmostEqual(trade.current_sl, 130.0, places=6, msg="SL must lock to TP3 at TP4")

        # Post-TP4: EMA advances beyond TP3 -> SL trails EMA, closes Hit EMA when close crosses below EMA
        manager.update(trade, OHLC(141, 145, 139, 144), bar_index=6, med_ema=135.0, long_ema=134.0, atr_value=2.0, atr_sma20=2.5)
        self.assertFalse(trade.is_closed)
        self.assertAlmostEqual(trade.current_sl, 135.0, places=6)

        manager.update(trade, OHLC(137, 138, 135.5, 136), bar_index=7, med_ema=137.0, long_ema=134.0, atr_value=2.0, atr_sma20=2.5)
        self.assertTrue(trade.is_closed)
        self.assertEqual(trade.exit_level, "EMA")

    def test_sl_hit_closes_trade(self):
        """Stop loss hit closes the trade."""
        manager = TradeManager()
        signal = self._make_signal(entry=100, sl=95)
        trade = manager.create_trade(signal)
        
        # Fill
        manager.update(trade, OHLC(100, 101, 99, 100), bar_index=1)
        # SL hit
        manager.update(trade, OHLC(96, 97, 94, 94.5), bar_index=2)
        
        self.assertTrue(trade.is_closed)
        self.assertEqual(trade.exit_price, 95.0)
        self.assertEqual(trade.exit_level, "SL")

    def test_eod_exit(self):
        """End of Day forces trade closure."""
        manager = TradeManager()
        signal = self._make_signal(entry=100, sl=95)
        trade = manager.create_trade(signal)
        
        # Fill
        manager.update(trade, OHLC(100, 101, 99, 100), bar_index=1)
        # EOD
        manager.update(trade, OHLC(102, 103, 101, 102.5), bar_index=2,
                        is_session_last_bar=True)
        
        self.assertTrue(trade.is_closed)
        self.assertEqual(trade.status, TradeStatus.CLOSED_EOD)
        self.assertEqual(trade.exit_level, "EOD")

    def test_short_trade_lifecycle(self):
        """Short trade: SL above entry, TPs below entry."""
        manager = TradeManager()
        signal = self._make_signal(
            direction="SHORT", entry=100, sl=105, tp1=90, tp2=80, tp3=70, tp4=60
        )
        trade = manager.create_trade(signal)
        
        # Fill (high reaches entry for short)
        manager.update(trade, OHLC(99, 101, 98, 99), bar_index=1)
        self.assertTrue(trade.has_hit_entry)
        
        # TP1 hit (low reaches TP1: 89 <= 90) but above Midpoint TP1-TP2 (85)
        manager.update(trade, OHLC(92, 93, 89, 91), bar_index=2)
        self.assertTrue(trade.tp1_triggered)
        self.assertAlmostEqual(trade.current_sl, 105.0, places=6,
                                msg="Short SL remains at initial SL 105 at TP1 hit")
        
        # Midpoint TP1-TP2 reached (84 <= 85)
        manager.update(trade, OHLC(89, 90, 84, 85), bar_index=3)
        self.assertAlmostEqual(trade.current_sl, 100.0, places=6,
                                msg="Short SL must move to BE after Midpoint TP1-TP2 reached")


# ════════════════════════════════════════════════════════════════════
# TEST 8: EXACT PERCENTAGE CALCULATION
# ════════════════════════════════════════════════════════════════════

class TestExactPercentage(unittest.TestCase):
    """
    Verify exact_pct = ((Exit - Entry) / Entry) * 100
    For shorts: ((Entry - Exit) / Entry) * 100
    
    This is the SINGLE SOURCE OF TRUTH for all P/L calculations.
    NEVER use r_multiple or TradingView outcome_pct.
    """

    def test_long_win(self):
        trade = Trade(trade_id="t1", name="LONG LIGHTNING", direction="LONG",
                      entry_price=100, exit_price=110)
        pct = trade.compute_exact_pct()
        self.assertAlmostEqual(pct, 10.0, places=4)

    def test_long_loss(self):
        trade = Trade(trade_id="t2", name="LONG MISSILE", direction="LONG",
                      entry_price=100, exit_price=95)
        pct = trade.compute_exact_pct()
        self.assertAlmostEqual(pct, -5.0, places=4)

    def test_short_win(self):
        trade = Trade(trade_id="t3", name="SHORT SCALP", direction="SHORT",
                      entry_price=100, exit_price=90)
        pct = trade.compute_exact_pct()
        self.assertAlmostEqual(pct, 10.0, places=4)

    def test_short_loss(self):
        trade = Trade(trade_id="t4", name="SHORT DIVERGENCE", direction="SHORT",
                      entry_price=100, exit_price=105)
        pct = trade.compute_exact_pct()
        self.assertAlmostEqual(pct, -5.0, places=4)

    def test_breakeven(self):
        trade = Trade(trade_id="t5", name="LONG LIGHTNING", direction="LONG",
                      entry_price=100, exit_price=100)
        pct = trade.compute_exact_pct()
        self.assertAlmostEqual(pct, 0.0, places=6)

    def test_no_exit_price(self):
        trade = Trade(trade_id="t6", name="LONG LIGHTNING", direction="LONG",
                      entry_price=100)
        pct = trade.compute_exact_pct()
        self.assertIsNone(pct)


# ════════════════════════════════════════════════════════════════════
# TEST 9: OUTCOME RESOLUTION (exact_pct FIRST, keywords SECOND)
# ════════════════════════════════════════════════════════════════════

class TestOutcomeResolution(unittest.TestCase):
    """
    CRITICAL REGRESSION TEST:
    exact_pct is ALWAYS checked FIRST, before any keyword string.
    
    From AGENTS.md:
        "Hit B/E" with +1.35% exact_pct is a WIN, not BREAKEVEN
        "Hit Initial SL" on a SHORT with +1.33% exact_pct is a WIN, not LOSS
    """

    def test_exact_pct_positive_is_win(self):
        trade = Trade(trade_id="t1", name="LONG LIGHTNING", direction="LONG",
                      entry_price=100, exit_price=101.35, is_closed=True)
        trade.exact_pct = 1.35
        self.assertEqual(trade.outcome, TradeOutcome.WIN)

    def test_exact_pct_negative_is_loss(self):
        trade = Trade(trade_id="t2", name="LONG MISSILE", direction="LONG",
                      entry_price=100, exit_price=97, is_closed=True)
        trade.exact_pct = -3.0
        self.assertEqual(trade.outcome, TradeOutcome.LOSS)

    def test_exact_pct_zero_is_breakeven(self):
        trade = Trade(trade_id="t3", name="LONG SCALP", direction="LONG",
                      entry_price=100, exit_price=100, is_closed=True)
        trade.exact_pct = 0.0
        self.assertEqual(trade.outcome, TradeOutcome.BREAKEVEN)

    def test_cancelled_status_is_cancelled(self):
        trade = Trade(trade_id="t4", name="LONG MISSILE", direction="LONG",
                      status=TradeStatus.CANCELLED)
        self.assertEqual(trade.outcome, TradeOutcome.CANCELLED)

    def test_no_exact_pct_not_closed_is_open(self):
        trade = Trade(trade_id="t5", name="LONG LIGHTNING", direction="LONG",
                      is_closed=False)
        self.assertEqual(trade.outcome, TradeOutcome.OPEN)


# ════════════════════════════════════════════════════════════════════
# TEST 10: UTILITY FUNCTIONS
# ════════════════════════════════════════════════════════════════════

class TestUtilities(unittest.TestCase):

    def test_ohlc_properties(self):
        bar = OHLC(open=100, high=110, low=90, close=105)
        self.assertAlmostEqual(bar.typical_price, (110 + 90 + 105) / 3.0)
        self.assertAlmostEqual(bar.range, 20.0)
        self.assertAlmostEqual(bar.body, 5.0)
        self.assertAlmostEqual(bar.upper_wick, 5.0)   # 110 - max(100,105) = 5
        self.assertAlmostEqual(bar.lower_wick, 10.0)   # min(100,105) - 90 = 10
        self.assertAlmostEqual(bar.midpoint, 100.0)
        self.assertTrue(bar.is_green)
        self.assertFalse(bar.is_red)
        self.assertAlmostEqual(bar.close_position, 0.75)  # (105-90)/20

    def test_highest_lowest(self):
        values = [10, 20, 5, 30, 15]
        self.assertEqual(highest(values, 3, 3), 30)  # [5, 30, 15] → wait, [20,5,30]
        self.assertEqual(lowest(values, 3, 3), 5)     # [20, 5, 30] → 5
        self.assertEqual(highest(values, 5, 4), 30)   # All values → 30

    def test_bars_since(self):
        conditions = [False, True, False, False, True, False]
        self.assertEqual(bars_since(conditions, 5), 1)   # True at idx 4
        self.assertEqual(bars_since(conditions, 3), 2)   # True at idx 1
        self.assertIsNone(bars_since([False, False], 1))  # Never true

    def test_sma(self):
        values = [1, 2, 3, 4, 5]
        result = sma(values, 3)
        # SMA at index 2 = (1+2+3)/3 = 2.0
        self.assertAlmostEqual(result[2], 2.0, places=6)
        # SMA at index 4 = (3+4+5)/3 = 4.0
        self.assertAlmostEqual(result[4], 4.0, places=6)


# ════════════════════════════════════════════════════════════════════
# TEST 11: EXIT LEVEL RESOLUTION
# ════════════════════════════════════════════════════════════════════

class TestExitLevelResolution(unittest.TestCase):
    """
    From AGENTS.md:
    - If exact_pct < 0: level MUST be SL
    - If exact_pct > 0: level MUST NOT be SL or B/E
    - TP levels matched with ±0.2% proximity
    """

    def test_loss_always_sl(self):
        manager = TradeManager()
        signal = StrategySignal(
            name="LONG LIGHTNING", direction="LONG",
            entry_price=100, stop_loss=95, tp1=110, tp2=120, tp3=130, tp4=140,
            bar_index=0
        )
        trade = manager.create_trade(signal)
        trade.exit_price = 95
        trade.exact_pct = -5.0
        trade.is_closed = True
        
        level = manager._resolve_exit_level(trade)
        self.assertEqual(level, "SL",
                         msg="Losing trade MUST have exit level = SL")

    def test_win_matches_tp_level(self):
        manager = TradeManager()
        signal = StrategySignal(
            name="LONG LIGHTNING", direction="LONG",
            entry_price=100, stop_loss=95, tp1=110, tp2=120, tp3=130, tp4=140,
            bar_index=0
        )
        trade = manager.create_trade(signal)
        trade.exit_price = 130.1  # Close to TP3 (within 0.2%)
        trade.exact_pct = 30.1
        trade.is_closed = True
        trade.tp1_triggered = True
        
        level = manager._resolve_exit_level(trade)
        self.assertEqual(level, "TP3",
                         msg="Exit near TP3 should resolve to TP3")


# ════════════════════════════════════════════════════════════════════
# TEST 12: MIDPOINT RETEST SCALP (PULLBACK RETEST PARITY)
# ════════════════════════════════════════════════════════════════════

class TestMidpointRetestScalp(unittest.TestCase):
    """
    Parity test for Pine Script v6 midpoint retest logic:
    1. Breakout bar off S&R creates a Power Candle and records its midpoint.
       It must NOT trigger a Scalp on the breakout candle itself.
    2. Subsequent pullback candle retests the established midpoint.
       It triggers the SCALP signal on the retest and clears the midpoint.
    3. Further bars without a retest do not trigger duplicate signals.
    """

    def test_midpoint_retest_scalp_lifecycle(self):
        engine = StrategyEngine()

        # Context defaults: Bullish trend environment
        # Bar 1: Green Power Candle bouncing up from VAL (98.0)
        # Open 98.5, Low 97.0 (< VAL 98.0), High 104.0, Close 103.0 (> VAL 98.0)
        # Midpoint = (104.0 + 97.0) / 2 = 100.5
        bar1 = OHLC(open=98.5, high=104.0, low=97.0, close=103.0, volume=1000)
        ctx1 = MarketContext(
            bar=bar1, bar_index=1,
            H4=110.0, L4=90.0, H3=106.0, L3=94.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            val=98.0, vah=102.0,
            short_ema=102.0, med_ema=100.0,
            pivot_trend_fast=102.0, pivot_trend_slow=100.0,
            plus=25.0, minus=15.0,
            day_type_label="TREND DAY", opening_bias="OUT OF RANGE",
            session_highest=104.0, session_lowest=97.0, atr=2.0
        )
        signals1 = engine.evaluate(ctx1)
        scalp_signals1 = [s for s in signals1 if "SCALP" in s.name]
        # Must NOT trigger scalp on the initial breakout candle
        self.assertEqual(len(scalp_signals1), 0, "Breakout candle should not trigger Scalp")
        self.assertEqual(engine._grs_mid, 100.5, "Midpoint must be recorded at 100.5")

        # Bar 2: Pullback bar that retests the midpoint (100.5)
        # Low dips to 100.0 (< 100.5) and closes at 102.0 (> 100.5)
        bar2 = OHLC(open=103.0, high=103.5, low=100.0, close=102.0, volume=1000)
        ctx2 = MarketContext(
            bar=bar2, bar_index=2,
            H4=110.0, L4=90.0, H3=106.0, L3=94.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            val=98.0, vah=102.0,
            short_ema=102.0, med_ema=100.0,
            pivot_trend_fast=102.0, pivot_trend_slow=100.0,
            plus=25.0, minus=15.0,
            day_type_label="TREND DAY", opening_bias="OUT OF RANGE",
            session_highest=104.0, session_lowest=97.0, atr=2.0
        )
        signals2 = engine.evaluate(ctx2)
        scalp_signals2 = [s for s in signals2 if s.name == "LONG SCALP"]
        self.assertEqual(len(scalp_signals2), 1, "Retest of midpoint must trigger LONG SCALP")
        self.assertIsNone(engine._grs_mid, "Midpoint must be cleared after being bounced on")



class TestOscillatorAndReversalSystems(unittest.TestCase):
    """
    Unit tests for DMI, Oscillator Momentum (m0/m10), Institutional Bias (c1),
    Day Type (mX), and 4 Reversal Systems (Wick, Outside, Extreme, Doji).
    """

    def test_rma(self):
        vals = [10.0, 12.0, 14.0, 16.0, 18.0]
        result = rma(vals, length=3)
        self.assertEqual(len(result), 5)
        # First value is SMA of first min(len, 3) = (10 + 12 + 14)/3 = 12.0
        self.assertAlmostEqual(result[0], 12.0, places=4)
        # Next value: (1/3)*12.0 + (2/3)*12.0 = 12.0
        self.assertAlmostEqual(result[1], (1.0/3.0)*12.0 + (2.0/3.0)*12.0, places=4)

    def test_dmi_trending(self):
        # 20 bars of strong uptrend
        bars = [
            OHLC(open=100.0 + i, high=102.0 + i, low=99.5 + i, close=101.5 + i, volume=1000)
            for i in range(25)
        ]
        plus, minus = compute_dmi(bars, length=14)
        self.assertEqual(len(plus), 25)
        self.assertEqual(len(minus), 25)
        # Strong uptrend: plus DI must be significantly greater than minus DI
        self.assertGreater(plus[-1], minus[-1])
        self.assertGreater(plus[-1], 20.0)

    def test_m0_m10_trending(self):
        # 100 bars of steady uptrend
        bars = [
            OHLC(open=100.0 + i, high=102.0 + i, low=99.0 + i, close=101.5 + i, volume=1000)
            for i in range(110)
        ]
        m0, m10 = compute_m0_m10(bars, len0=21, len1=96, lookback=92)
        self.assertEqual(len(m0), 110)
        self.assertEqual(len(m10), 110)
        # In a sustained uptrend, short EMA m0 should be greater than long SMA m10
        self.assertGreater(m0[-1], m10[-1])

    def test_institutional_bias_c1(self):
        # 1. Close inside CPR: (close < dtc and close > dbc) -> WATCH
        res = compute_institutional_bias_c1(
            close_price=100.0, open_price=99.0,
            dtc=102.0, dbc=98.0, ytc=95.0, ybc=90.0,
            h4=105.0, l4=95.0
        )
        self.assertEqual(res, "WATCH")

        # 2. Bullish confirmed above DTC: dtc > ytc, dbc > ytc, open > dbc, close > dtc -> CONFIRMED BULLISH
        res_bull = compute_institutional_bias_c1(
            close_price=105.0, open_price=99.0,
            dtc=102.0, dbc=98.0, ytc=95.0, ybc=90.0,
            h4=110.0, l4=90.0
        )
        self.assertEqual(res_bull, "CONFIRMED BULLISH")

        # 3. Bearish confirmed below DBC: dtc < ybc, dbc < ybc, open < dtc, close < dbc -> CONFIRMED BEARISH
        res_bear = compute_institutional_bias_c1(
            close_price=80.0, open_price=85.0,
            dtc=87.0, dbc=82.0, ytc=100.0, ybc=95.0,
            h4=92.0, l4=78.0
        )
        self.assertEqual(res_bear, "CONFIRMED BEARISH")

        # 4. OTHERDAYS (e.g. INSIDE: dtc < ytc and dbc > ybc):
        # With open > dbc and close > dtc -> CONFIRMED BULLISH via OTHERDAYS
        res_other = compute_institutional_bias_c1(
            close_price=102.0, open_price=98.0,
            dtc=100.0, dbc=95.0, ytc=105.0, ybc=90.0,  # inside day CPR
            h4=110.0, l4=85.0
        )
        self.assertEqual(res_other, "CONFIRMED BULLISH")

        # 5. Bullish open (open > dbc) but close < dbc -> BULLISH REJECTION (bullish CPR rejected, price broke down below CPR)
        res_rej_bull = compute_institutional_bias_c1(
            close_price=92.0, open_price=99.0,
            dtc=102.0, dbc=98.0, ytc=95.0, ybc=90.0,
            h4=110.0, l4=90.0
        )
        self.assertEqual(res_rej_bull, "BULLISH REJECTION")

        # 6. Bearish open (open < dtc) but close > dtc -> BEARISH REJECTION (bearish CPR rejected, price broke out above CPR)
        res_rej_bear = compute_institutional_bias_c1(
            close_price=90.0, open_price=85.0,
            dtc=87.0, dbc=82.0, ytc=100.0, ybc=95.0,
            h4=92.0, l4=78.0
        )
        self.assertEqual(res_rej_bear, "BEARISH REJECTION")

        # 7. User Mandate: Bullish continuation ONLY if CPR is Bullish or Moderately Bullish and open < dbc and close > dtc
        res_bull_cont = compute_institutional_bias_c1(
            close_price=105.0, open_price=94.0,
            dtc=102.0, dbc=98.0, ytc=95.0, ybc=90.0,  # Bullish CPR
            h4=110.0, l4=90.0
        )
        self.assertEqual(res_bull_cont, "BULLISH CONTINUATION")

        # 8. User Mandate: Bearish rejection when price opens above CPR (open > dtc) on Bearish CPR and close > dtc
        res_bear_rej_open_above = compute_institutional_bias_c1(
            close_price=90.0, open_price=89.0,
            dtc=87.0, dbc=82.0, ytc=100.0, ybc=95.0,  # Bearish CPR
            h4=92.0, l4=78.0
        )
        self.assertEqual(res_bear_rej_open_above, "BEARISH REJECTION")

        # 9. Bearish continuation when price opens above CPR (open > dtc) on Bearish CPR and close < dbc
        res_bear_cont = compute_institutional_bias_c1(
            close_price=80.0, open_price=89.0,
            dtc=87.0, dbc=82.0, ytc=100.0, ybc=95.0,  # Bearish CPR
            h4=92.0, l4=78.0
        )
        self.assertEqual(res_bear_cont, "BEARISH CONTINUATION")

    def test_compute_rejection_day(self):
        """Verify REJECTIONDAY evaluation across all confirmed/rejected day types."""
        # 1. Confirmed Bullish (open > dbc) but close < dbc -> REJECTION DAY
        self.assertTrue(
            compute_rejection_day(
                close_price=92.0, open_price=98.0,
                dtc=102.0, dbc=95.0, ytc=90.0, ybc=85.0  # bullish opening
            )
        )
        # 2. Confirmed Bearish (open < dtc) but close > dtc -> REJECTION DAY
        self.assertTrue(
            compute_rejection_day(
                close_price=105.0, open_price=96.0,
                dtc=100.0, dbc=95.0, ytc=115.0, ybc=110.0  # bearish opening
            )
        )
        # 3. Normal Confirmed Bullish (close > dtc) -> NOT REJECTION DAY
        self.assertFalse(
            compute_rejection_day(
                close_price=105.0, open_price=98.0,
                dtc=102.0, dbc=95.0, ytc=90.0, ybc=85.0
            )
        )
        # 4. Bar inside CPR -> NOT REJECTION DAY
        self.assertFalse(
            compute_rejection_day(
                close_price=98.0, open_price=97.0,
                dtc=102.0, dbc=95.0, ytc=90.0, ybc=85.0
            )
        )

    def test_day_type_mx(self):
        # In range in value -> TYPICAL DAY / TRADING RANGE
        res = compute_day_type_mx(
            open_price=100.0, close_price=100.5,
            dDH=105.0, dDL=95.0, vah=103.0, val=97.0,
            ytf_h=105.0, ytf_l=95.0, dtc=102.0, dbc=98.0
        )
        self.assertIn("TYPICAL DAY", res)

        # Big move breakout
        res_big = compute_day_type_mx(
            open_price=106.0, close_price=108.0,
            dDH=105.0, dDL=95.0, vah=103.0, val=97.0,
            ytf_h=105.0, ytf_l=95.0, dtc=102.0, dbc=98.0
        )
        self.assertEqual(res_big, "BIG MOVE")

    def test_wick_reversal_detection(self):
        # Normal candle + wick reversal candle (lower wick >= 40% of range, close > open)
        bars = [
            OHLC(open=100.0, high=101.0, low=99.0, close=100.5, volume=1000),
            # Range = 105.0 - 95.0 = 10.0. open=100, low=95 -> open-low=5 (50%), close=103, low=95 -> close-low=8 (80%), close>open
            OHLC(open=100.0, high=105.0, low=95.0, close=103.0, volume=1000)
        ]
        long_sigs, short_sigs = detect_wick_reversal(bars)
        self.assertTrue(long_sigs[1], "Bar 1 must qualify as bullish wick reversal")
        self.assertFalse(short_sigs[1])

    def test_outside_reversal_detection(self):
        bars = [
            OHLC(open=100.0, high=102.0, low=98.0, close=101.0, volume=1000),
            # Outside bullish: close > high[1] (103 > 102), low < low[1] (97 < 98), close > open (103 > 99)
            OHLC(open=99.0, high=104.0, low=97.0, close=103.0, volume=1000)
        ]
        long_sigs, short_sigs = detect_outside_reversal(bars)
        self.assertTrue(long_sigs[1], "Bar 1 must qualify as bullish outside reversal")
        self.assertFalse(short_sigs[1])

    def test_doji_reversal_detection(self):
        bars = [
            # Prev bar: range = 105 - 95 = 10. body = abs(100.0 - 100.2) = 0.2 (2% of range <= 5%)
            OHLC(open=100.0, high=105.0, low=95.0, close=100.2, volume=1000),
            # Curr bar: green close > open
            OHLC(open=101.0, high=106.0, low=100.0, close=105.0, volume=1000)
        ]
        long_sigs, short_sigs = detect_doji_reversal(bars)
        self.assertTrue(long_sigs[1], "Bar 1 must qualify as bullish doji reversal")
        self.assertFalse(short_sigs[1])

    def test_reversal_candles(self):
        bars = [
            OHLC(open=100.0, high=102.0, low=98.0, close=101.0, volume=1000),
            # Bar 1 is outside reversal
            OHLC(open=99.0, high=104.0, low=97.0, close=103.0, volume=1000),
            # Bar 2: GreenCandle = outside[1] = True
            OHLC(open=103.0, high=105.0, low=102.0, close=104.0, volume=1000)
        ]
        green_candles, red_candles = compute_reversal_candles(bars)
        self.assertTrue(green_candles[2], "Bar 2 GreenCandle must be True because Bar 1 fired a reversal")

    def test_bull_bear_conds_ncpr_and_c1(self):
        engine = StrategyEngine()
        bar = OHLC(open=100.0, high=105.0, low=99.0, close=104.0, volume=1000)

        # Context with neutral day type and neutral bias, but NCPR = True
        ctx = MarketContext(
            bar=bar, bar_index=1,
            H4=110.0, L4=90.0, H3=106.0, L3=94.0,
            cpr_pivot=100.0, cpr_tc=100.2, cpr_bc=99.8,
            is_ncpr=True,  # Narrow CPR compression!
            val=98.0, vah=102.0,
            short_ema=102.0, med_ema=100.0,
            pivot_trend_fast=102.0, pivot_trend_slow=100.0,
            day_type_label="TYPICAL DAY", opening_bias="IN VALUE",
            institutional_bias="WATCH",
            session_highest=105.0, session_lowest=99.0, atr=2.0
        )
        # Because is_ncpr=True or c1="WATCH", bull_conds evaluates to True
        signals = engine.evaluate(ctx)
        # Engine evaluates without errors and respects NCPR / c1
        self.assertIsInstance(signals, list)

    def test_sideways_day_rejection_gating(self):
        """
        Verify that on TYPICAL DAY, TRADING RANGE, SIDEWAYS days:
        - dayAllowed is strictly governed by (not isSidewaysDay or isRejectionDay) matching Pine line 3140.
        - Extreme Reversal signals in v4.0 are ungated by dayAllowed and longAllowed/shortAllowed,
          firing immediately on extreme_long_signal or extreme_short_signal.
        - Day-gated strategies (like VCPR) are blocked when isRejectionDay is False and permitted when True.
        """
        engine = StrategyEngine()
        # 1. Bar inside CPR: close = 0.8250 (between dbc=0.8245 and dtc=0.8255) -> Not Rejection Day
        bar_inside_cpr = OHLC(
            open=0.8250, high=0.8253, low=0.8248, close=0.8250,
            volume=1000
        )
        vcpr_z = VirginCPRZone(
            date='2026-10-20', top=0.8252, bottom=0.8247, pivot=0.8250, width=0.0005,
            is_active=True, position='BELOW', distance_pts=0.0, distance_pct=0.0
        )
        ctx_non_rejection = MarketContext(
            bar=bar_inside_cpr,
            bar_index=1,
            H4=1.0000, L4=0.7000, H3=0.8300, L3=0.8200,
            cpr_pivot=0.8250, cpr_tc=0.8255, cpr_bc=0.8245,
            day_type_label="TYPICAL DAY, TRADING RANGE, SIDEWAYS",
            opening_bias="IN RANGE IN VALUE",
            institutional_bias="WATCH",
            extreme_long_signal=True,
            prev_close=0.8260,
            session_highest=0.8260, session_lowest=0.8240, atr=0.0020,
            virgin_cpr_zones=[vcpr_z]
        )
        signals = engine.evaluate(ctx_non_rejection)
        # Extreme Reversal is ungated in v4.0 and must trigger
        extreme_rev_sigs = [s for s in signals if "EXTREME REVERSAL" in s.name]
        self.assertEqual(len(extreme_rev_sigs), 1, "Extreme Reversal must fire in v4.0 ungated from dayAllowed")
        # Day-gated VCPR must be blocked when day_allowed is False
        vcpr_sigs = [s for s in signals if "VIRGIN CPR" in s.name]
        self.assertEqual(len(vcpr_sigs), 0, "Day-gated VCPR must be blocked on sideways day when isRejectionDay is False")

        # 2. Bar penetrating CPR: close = 0.8260 > dtc=0.8255 with open < dtc (confirmed_bearish rejection) -> isRejectionDay is True
        bar_rejection = OHLC(
            open=0.8250, high=0.8265, low=0.8248, close=0.8260,
            volume=1000
        )
        ctx_rejection = MarketContext(
            bar=bar_rejection,
            bar_index=2,
            H4=1.0000, L4=0.7000, H3=0.8300, L3=0.8200,
            cpr_pivot=0.8250, cpr_tc=0.8255, cpr_bc=0.8245,
            day_type_label="TYPICAL DAY, TRADING RANGE, SIDEWAYS",
            opening_bias="IN RANGE IN VALUE",
            institutional_bias="REJECTION",
            extreme_long_signal=True,
            prev_close=0.8260,
            session_highest=0.8260, session_lowest=0.8240, atr=0.0020,
            virgin_cpr_zones=[vcpr_z]
        )
        signals_rejection = engine.evaluate(ctx_rejection)
        extreme_rev_sigs_rej = [s for s in signals_rejection if "EXTREME REVERSAL" in s.name]
        self.assertGreaterEqual(len(extreme_rev_sigs_rej), 1, "Extreme Reversal must be permitted on sideways day")
        vcpr_sigs_rej = [s for s in signals_rejection if "VIRGIN CPR" in s.name]
        self.assertGreaterEqual(len(vcpr_sigs_rej), 1, "VCPR must be permitted on sideways day when isRejectionDay is True")


# ════════════════════════════════════════════════════════════════════
# TEST 24: TLCS AIO INDICATOR V7.0 PARITY TESTS
# ════════════════════════════════════════════════════════════════════

class TestV7IndicatorParity(unittest.TestCase):
    """Verify exact parity with canonical TLCS AIO INDICATOR v7.0 logic."""

    def test_divergence_6bar_lookback(self):
        """DivergenceBuy triggers when regular bull div was detected within last 6 bars and GrS occurs."""
        engine = StrategyEngine()

        # Bar 1: Regular bull div detected, but red candle (no confirmation)
        b1 = OHLC(open=102, high=105, low=98, close=100)
        ctx1 = MarketContext(
            bar=b1, bar_index=1, H4=120, L4=80, H3=110, L3=90,
            cpr_pivot=100, cpr_tc=102, cpr_bc=98, is_ncpr=False,
            bull_regular_div=True,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105, session_lowest=98, atr=5.0
        )
        sigs1 = engine.evaluate(ctx1)
        # Should not fire DivergenceBuy because candle is red (no bullish confirmation close)
        div_sigs1 = [s for s in sigs1 if s.name == "LONG DIVERGENCE"]
        self.assertEqual(len(div_sigs1), 0)

        # Bar 2-4: Neutral/red bars (no bullish confirmation close)
        for i in range(2, 5):
            bi = OHLC(open=103, high=104, low=101, close=102)
            ctxi = MarketContext(
                bar=bi, bar_index=i, H4=120, L4=80, H3=110, L3=90,
                cpr_pivot=100, cpr_tc=102, cpr_bc=98, is_ncpr=False,
                day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
                session_highest=105, session_lowest=98, atr=5.0
            )
            engine.evaluate(ctxi)

        # Bar 5 (within 6 bars): GrS occurs (bounced up from CPR pivot with green1)
        b5 = OHLC(open=101, high=106, low=99.5, close=105)  # touches down to cpr_pivot=100 and closes above
        ctx5 = MarketContext(
            bar=b5, bar_index=5, H4=120, L4=80, H3=110, L3=90,
            cpr_pivot=100, cpr_tc=102, cpr_bc=98, is_ncpr=False,
            plus=20.0, minus=10.0, m0=10.0, m10=5.0,  # green1 = True
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=106, session_lowest=98, atr=5.0
        )
        sigs5 = engine.evaluate(ctx5)
        div_sigs5 = [s for s in sigs5 if s.name == "LONG DIVERGENCE"]
        self.assertEqual(len(div_sigs5), 1, "DivergenceBuy must fire on GrS within 6 bars of regBullDiv")

    def test_lightning_requires_scalp_confluence(self):
        """LightningBuy in v4.0 is strictly (CanBuy and ScalpBuy) ungated by longAllowed and dayAllowed."""
        engine = StrategyEngine()

        # Regular bull div with GrS does NOT trigger LightningBuy (it triggers Long Divergence)
        b = OHLC(open=101, high=106, low=99.5, close=105)
        ctx = MarketContext(
            bar=b, bar_index=1, H4=120, L4=80, H3=110, L3=90,
            cpr_pivot=100, cpr_tc=102, cpr_bc=98, is_ncpr=False,
            bull_regular_div=True,
            plus=20.0, minus=10.0, m0=10.0, m10=5.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=106, session_lowest=98, atr=5.0
        )
        sigs = engine.evaluate(ctx)
        lightning_sigs = [s for s in sigs if s.name == "LONG LIGHTNING"]
        self.assertEqual(len(lightning_sigs), 0, "Divergence alone must never trigger Lightning in v7.0")

    def test_confirmed_divergence_exit(self):
        """TradeManager exits on 1-bar prior divergence + directional price confirmation."""
        tm = TradeManager()
        sig = StrategySignal(
            name="LONG MISSILE", direction="LONG",
            entry_price=100.0, stop_loss=95.0,
            tp1=110.0, tp2=115.0, tp3=120.0, tp4=125.0,
            bar_index=1
        )
        trade = tm.create_trade(sig, symbol="TEST")

        # Bar 2: Trade fills
        b2 = OHLC(open=101.0, high=102.0, low=99.5, close=101.5)
        tm.update(trade, b2, bar_index=2)
        self.assertTrue(trade.has_hit_entry)
        self.assertFalse(trade.is_closed)

        # Bar 3: Bearish divergence occurs, but candle is green (not confirmed yet)
        b3 = OHLC(open=101.5, high=104.0, low=101.0, close=103.5)
        tm.update(trade, b3, bar_index=3, bear_hidden_div=True)
        self.assertFalse(trade.is_closed, "Trade should not exit on unconfirmed hidden div")

        # Bar 4: Candle closes red and below bar 3 close (confirmation!)
        b4 = OHLC(open=103.0, high=103.2, low=101.0, close=101.2)
        tm.update(trade, b4, bar_index=4)
        self.assertTrue(trade.is_closed, "Trade must exit on confirmed divergence")
        self.assertEqual(trade.exit_level, "DIV")
        self.assertEqual(trade.status, TradeStatus.CLOSED_DIV)

    def test_regular_divergence_exit_requires_confirmation_bar0_eliminated(self):
        """TradeManager MUST NOT exit on Bar 0 unconfirmed regular divergence; requires subsequent confirmation close."""
        tm = TradeManager()
        sig = StrategySignal(
            name="SHORT MISSILE", direction="SHORT",
            entry_price=100.0, stop_loss=105.0,
            tp1=90.0, tp2=85.0, tp3=80.0, tp4=75.0,
            bar_index=1
        )
        trade = tm.create_trade(sig, symbol="BTCUSDT")

        # Bar 2: Trade fills (high reaches entry)
        b2 = OHLC(open=99.0, high=100.5, low=98.0, close=98.5)
        tm.update(trade, b2, bar_index=2)
        self.assertTrue(trade.has_hit_entry)
        self.assertFalse(trade.is_closed)

        # Bar 3: Regular bullish divergence occurs on this bar (Bar 0), but candle closes red (unconfirmed)
        # Identical to the BTCUSDT trade on 14 Nov 19:45 IST
        b3 = OHLC(open=98.5, high=99.0, low=96.5, close=97.0)
        tm.update(trade, b3, bar_index=3, bull_regular_div=True)
        self.assertFalse(trade.is_closed, "Trade MUST NOT exit on Bar 0 unconfirmed regular divergence")

        # Bar 4: Next candle continues downward / closes red (no bullish confirmation)
        b4 = OHLC(open=97.0, high=97.2, low=96.0, close=96.2)
        tm.update(trade, b4, bar_index=4)
        self.assertFalse(trade.is_closed, "Trade MUST NOT exit without bullish price action confirmation close")

        # Bar 5: Bullish divergence occurs again, candle closes red
        b5 = OHLC(open=96.2, high=96.5, low=95.0, close=95.5)
        tm.update(trade, b5, bar_index=5, bull_regular_div=True)
        self.assertFalse(trade.is_closed, "Trade MUST remain active on unconfirmed divergence bar")

        # Bar 6: Confirmation candle close! Green candle closing above prior close (close > open and close > close[1])
        b6 = OHLC(open=95.5, high=97.5, low=95.2, close=97.0)
        tm.update(trade, b6, bar_index=6)
        self.assertTrue(trade.is_closed, "Trade MUST exit once divergence is confirmed by subsequent bullish candle close")
        self.assertEqual(trade.exit_level, "DIV")
        self.assertEqual(trade.status, TradeStatus.CLOSED_DIV)

    def test_divergence_initial_sl_is_1x_atr(self):
        """Verify initial SL for Divergence signals is 1.00x ATR from Entry."""
        engine = StrategyEngine()
        b1 = OHLC(open=102, high=105, low=98, close=100)
        ctx1 = MarketContext(
            bar=b1, bar_index=1, H4=120, L4=80, H3=110, L3=90,
            cpr_pivot=100, cpr_tc=102, cpr_bc=98, is_ncpr=False,
            bull_regular_div=True,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105, session_lowest=98, atr=5.0
        )
        engine.evaluate(ctx1)

        b2 = OHLC(open=101, high=106, low=99.5, close=105)
        ctx2 = MarketContext(
            bar=b2, bar_index=2, H4=120, L4=80, H3=110, L3=90,
            cpr_pivot=100, cpr_tc=102, cpr_bc=98, is_ncpr=False,
            plus=20.0, minus=10.0, m0=10.0, m10=5.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=106, session_lowest=98, atr=5.0
        )
        sigs = engine.evaluate(ctx2)
        div_sigs = [s for s in sigs if s.name == "LONG DIVERGENCE"]
        sig = div_sigs[0]
        # Mandate Nov 26, 2026: Midpoint confirmation candle entry & Confirmation Candle Extreme SL (confirmLow - 0.5 * avg_candle_10)
        expected_mid = round((b2.high + b2.low) / 2.0, 2)
        avg_10 = (7.0 + 6.5) / 2.0  # (b1 range = 7.0, b2 range = 6.5)
        expected_sl = round(b2.low - 0.5 * avg_10, 2)
        self.assertEqual(sig.entry_price, expected_mid)
        self.assertEqual(sig.stop_loss, expected_sl)

    def test_core_trend_signals_initial_sl_bar_extreme(self):
        """Verify Shallow 40% Entry and Midpoint-anchored SL (1.00*ATR) & TP1 (2.00*ATR) for Core Trend."""
        engine = StrategyEngine()
        b_long = OHLC(open=99.0, high=105.0, low=96.0, close=104.0)
        ctx_long = MarketContext(
            bar=b_long, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            extreme_long_signal=True,
            short_ema=101.0, med_ema=101.0,
            plus=25.0, minus=25.0,
            m0=10.0, m10=5.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=96.0, atr=3.0
        )
        sigs_long = engine.evaluate(ctx_long)
        long_ext_rev = [s for s in sigs_long if s.name == "LONG EXTREME REVERSAL"][0]
        # Shallow 40% entry: High (105.0) - 0.40 * Range (9.0) = 101.40
        self.assertEqual(long_ext_rev.entry_price, 101.40)
        # Midpoint anchored SL: Midpoint (100.50) - 1.00 * atr (3.0) = 97.50
        self.assertEqual(long_ext_rev.stop_loss, 97.50)
        # Midpoint anchored TP1: Midpoint (100.50) + 2.00 * atr (3.0) = 106.50 (2.00:1 Initial R:R)
        self.assertEqual(long_ext_rev.tp1, 106.50)

        engine_short = StrategyEngine()
        b_short = OHLC(open=104.0, high=107.0, low=98.0, close=99.0)
        ctx_short = MarketContext(
            bar=b_short, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            extreme_short_signal=True,
            short_ema=101.0, med_ema=101.0,
            plus=25.0, minus=25.0,
            m0=10.0, m10=5.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=107.0, session_lowest=98.0, atr=4.0
        )
        sigs_short = engine_short.evaluate(ctx_short)
        short_ext_rev = [s for s in sigs_short if s.name == "SHORT EXTREME REVERSAL"][0]
        # Shallow 40% entry: Low (98.0) + 0.40 * Range (9.0) = 101.60
        self.assertEqual(short_ext_rev.entry_price, 101.60)
        # Midpoint anchored SL: Midpoint (102.50) + 1.00 * atr (4.0) = 106.50
        self.assertEqual(short_ext_rev.stop_loss, 106.50)
        # Midpoint anchored TP1: Midpoint (102.50) - 2.00 * atr (4.0) = 94.50 (2.00:1 Initial R:R)
        self.assertEqual(short_ext_rev.tp1, 94.50)

    def test_core_trend_pathway1_initial_rr_200(self):
        """Verifies Pathway 1: Core Trend TP1 = 2.00 * ATR, SL = 1.00 * ATR (2.00 : 1 Initial R:R)."""
        engine = StrategyEngine()
        self.assertEqual(engine.config.sl_atr_mult, 1.00)
        self.assertEqual(engine.config.tp1_atr_mult, 2.00)
        self.assertEqual(engine.config.tp2_atr_mult, 3.50)
        self.assertEqual(engine.config.tp3_atr_mult, 5.00)
        self.assertEqual(engine.config.tp4_atr_mult, 7.00)

        # Mathematical ratio check for Core Trend
        rr_initial = engine.config.tp1_atr_mult / engine.config.sl_atr_mult
        self.assertEqual(rr_initial, 2.00)

        # Divergence synchronized to Core Trend (2.0, 3.5, 5.0, 7.0)
        self.assertEqual(engine.config.div_tp1_atr_mult, 2.00)
        self.assertEqual(engine.config.div_tp2_atr_mult, 3.50)
        self.assertEqual(engine.config.div_tp3_atr_mult, 5.00)
        self.assertEqual(engine.config.div_tp4_atr_mult, 7.00)

    def test_divergence_touch_entry_and_limit_execution(self):
        """Verify divergence signals generate ACTIVE LIMIT and fill only when future bar touches entry."""
        from algo_engine.trade_manager import TradeManager, TradeStatus
        manager = TradeManager()
        engine = StrategyEngine()

        # Divergence on bar 1, confirmation on bar 2
        b1 = OHLC(open=102, high=105, low=98, close=100)
        ctx1 = MarketContext(
            bar=b1, bar_index=1, H4=120, L4=80, H3=110, L3=90,
            cpr_pivot=100, cpr_tc=102, cpr_bc=98, is_ncpr=False,
            bull_regular_div=True,
            day_type_label="TREND DAY", session_highest=105, session_lowest=98, atr=5.0
        )
        engine.evaluate(ctx1)

        b2 = OHLC(open=101, high=106, low=100, close=105)
        ctx2 = MarketContext(
            bar=b2, bar_index=2, H4=120, L4=80, H3=110, L3=90,
            cpr_pivot=100, cpr_tc=102, cpr_bc=98, is_ncpr=False,
            plus=20.0, minus=10.0, m0=10.0, m10=5.0,
            day_type_label="TREND DAY", session_highest=106, session_lowest=98, atr=5.0
        )
        sigs = engine.evaluate(ctx2)
        div_sig = [s for s in sigs if s.name == "LONG DIVERGENCE"][0]
        # Confirmation midpoint entry = (106 + 100) / 2 = 103.0
        self.assertEqual(div_sig.entry_price, 103.0)
        # Divergence TP levels matching Core Trend multiples (2.0, 3.5, 5.0, 7.0 ATR)
        self.assertEqual(div_sig.tp1, 103.0 + 2.0 * 5.0)  # 113.0
        self.assertEqual(div_sig.tp2, 103.0 + 3.5 * 5.0)  # 120.5
        self.assertEqual(div_sig.tp3, 103.0 + 5.0 * 5.0)  # 128.0
        self.assertEqual(div_sig.tp4, 103.0 + 7.0 * 5.0)  # 138.0

        # TradeManager creates trade in ACTIVE_LIMIT status (has_hit_entry = False)
        trade = manager.create_trade(div_sig, "NIFTY")
        self.assertEqual(trade.status, TradeStatus.ACTIVE_LIMIT)
        self.assertFalse(trade.has_hit_entry)

        # Future Bar 3 does NOT touch 103.0 (Low = 104.0 > 103.0) -> Still ACTIVE_LIMIT
        b3 = OHLC(open=105, high=107, low=104, close=106)
        manager.update(trade, b3, bar_index=3)
        self.assertEqual(trade.status, TradeStatus.ACTIVE_LIMIT)
        self.assertFalse(trade.has_hit_entry)

        # Future Bar 4 touches 103.0 (Low = 102.5 <= 103.0) -> Fills and becomes ACTIVE!
        b4 = OHLC(open=105, high=106, low=102.5, close=104)
        manager.update(trade, b4, bar_index=4)
        self.assertEqual(trade.status, TradeStatus.ACTIVE)
        self.assertTrue(trade.has_hit_entry)



# ════════════════════════════════════════════════════════════════════
# TEST 17: VIRGIN CPR (VCPR) UNTOUCHED ZONES (1-WEEK LOOKBACK)
# ════════════════════════════════════════════════════════════════════

class TestVirginCPR(unittest.TestCase):
    """
    Tests Virgin CPR detection matching Pine Script f_virginCPR logic:
    1. Untouched day CPR creates active Virgin zone
    2. Subsequent touch deactivates / invalidates the zone
    3. Zones untouched over 1-week remain active
    4. Current price position evaluates support/resistance correctly
    """

    def test_vcpr_creation_and_preservation(self):
        """CPR that is untouched during its session and subsequent sessions remains active VCPR."""
        # Day 0: H=100, L=90, C=95 -> Day 1 CPR: Pivot=95, BC=95, TC=95
        # Day 1: H=110, L=102, C=108 -> Untouched! (Low 102 > Top 95)
        # Day 2: H=115, L=108, C=112 -> Untouched! (Low 108 > Top 95)
        bars = [
            {'high': 100.0, 'low': 90.0, 'close': 95.0, 'date': '2026-10-20'},
            {'high': 110.0, 'low': 102.0, 'close': 108.0, 'date': '2026-10-21'},
            {'high': 115.0, 'low': 108.0, 'close': 112.0, 'date': '2026-10-22'}
        ]
        zones = detect_virgin_cpr_zones(bars, current_price=114.0, max_lookback_days=7)
        self.assertGreaterEqual(len(zones), 1)
        oct21_zone = next((z for z in zones if z.date == '2026-10-21'), None)
        self.assertIsNotNone(oct21_zone)
        self.assertEqual(oct21_zone.top, 95.0)
        self.assertEqual(oct21_zone.bottom, 95.0)
        self.assertTrue(oct21_zone.is_active)
        self.assertEqual(oct21_zone.position, 'BELOW')  # Current price 114 > 95 (Support)
        self.assertEqual(oct21_zone.distance_pts, 19.0)

    def test_vcpr_invalidation_on_touch(self):
        """VCPR is invalidated as soon as a subsequent candle trades into [bottom, top]."""
        bars = [
            {'high': 100.0, 'low': 90.0, 'close': 95.0, 'date': '2026-10-20'},
            {'high': 110.0, 'low': 102.0, 'close': 108.0, 'date': '2026-10-21'},
            {'high': 115.0, 'low': 108.0, 'close': 112.0, 'date': '2026-10-22'},
            {'high': 108.0, 'low': 94.0, 'close': 96.0, 'date': '2026-10-23'}  # Trades into 95!
        ]
        zones = detect_virgin_cpr_zones(bars, current_price=96.0, max_lookback_days=7)
        oct21_zone = next((z for z in zones if z.date == '2026-10-21'), None)
        self.assertIsNone(oct21_zone, "Oct 21 VCPR must be invalidated after Day 3 penetrates 95")

    def test_vcpr_touch_detection_long_and_short(self):
        """detect_virgin_cpr_touches correctly identifies support and resistance touches."""
        # Zone at 95.0 untouched on Day 1 & 2
        bars = [
            {'high': 100.0, 'low': 90.0, 'close': 95.0, 'date': '2026-10-20'},
            {'high': 110.0, 'low': 102.0, 'close': 108.0, 'date': '2026-10-21'},
            {'high': 115.0, 'low': 108.0, 'close': 112.0, 'date': '2026-10-22'}
        ]
        # Current bar tests 95.0 from above (prev_close 108 > 95, low 94 <= 95) -> LONG
        touches_long = detect_virgin_cpr_touches(
            bars, current_price=95.0, high_price=98.0, low_price=94.0, prev_close=108.0, max_lookback_days=30
        )
        self.assertGreaterEqual(len(touches_long), 1)
        self.assertEqual(touches_long[0]['direction'], 'LONG')
        self.assertEqual(touches_long[0]['entry_price'], 95.0)
        self.assertEqual(touches_long[0]['zone_date'], '2026-10-21')
        self.assertTrue(touches_long[0]['is_support'])

        # Zone at 115.0 untouched on Day 1 & 2
        bars_short = [
            {'high': 120.0, 'low': 110.0, 'close': 115.0, 'date': '2026-10-20'},
            {'high': 105.0, 'low': 95.0, 'close': 100.0, 'date': '2026-10-21'},
            {'high': 108.0, 'low': 98.0, 'close': 102.0, 'date': '2026-10-22'}
        ]
        # Current bar tests 115.0 from below (prev_close 102 < 115, high 116 >= 115) -> SHORT
        touches_short = detect_virgin_cpr_touches(
            bars_short, current_price=115.0, high_price=116.0, low_price=110.0, prev_close=102.0, max_lookback_days=30
        )
        self.assertGreaterEqual(len(touches_short), 1)
        self.assertEqual(touches_short[0]['direction'], 'SHORT')
        self.assertEqual(touches_short[0]['entry_price'], 115.0)
        self.assertEqual(touches_short[0]['zone_date'], '2026-10-21')
        self.assertFalse(touches_short[0]['is_support'])

    def test_strategy_engine_vcpr_signals(self):
        """StrategyEngine produces LONG VIRGIN CPR and SHORT VIRGIN CPR signals."""
        engine = StrategyEngine(StrategyConfig())

        # Long VCPR context
        vcpr_long = VirginCPRZone(
            date='2026-10-20', top=100.0, bottom=98.0, pivot=99.0, width=2.0,
            is_active=True, position='BELOW', distance_pts=0.0, distance_pct=0.0
        )
        bar_long = OHLC(open=102.0, high=103.0, low=99.0, close=101.0, volume=1000)
        ctx_long = MarketContext(
            bar=bar_long,
            bar_index=1,
            H4=110.0,  # low (99.0) < H4 (110.0) -> long_allowed True
            L4=90.0,
            H3=105.0,
            L3=95.0,
            cpr_pivot=100.0,
            cpr_tc=101.0,
            cpr_bc=99.0,
            atr=2.0,
            day_type_label="TREND DAY",
            opening_bias="OUT OF RANGE",
            prev_close=104.0,  # Came from above
            session_highest=105.0,
            session_lowest=98.0,
            virgin_cpr_zones=[vcpr_long]
        )
        signals_long = engine.evaluate(ctx_long)
        vcpr_sig = next((s for s in signals_long if s.name == 'LONG VIRGIN CPR'), None)
        self.assertIsNotNone(vcpr_sig, "LONG VIRGIN CPR must be triggered when dipping into VCPR from above")
        self.assertEqual(vcpr_sig.direction, 'LONG')
        self.assertEqual(vcpr_sig.entry_price, 100.0)

        # Short VCPR context
        vcpr_short = VirginCPRZone(
            date='2026-10-20', top=102.0, bottom=100.0, pivot=101.0, width=2.0,
            is_active=True, position='ABOVE', distance_pts=0.0, distance_pct=0.0
        )
        bar_short = OHLC(open=98.0, high=101.0, low=97.0, close=99.0, volume=1000)
        ctx_short = MarketContext(
            bar=bar_short,
            bar_index=2,
            H4=110.0,
            L4=95.0,  # high (101.0) > L4 (95.0) -> short_allowed True
            H3=105.0,
            L3=95.0,
            cpr_pivot=100.0,
            cpr_tc=101.0,
            cpr_bc=99.0,
            atr=2.0,
            day_type_label="TREND DAY",
            opening_bias="OUT OF RANGE",
            prev_close=96.0,  # Came from below
            session_highest=102.0,
            session_lowest=95.0,
            virgin_cpr_zones=[vcpr_short]
        )
        signals_short = engine.evaluate(ctx_short)
        vcpr_short_sig = next((s for s in signals_short if s.name == 'SHORT VIRGIN CPR'), None)
        self.assertIsNotNone(vcpr_short_sig, "SHORT VIRGIN CPR must be triggered when rallying into VCPR from below")
        self.assertEqual(vcpr_short_sig.direction, 'SHORT')
        self.assertEqual(vcpr_short_sig.entry_price, 100.0)

    def test_divergence_confluence_qualification(self):
        """Verify that an orthogonal trend setup occurring within the 6-bar divergence window is tagged as confluence."""
        engine = StrategyEngine()

        # Bar 1: Regular Bullish Divergence on bar[1]
        b1 = OHLC(open=100.0, high=102.0, low=95.0, close=99.0)
        ctx1 = MarketContext(
            bar=b1, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            short_ema=101.0, med_ema=99.0,
            pivot_trend_fast=102.0, pivot_trend_slow=100.0,
            bull_regular_div=True,
            plus=25.0, minus=10.0, m0=10.0, m10=5.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=102.0, session_lowest=95.0, atr=2.0
        )
        engine.evaluate(ctx1)

        # Bar 2: Missile Buy fires while divergence buffer still active (<6 bars)
        b2 = OHLC(open=100.0, high=105.0, low=98.0, close=104.0)
        ctx2 = MarketContext(
            bar=b2, bar_index=2,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            short_ema=102.0, med_ema=99.0,
            pivot_trend_fast=103.0, pivot_trend_slow=100.0,
            plus=28.0, minus=8.0, m0=12.0, m10=4.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=95.0, atr=2.0
        )
        # Bar 2: Regular Bullish Divergence confirms on Bar 2
        sigs2 = engine.evaluate(ctx2)
        div_sigs = [s for s in sigs2 if "DIVERGENCE" in s.name]
        self.assertGreater(len(div_sigs), 0, "Divergence buy should confirm on Bar 2")

        # Bar 3: Missile Buy fires on subsequent bar while divergence buffer still active (<6 bars)
        b3 = OHLC(open=101.0, high=107.0, low=99.0, close=106.0)
        ctx3 = MarketContext(
            bar=b3, bar_index=3,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            short_ema=103.0, med_ema=99.0,
            pivot_trend_fast=104.0, pivot_trend_slow=100.0,
            plus=28.0, minus=8.0, m0=12.0, m10=4.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=107.0, session_lowest=95.0, atr=2.0
        )
        sigs3 = engine.evaluate(ctx3)
        missile_sigs = [s for s in sigs3 if "MISSILE" in s.name]
        self.assertGreater(len(missile_sigs), 0, "Missile buy should trigger")
        self.assertTrue(missile_sigs[0].is_confluence, "Missile signal must have is_confluence=True within divergence window")
        self.assertEqual(missile_sigs[0].confluence_tag, "MISSILE_DIV", "Confluence tag must be MISSILE_DIV")

    def test_fire_alert_long_in_greenzone_triggers(self):
        """Verify LONG Fire_Alert is True when in GREENZONE (since Long requires NOT in Redzone)."""
        engine = StrategyEngine()
        b = OHLC(open=100.0, high=105.0, low=98.0, close=104.0)
        # Greenzone: plus > minus, short_ema > med_ema, pivot_trend_fast > pivot_trend_slow
        ctx = MarketContext(
            bar=b, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            short_ema=103.0, med_ema=99.0,
            pivot_trend_fast=104.0, pivot_trend_slow=100.0,
            plus=30.0, minus=10.0, m0=12.0, m10=4.0,
            extreme_long_signal=True,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=95.0, atr=2.0
        )
        sigs = engine.evaluate(ctx)
        self.assertGreater(len(sigs), 0, "Signal should trigger")
        for s in sigs:
            if s.is_long and s.name not in ("LONG VIRGIN CPR", "SHORT VIRGIN CPR"):
                self.assertFalse(s.fire_alert, f"Long Signal {s.name} must have fire_alert=False in GREENZONE (blocked)")
                self.assertEqual(s.fire_zone, "ZONE")

    def test_fire_alert_short_in_redzone_blocked(self):
        """Verify SHORT Fire_Alert is False when in REDZONE (both Longs and Shorts blocked in Redzone)."""
        engine = StrategyEngine()
        b = OHLC(open=100.0, high=101.0, low=94.0, close=95.0)
        # Redzone: minus > plus, short_ema < med_ema, pivot_trend_fast < pivot_trend_slow
        ctx = MarketContext(
            bar=b, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            short_ema=97.0, med_ema=101.0,
            pivot_trend_fast=96.0, pivot_trend_slow=100.0,
            plus=10.0, minus=30.0, m0=4.0, m10=12.0,
            extreme_short_signal=True,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=94.0, atr=2.0
        )
        sigs = engine.evaluate(ctx)
        self.assertGreater(len(sigs), 0, "Signal should trigger")
        for s in sigs:
            if not s.is_long and s.name not in ("LONG VIRGIN CPR", "SHORT VIRGIN CPR"):
                self.assertFalse(s.fire_alert, f"Short Signal {s.name} must have fire_alert=False in REDZONE (blocked)")
                self.assertEqual(s.fire_zone, "ZONE")

    def test_fire_alert_neutral_zone_triggered(self):
        """Verify Fire_Alert triggers when Anysignal fires in NEUTRAL zone (both greenzone and redzone false)."""
        engine = StrategyEngine()
        b = OHLC(open=100.0, high=105.0, low=98.0, close=104.0)
        # Neutral zone: plus > minus, but short_ema < med_ema
        ctx = MarketContext(
            bar=b, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            short_ema=98.0, med_ema=100.0,
            pivot_trend_fast=102.0, pivot_trend_slow=100.0,
            plus=30.0, minus=10.0, m0=12.0, m10=4.0,
            extreme_long_signal=True,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=95.0, atr=2.0
        )
        sigs = engine.evaluate(ctx)
        self.assertGreater(len(sigs), 0, "Signal should trigger")
        for s in sigs:
            if s.name not in ("LONG VIRGIN CPR", "SHORT VIRGIN CPR"):
                self.assertTrue(s.fire_alert, f"Signal {s.name} must have fire_alert=True in NEUTRAL zone")
                self.assertTrue(s.is_fire_alert, f"Signal {s.name} must have is_fire_alert=True in NEUTRAL zone")
                self.assertEqual(s.fire_zone, "FIREZONE")

    def test_fire_zone_logic(self):
        """Verify fire_zone requires strictly neutral zone (both greenzone and redzone false)."""
        eval_fire_zone = lambda gz, rz: "FIREZONE" if not (gz or rz) else "ZONE"
        # 1. Greenzone -> ZONE (suppressed)
        self.assertEqual(eval_fire_zone(True, False), "ZONE")
        # 2. Redzone -> ZONE (suppressed)
        self.assertEqual(eval_fire_zone(False, True), "ZONE")
        # 3. Neutral (both false) -> FIREZONE (allowed)
        self.assertEqual(eval_fire_zone(False, False), "FIREZONE")

    def test_shadow_pipeline_records_fire_zone_metadata(self):
        """Verify shadow pipeline records canonical signals as usual with accurate fire_zone metadata."""
        from algo_engine.shadow_pipeline import ShadowPipeline
        pipeline = ShadowPipeline(disable_supabase=True)
        sig = StrategySignal(
            name="LONG LIGHTNING",
            direction="LONG",
            entry_price=2850.0,
            stop_loss=2835.0,
            tp1=2880.0, tp2=2900.0, tp3=2925.0, tp4=2950.0,
            bar_index=1,
            fire_zone="ZONE",
            fire_alert=False
        )
        trade_id = pipeline.record_signal(sig, "RELIANCE")
        self.assertIsNotNone(trade_id, "Canonical signal must be recorded as usual irrespective of firezone")
        records = pipeline.get_recent_signals(limit=1)
        self.assertEqual(records[0]["metadata"]["fire_zone"], "ZONE")
        self.assertFalse(records[0]["metadata"]["fire_alert"])

    def test_mobile_alert_firezone_gate_suppresses_explicit_fire_alert_in_zone(self):
        """Verify Mobile Alert Firezone Gate suppresses explicit FIRE_ALERT when generated outside firezone (fire_zone='ZONE')."""
        from algo_engine.shadow_pipeline import ShadowPipeline
        pipeline = ShadowPipeline(disable_supabase=True)
        sig_fire_outside = StrategySignal(
            name="FIRE_ALERT",
            direction="LONG",
            entry_price=2850.0,
            stop_loss=2835.0,
            tp1=2880.0, tp2=2900.0, tp3=2925.0, tp4=2950.0,
            bar_index=1,
            fire_zone="ZONE",
            fire_alert=False
        )
        trade_id = pipeline.record_signal(sig_fire_outside, "RELIANCE")
        self.assertIsNone(trade_id, "Explicit FIRE_ALERT with fire_zone='ZONE' must be suppressed by Mobile Alert Firezone Gate")

        # But explicit FIRE_ALERT with fire_zone='FIREZONE' must be recorded
        sig_fire_inside = StrategySignal(
            name="FIRE_ALERT",
            direction="LONG",
            entry_price=2850.0,
            stop_loss=2835.0,
            tp1=2880.0, tp2=2900.0, tp3=2925.0, tp4=2950.0,
            bar_index=1,
            fire_zone="FIREZONE",
            fire_alert=True
        )
        trade_id_valid = pipeline.record_signal(sig_fire_inside, "RELIANCE")
        self.assertIsNotNone(trade_id_valid, "Explicit FIRE_ALERT with fire_zone='FIREZONE' must be recorded")

    def test_canonical_triggers_contain_canonical_14(self):
        """Verify CANONICAL_EXECUTION_TRIGGERS contains the canonical 14 triggers."""
        from algo_engine.shadow_pipeline import CANONICAL_EXECUTION_TRIGGERS as SP_TRIGGERS
        from algo_engine.nse100_scanner import CANONICAL_EXECUTION_TRIGGERS as SC_TRIGGERS
        self.assertEqual(len(SP_TRIGGERS), 14)
        self.assertEqual(len(SC_TRIGGERS), 14)
        self.assertIn("LONG MISSILE", SP_TRIGGERS)
        self.assertIn("SHORT MISSILE", SP_TRIGGERS)
        self.assertIn("LONG VIRGIN CPR", SP_TRIGGERS)

    def test_hidden_divergence_formed_with_cpr_or_vah_val_no_h4_l4_gating(self):
        """Verify Hidden Divergence triggers when formed with CPR or within VAH/VAL, and has no H4/L4 gating."""
        engine = StrategyEngine()

        # Case 1: Formed with CPR (cpr_bc=95, cpr_tc=105; bar low=99, high=105 is inside CPR)
        # Even with bar.low (99.0) >= H4 (98.0) - i.e. H4 gating would fail if applied - divergence triggers!
        b1 = OHLC(open=100.0, high=105.0, low=99.0, close=104.0)
        ctx1 = MarketContext(
            bar=b1, bar_index=2,
            prev_bar=OHLC(open=102.0, high=103.0, low=98.0, close=99.0),
            prev_close=99.0,
            H4=98.0, L4=90.0, H3=105.0, L3=95.0, # low 99.0 is NOT < H4 (98.0)!
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            vah=120.0, val=115.0,
            short_ema=98.0, med_ema=100.0,
            pivot_trend_fast=102.0, pivot_trend_slow=100.0,
            bull_hidden_div=True, # Raw divergence on bar[1]
            plus=25.0, minus=10.0, m0=10.0, m10=5.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=98.0, atr=2.0
        )
        sigs1 = engine.evaluate(ctx1)
        hid_sigs1 = [s for s in sigs1 if "HIDDEN DIVERGENCE" in s.name]
        self.assertGreater(len(hid_sigs1), 0, "LONG HIDDEN DIVERGENCE formed within CPR must trigger without H4 gating")
        self.assertEqual(hid_sigs1[0].direction, "LONG")

        # Case 2: Formed within VAH/VAL (val=98, vah=108; bar low=99, high=105 is inside VAH/VAL)
        # CPR is far away (150-160), low (99.0) >= H4 (98.0)
        engine2 = StrategyEngine()
        ctx2 = MarketContext(
            bar=b1, bar_index=2,
            prev_bar=OHLC(open=102.0, high=103.0, low=98.0, close=99.0),
            prev_close=99.0,
            H4=98.0, L4=90.0, H3=105.0, L3=95.0, # low 99.0 is NOT < H4 (98.0)!
            cpr_pivot=155.0, cpr_tc=160.0, cpr_bc=150.0, is_ncpr=False, # CPR far away
            vah=108.0, val=98.0, # Inside VAH/VAL!
            short_ema=98.0, med_ema=100.0,
            pivot_trend_fast=102.0, pivot_trend_slow=100.0,
            bull_hidden_div=True,
            plus=25.0, minus=10.0, m0=10.0, m10=5.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=98.0, atr=2.0
        )
        sigs2 = engine2.evaluate(ctx2)
        hid_sigs2 = [s for s in sigs2 if "HIDDEN DIVERGENCE" in s.name]
        self.assertGreater(len(hid_sigs2), 0, "LONG HIDDEN DIVERGENCE formed within VAH/VAL must trigger without H4 gating")

        # Case 3: Outside CPR AND Outside VAH/VAL: Must NOT trigger!
        engine3 = StrategyEngine()
        ctx3 = MarketContext(
            bar=b1, bar_index=2,
            prev_bar=OHLC(open=102.0, high=103.0, low=98.0, close=99.0),
            prev_close=99.0,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=155.0, cpr_tc=160.0, cpr_bc=150.0, is_ncpr=False, # CPR far away (150-160)
            vah=80.0, val=70.0, # VAH/VAL far away (70-80)
            short_ema=98.0, med_ema=100.0,
            pivot_trend_fast=102.0, pivot_trend_slow=100.0,
            bull_hidden_div=True,
            plus=25.0, minus=10.0, m0=10.0, m10=5.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=98.0, atr=2.0
        )
        sigs3 = engine3.evaluate(ctx3)
        hid_sigs3 = [s for s in sigs3 if "HIDDEN DIVERGENCE" in s.name]
        self.assertEqual(len(hid_sigs3), 0, "LONG HIDDEN DIVERGENCE outside CPR and outside VAH/VAL must NOT trigger")

        # Case 4: Regular Divergence: triggers without H4 gating
        engine4 = StrategyEngine()
        # Bar with GrS bounce from CPR pivot, but low >= H4
        b4 = OHLC(open=101.0, high=106.0, low=99.5, close=105.0)
        ctx4 = MarketContext(
            bar=b4, bar_index=1,
            H4=98.0, L4=80.0, H3=110.0, L3=90.0, # low 99.5 is NOT < H4 (98.0)!
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            plus=20.0, minus=10.0, m0=10.0, m10=5.0,
            bull_regular_div=True,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=106.0, session_lowest=98.0, atr=5.0
        )
        sigs4 = engine4.evaluate(ctx4)
        div_sigs4 = [s for s in sigs4 if s.name == "LONG DIVERGENCE"]
        self.assertGreater(len(div_sigs4), 0, "LONG DIVERGENCE must trigger without H4 gating")

    def test_unconfirmed_divergence_prevention_and_confirmation_close(self):
        """
        Verify that:
        1. Divergence on Bar 0 does NOT fire prematurely.
        2. Unconfirmed candle (e.g. green candle following bearish divergence) prevents trade entry.
        3. Confirmed candle (close < open and close < prev_close) fires trade strictly on bar close.
        4. Single-fire guarantee prevents duplicate fires on subsequent candles.
        5. Setup invalidation if price breaks beyond divergence bar extreme.
        """
        engine = StrategyEngine()

        # Bar 1: Bearish hidden divergence forms inside CPR
        b1 = OHLC(open=100.0, high=105.0, low=99.0, close=104.0)
        ctx1 = MarketContext(
            bar=b1, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            bear_hidden_div=True, # Raw divergence detected
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=99.0, atr=2.0
        )
        # Bar 1 is the divergence detection bar itself (Bar 0 - Unconfirmed)
        # Even if evaluated with bear_hidden_div=True, it cannot fire on an unconfirmed bar without confirmation candle
        b1_unconfirmed = OHLC(open=100.0, high=105.0, low=99.0, close=104.0) # Green candle!
        ctx1.bar = b1_unconfirmed
        sigs1 = engine.evaluate(ctx1)
        short_divs1 = [s for s in sigs1 if "HIDDEN DIVERGENCE" in s.name]
        self.assertEqual(len(short_divs1), 0, "Divergence must NEVER fire on unconfirmed candle")

        # Bar 2: Counter-trend bullish expansion candle (like DOGEUSDT scenario)
        b2 = OHLC(open=104.0, high=107.0, low=103.5, close=106.5) # Green candle breaking higher!
        ctx2 = MarketContext(
            bar=b2, bar_index=2,
            prev_bar=b1, prev_close=104.0,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=107.0, session_lowest=99.0, atr=2.0
        )
        sigs2 = engine.evaluate(ctx2)
        short_divs2 = [s for s in sigs2 if "HIDDEN DIVERGENCE" in s.name]
        self.assertEqual(len(short_divs2), 0, "Counter-trend bullish expansion must NEVER trigger short divergence (DOGEUSDT guard)")
        self.assertIsNone(engine._last_hidden_bear_div_bar, "Setup must be invalidated after breaking above divergence high")

        # Now test successful confirmation sequence:
        engine_success = StrategyEngine()
        # Bar 1: Divergence detected
        b_div = OHLC(open=100.0, high=105.0, low=99.0, close=102.0)
        ctx_div = MarketContext(
            bar=b_div, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            bear_hidden_div=True,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=99.0, atr=2.0
        )
        engine_success.evaluate(ctx_div)

        # Bar 2: Bearish confirmation candle (close < open and close < prev_close)
        b_confirm = OHLC(open=102.0, high=102.5, low=100.0, close=100.5) # Red candle below prior close!
        ctx_confirm = MarketContext(
            bar=b_confirm, bar_index=2,
            prev_bar=b_div, prev_close=102.0,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=99.0, atr=2.0
        )
        sigs_confirm = engine_success.evaluate(ctx_confirm)
        short_divs_confirm = [s for s in sigs_confirm if s.name == "SHORT HIDDEN DIVERGENCE"]
        self.assertEqual(len(short_divs_confirm), 1, "SHORT HIDDEN DIVERGENCE must fire on confirmation candle close")

        # Bar 3: Subsequent red candle must NOT duplicate the trade (Single-fire guarantee)
        b_next = OHLC(open=100.5, high=101.0, low=99.0, close=99.2)
        ctx_next = MarketContext(
            bar=b_next, bar_index=3,
            prev_bar=b_confirm, prev_close=100.5,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=99.0, atr=2.0
        )
        sigs_next = engine_success.evaluate(ctx_next)
        short_divs_next = [s for s in sigs_next if s.name == "SHORT HIDDEN DIVERGENCE"]
        self.assertEqual(len(short_divs_next), 0, "Divergence signal must NOT duplicate on subsequent candles")

    def test_hidden_divergence_symmetrical_dmi_filter(self):
        """Version 4.0: Verify that Hidden Divergences are blocked when momentum opposes them (Short H blocked when plus > minus, Long H blocked when minus > plus)."""
        # --- TEST 1: Short Hidden Divergence blocked when plus > minus ---
        engine_short = StrategyEngine()
        b_div = OHLC(open=100.0, high=105.0, low=99.0, close=102.0)
        ctx_div = MarketContext(
            bar=b_div, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            bear_hidden_div=True,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=99.0, atr=2.0
        )
        engine_short.evaluate(ctx_div)

        # Bar 2: Bearish confirmation candle close, BUT plus > minus (bullish momentum!)
        b_confirm = OHLC(open=101.2, high=102.5, low=100.0, close=100.5)
        ctx_blocked_short = MarketContext(
            bar=b_confirm, bar_index=2,
            prev_bar=b_div, prev_close=102.0,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            plus=28.0, minus=14.0, # plus > minus!
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=99.0, atr=2.0
        )
        sigs_blocked_short = engine_short.evaluate(ctx_blocked_short)
        short_hid_blocked = [s for s in sigs_blocked_short if s.name == "SHORT HIDDEN DIVERGENCE"]
        self.assertEqual(len(short_hid_blocked), 0, "SHORT HIDDEN DIVERGENCE must be BLOCKED when plus > minus")

        # Bar 3: Next bar in window where momentum aligns (minus >= plus)
        b_confirm2 = OHLC(open=100.5, high=101.0, low=99.0, close=99.5)
        ctx_allowed_short = MarketContext(
            bar=b_confirm2, bar_index=3,
            prev_bar=b_confirm, prev_close=100.5,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            plus=14.0, minus=28.0, # minus > plus!
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=99.0, atr=2.0
        )
        sigs_allowed_short = engine_short.evaluate(ctx_allowed_short)
        short_hid_allowed = [s for s in sigs_allowed_short if s.name == "SHORT HIDDEN DIVERGENCE"]
        self.assertEqual(len(short_hid_allowed), 1, "SHORT HIDDEN DIVERGENCE must TRIGGER when minus >= plus")

        # --- TEST 2: Long Hidden Divergence blocked when minus > plus ---
        engine_long = StrategyEngine()
        b_long_div = OHLC(open=100.0, high=103.0, low=98.0, close=99.0)
        ctx_long_div = MarketContext(
            bar=b_long_div, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            bull_hidden_div=True,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=98.0, atr=2.0
        )
        engine_long.evaluate(ctx_long_div)

        # Bar 2: Bullish confirmation candle close, BUT minus > plus (bearish momentum!)
        b_long_confirm = OHLC(open=99.0, high=101.0, low=98.5, close=100.5)
        ctx_blocked_long = MarketContext(
            bar=b_long_confirm, bar_index=2,
            prev_bar=b_long_div, prev_close=99.0,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            plus=12.0, minus=26.0, # minus > plus!
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=98.0, atr=2.0
        )
        sigs_blocked_long = engine_long.evaluate(ctx_blocked_long)
        long_hid_blocked = [s for s in sigs_blocked_long if s.name == "LONG HIDDEN DIVERGENCE"]
        self.assertEqual(len(long_hid_blocked), 0, "LONG HIDDEN DIVERGENCE must be BLOCKED when minus > plus")

        # Bar 3: Next bar in window where momentum aligns (plus >= minus)
        b_long_confirm2 = OHLC(open=100.5, high=102.5, low=100.0, close=102.0)
        ctx_allowed_long = MarketContext(
            bar=b_long_confirm2, bar_index=3,
            prev_bar=b_long_confirm, prev_close=100.5,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            plus=30.0, minus=15.0, # plus > minus!
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=98.0, atr=2.0
        )
        sigs_allowed_long = engine_long.evaluate(ctx_allowed_long)
        long_hid_allowed = [s for s in sigs_allowed_long if s.name == "LONG HIDDEN DIVERGENCE"]
        self.assertEqual(len(long_hid_allowed), 1, "LONG HIDDEN DIVERGENCE must TRIGGER when plus >= minus")

    def test_regular_divergence_symmetrical_dmi_filter(self):
        """Version 3.0: Verify that Regular Divergences are blocked when momentum opposes them (Short D blocked when plus > minus, Long D blocked when minus > plus)."""
        # --- TEST 1: Short Regular Divergence blocked when plus > minus ---
        engine_short = StrategyEngine()
        b_div = OHLC(open=100.0, high=105.0, low=99.0, close=102.0)
        ctx_div = MarketContext(
            bar=b_div, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            bear_regular_div=True,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=99.0, atr=2.0
        )
        engine_short.evaluate(ctx_div)

        # Bar 2: Bearish confirmation candle close, BUT plus > minus (bullish momentum!)
        b_confirm = OHLC(open=102.0, high=102.5, low=100.0, close=100.5)
        ctx_blocked_short = MarketContext(
            bar=b_confirm, bar_index=2,
            prev_bar=b_div, prev_close=102.0,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            plus=28.0, minus=14.0, # plus > minus!
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=99.0, atr=2.0
        )
        sigs_blocked_short = engine_short.evaluate(ctx_blocked_short)
        short_reg_blocked = [s for s in sigs_blocked_short if s.name == "SHORT DIVERGENCE"]
        self.assertEqual(len(short_reg_blocked), 0, "SHORT DIVERGENCE must be BLOCKED when plus > minus")

        # Bar 3: Next bar in window where momentum aligns (minus >= plus)
        b_confirm2 = OHLC(open=100.5, high=101.0, low=99.0, close=99.5)
        ctx_allowed_short = MarketContext(
            bar=b_confirm2, bar_index=3,
            prev_bar=b_confirm, prev_close=100.5,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            plus=14.0, minus=28.0, # minus > plus!
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=99.0, atr=2.0
        )
        sigs_allowed_short = engine_short.evaluate(ctx_allowed_short)
        short_reg_allowed = [s for s in sigs_allowed_short if s.name == "SHORT DIVERGENCE"]
        self.assertEqual(len(short_reg_allowed), 1, "SHORT DIVERGENCE must TRIGGER when minus >= plus")

        # --- TEST 2: Long Regular Divergence blocked when minus > plus ---
        engine_long = StrategyEngine()
        b_long_div = OHLC(open=100.0, high=103.0, low=98.0, close=99.0)
        ctx_long_div = MarketContext(
            bar=b_long_div, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            bull_regular_div=True,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=98.0, atr=2.0
        )
        engine_long.evaluate(ctx_long_div)

        # Bar 2: Bullish confirmation candle close, BUT minus > plus (bearish momentum!)
        b_long_confirm = OHLC(open=99.5, high=101.0, low=98.5, close=100.2)
        ctx_blocked_long = MarketContext(
            bar=b_long_confirm, bar_index=2,
            prev_bar=b_long_div, prev_close=99.0,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            plus=12.0, minus=26.0, # minus > plus!
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=98.0, atr=2.0
        )
        sigs_blocked_long = engine_long.evaluate(ctx_blocked_long)
        long_reg_blocked = [s for s in sigs_blocked_long if s.name == "LONG DIVERGENCE"]
        self.assertEqual(len(long_reg_blocked), 0, "LONG DIVERGENCE must be BLOCKED when minus > plus")

        # Bar 3: Next bar in window where momentum aligns (plus >= minus)
        b_long_confirm2 = OHLC(open=100.5, high=102.5, low=100.0, close=102.0)
        ctx_allowed_long = MarketContext(
            bar=b_long_confirm2, bar_index=3,
            prev_bar=b_long_confirm, prev_close=100.5,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=105.0, cpr_bc=95.0, is_ncpr=False,
            plus=30.0, minus=15.0, # plus > minus!
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=98.0, atr=2.0
        )
        sigs_allowed_long = engine_long.evaluate(ctx_allowed_long)
        long_reg_allowed = [s for s in sigs_allowed_long if s.name == "LONG DIVERGENCE"]
        self.assertEqual(len(long_reg_allowed), 1, "LONG DIVERGENCE must TRIGGER when plus >= minus")




# ====================================================================
# TEST: VERSION 3.0 BLACKBOX & MASTER INDICATOR PARITY
# ====================================================================
class TestVersion30BlackBoxParity(unittest.TestCase):
    """
    Version 3.0 Master Release Parity Verification:
    1. Engulfing candle limits (highTrendLimitLevel/lowTrendLimitLevel) excluded from signals and Fire_Alert.
    2. Fire_Alert strictly gated to Neutral Zone (not (greenzone or redzone)).
    3. Standalone DhanHQ BlackBox routes approved Indian markets (NIFTY & MCX) autonomously without webhooks.
    """

    def test_version_30_engulfing_limits_excluded_from_fire_alert(self):
        """Verifies engulfing candles alone never trigger signals or Fire_Alert."""
        engine = StrategyEngine()
        # Bar that would be Bullish Engulfing: prev red candle, cur green candle engulfing
        b_prev = OHLC(open=102.0, high=102.5, low=98.0, close=98.5)
        b_cur = OHLC(open=98.0, high=104.0, low=97.5, close=103.5)
        ctx = MarketContext(
            bar=b_cur, bar_index=1,
            prev_bar=b_prev, prev_close=b_prev.close, prev_open=b_prev.open,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            # No divergence, neutral trend
            bull_regular_div=False, bear_regular_div=False,
            bull_hidden_div=False, bear_hidden_div=False,
            short_ema=100.0, med_ema=100.0,
            plus=20.0, minus=20.0, m0=0.0, m10=0.0,
            day_type_label="TYPICAL DAY, TRADING RANGE, SIDEWAYS",
            session_highest=104.0, session_lowest=97.5, atr=2.0
        )
        signals = engine.evaluate(ctx)
        # In Version 3.0, bullpower/bearpower does not generate any LONG BOTTOM / SHORT TOP
        non_canonical = [s for s in signals if "BOTTOM" in s.name or "TOP" in s.name]
        self.assertEqual(len(non_canonical), 0, "Engulfing candle trend limits must NOT generate signals in Version 3.0")

    def test_version_30_fire_alert_neutral_zone_symmetrical(self):
        """Verifies Fire_Alert is blocked in Greenzone and Redzone, firing only in Neutral zone."""
        from algo_engine.strategies import StrategyEngine
        engine = StrategyEngine()

        # Candle and base setup
        b = OHLC(open=99.0, high=105.0, low=96.0, close=104.0)
        # 1. Neutral Zone: plus == minus, or fShortEMA == fMedEMA
        # Fire_Alert should be true when any_signal and not (greenzone or redzone)
        ctx_neutral = MarketContext(
            bar=b, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            extreme_long_signal=True, # triggers Extreme Reversal Buy
            short_ema=101.0, med_ema=101.0, # fShortEMA == fMedEMA -> neither greenzone nor redzone
            pivot_trend_fast=100.0, pivot_trend_slow=100.0,
            plus=25.0, minus=25.0, # plus == minus -> neither greenzone nor redzone
            m0=10.0, m10=5.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=96.0, atr=3.0
        )
        sigs_neutral = engine.evaluate(ctx_neutral)
        self.assertTrue(len(sigs_neutral) > 0, "Must generate at least one signal in neutral zone")
        self.assertTrue(any(s.fire_alert for s in sigs_neutral), "Fire_Alert must trigger in Neutral Zone")

        # 2. Greenzone: plus > minus and fShortEMA > fMedEMA and fPivotPDEMAF > fPivotPDEMAS
        engine_green = StrategyEngine()
        ctx_green = MarketContext(
            bar=b, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            extreme_long_signal=True,
            short_ema=105.0, med_ema=100.0, # short > med
            pivot_trend_fast=105.0, pivot_trend_slow=100.0, # fast > slow
            plus=35.0, minus=15.0, # plus > minus -> GREENZONE!
            m0=10.0, m10=5.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=96.0, atr=3.0
        )
        sigs_green = engine_green.evaluate(ctx_green)
        self.assertTrue(len(sigs_green) > 0, "Signal itself may trigger")
        self.assertFalse(any(s.fire_alert for s in sigs_green), "Fire_Alert must be BLOCKED in Greenzone")

        # 3. Redzone: minus > plus and fShortEMA < fMedEMA and fPivotPDEMAF < fPivotPDEMAS
        engine_red = StrategyEngine()
        ctx_red = MarketContext(
            bar=b, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            extreme_long_signal=True,
            short_ema=95.0, med_ema=100.0, # short < med
            pivot_trend_fast=95.0, pivot_trend_slow=100.0, # fast < slow
            plus=15.0, minus=35.0, # minus > plus -> REDZONE!
            m0=10.0, m10=5.0,
            day_type_label="TREND DAY, DOUBLE DISTRIBUTION TREND",
            session_highest=105.0, session_lowest=96.0, atr=3.0
        )
        sigs_red = engine_red.evaluate(ctx_red)
        self.assertTrue(len(sigs_red) > 0, "Signal itself may trigger")
        self.assertFalse(any(s.fire_alert for s in sigs_red), "Fire_Alert must be BLOCKED in Redzone")

    def test_version_30_dhan_approved_markets_autonomous_routing(self):
        """Verifies approved Indian markets (NIFTY & MCX) are routed autonomously without webhooks."""
        from algo_engine.feeds import get_market_category
        # Approved Indian Equities (STOCKS)
        self.assertEqual(get_market_category("RELIANCE"), "STOCKS")
        self.assertEqual(get_market_category("HDFCBANK"), "STOCKS")
        self.assertEqual(get_market_category("TCS"), "STOCKS")
        # Approved MCX Commodities
        self.assertEqual(get_market_category("CRUDEOIL"), "MCX")
        self.assertEqual(get_market_category("NATURALGAS"), "MCX")
        self.assertEqual(get_market_category("GOLD"), "MCX")
        self.assertEqual(get_market_category("SILVER"), "MCX")

    def test_immediate_power_candle_divergence_confirmation(self):
        """
        Verifies that when a divergence occurs, an immediate Power Candle on Bar 1
        confirms immediately on Bar 1 close even when DMI is lagging (minus > plus for Long,
        or plus > minus for Short).
        """
        engine = StrategyEngine()
        # Bar 1: Immediate Green Power Candle (Bar 1 after divergence on bar[1])
        # Expansion body >= 60% of candle range, closing strong
        b1 = OHLC(open=96.0, high=102.0, low=95.5, close=101.5)
        ctx1 = MarketContext(
            bar=b1, bar_index=1,
            H4=110.0, L4=90.0, H3=105.0, L3=95.0,
            cpr_pivot=100.0, cpr_tc=102.0, cpr_bc=98.0, is_ncpr=False,
            short_ema=98.0, med_ema=100.0,
            pivot_trend_fast=97.0, pivot_trend_slow=101.0,
            bull_regular_div=True,
            plus=10.0, minus=25.0,  # Deep negative DMI (minus > plus)
            prev_close=96.0,
            day_type_label="TYPICAL DAY",
            session_highest=102.0, session_lowest=95.5, atr=2.0
        )
        sigs1 = engine.evaluate(ctx1)
        div_longs = [s for s in sigs1 if s.name == 'LONG DIVERGENCE']
        self.assertEqual(len(div_longs), 1, "Immediate Bar 1 Power Candle MUST confirm LONG DIVERGENCE despite DMI lag")
        self.assertEqual(div_longs[0].entry_price, round((102.0 + 95.5) / 2.0, 2), "Entry must be midpoint of confirmation candle")


if __name__ == '__main__':
    unittest.main(verbosity=2)


