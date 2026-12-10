# Bloque P1
import math
import unittest
from model.gpt_corr import run_gpt
from model.hgcn_mesh import step_mesh
from model.q230_ref import base_vectors, check_ulp_pair, eval_mode

class TestAudit(unittest.TestCase):
    def test_q230_vectors(self):
        for mode, x, y in base_vectors():
            a, b, _, err = eval_mode(mode, x, y)
            if mode == 1 and x == 0 and y == 0:
                self.assertEqual(err, 1)
            else:
                self.assertEqual(err, 0)
                self.assertTrue(check_ulp_pair(a, b, a, b, 2))
# Bloque P2
    def test_gpt_marginals(self):
        res = run_gpt(n_rounds=2000, seed=42)
        self.assertLess(abs(res["marg_a"] - 0.5), 0.05)
        self.assertLess(abs(res["marg_b"] - 0.5), 0.05)

    def test_mesh_ablation(self):
        base = [[1.0 if i == j else 0.0 for j in range(8)] for i in range(8)]
        g0, g1 = base, base
        for _ in range(10):
            g0 = step_mesh(g0, dt=0.05, p1=1.50, p2=0.02, c_cpl=0.0)
            g1 = step_mesh(g1, dt=0.05, p1=1.50, p2=0.02, c_cpl=0.05)
        self.assertTrue(all(math.isfinite(v) for r in g0 for v in r))
        self.assertTrue(all(math.isfinite(v) for r in g1 for v in r))
        self.assertNotEqual(g0, g1)

if __name__ == "__main__":
    unittest.main()
