import unittest
import numpy as np
from goal3.calibration import group_threshold, report, top_set
from goal3.dataset import check_prob


class ProtocolTests(unittest.TestCase):
    def test_correlated_rows_count_once(self):
        scores = np.array([[0.2,0.8],[0.7,0.3],[0.1,0.9]])
        q, rank, maxima = group_threshold(scores,[0,0,0],["a","a","b"],0.4)
        self.assertEqual((q,rank,len(maxima)),(0.7,2,2))

    def test_sparse_calibration_keeps_all(self):
        q, _, _ = group_threshold(np.array([[0.2,0.8]]),[0],["a"],0.05)
        self.assertTrue(np.isinf(q))

    def test_ties_and_refusal(self):
        p = np.array([[0.5,0.5,0,0,0]])
        self.assertTrue(top_set(p,1)[0,0])
        self.assertIsNone(report(top_set(p,2),np.array([0]),["a"])["accepted_error"])

    def test_future_probability_contract(self):
        with self.assertRaises(ValueError):
            check_prob(np.array([[0.9,0.4,0,0,0]]))
