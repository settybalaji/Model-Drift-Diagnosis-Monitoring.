"""Example tests for monitor.py. Run with:  pytest -q

These two tests describe behaviour the mill needs. Both fail on the contractor's version.
Make them pass, then add your own tests (see the task README for the list of behaviours).
"""
import numpy as np

from monitor import psi


def test_same_distribution_with_a_few_blanks_gives_small_psi():
    rng = np.random.default_rng(1)
    reference = rng.lognormal(-1.2, 0.2, 3000)
    current = rng.lognormal(-1.2, 0.2, 500)
    current[::50] = np.nan          # lost packets arrive as blank values
    value = psi(reference, current)
    assert np.isfinite(value)
    assert value < 0.10


def test_doubled_amplitude_is_a_finite_alert():
    rng = np.random.default_rng(2)
    reference = rng.lognormal(-1.2, 0.2, 3000)
    current = 2 * rng.lognormal(-1.2, 0.2, 500)
    value = psi(reference, current)
    assert np.isfinite(value)
    assert value > 0.25
