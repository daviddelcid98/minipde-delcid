import numpy as np
import unittest
from minipde.models import Bar, manufactured, exact
from minipde.operators import assemble
from minipde.solvers import dense, thomas


class TestBar(unittest.TestCase):
    def test_assembly(self):
        m = Bar(1., lambda x: 2+0*x, lambda x: 6+0*x, 9., 3., 2.)
        lo, d, hi, b = assemble(np.linspace(0, 1, 3), m)
        np.testing.assert_allclose(dense(lo,d,hi), [[1,0,0],[-4,8,-4],[0,-4,7]])
        np.testing.assert_allclose(b, [9,3,7.5])


    def test_robin_and_dirichlet(self):
        # u=5-2x, k=3, flujo=6; en x=1, 2*(3-0)=6.
        m = Bar(1., lambda x: 3+0*x, lambda x: 0*x, 5., 2., 0.)
        x = np.linspace(0, 1, 17)
        u = thomas(*assemble(x,m))
        np.testing.assert_allclose(u, 5-2*x, atol=1e-12, rtol=0)


    def test_reference_order(self):
        errors = []
        for n in (21,41,81):
            x = np.linspace(0,1,n)
            u = thomas(*assemble(x,manufactured()))
            errors.append(np.max(np.abs(u-exact(x))))
        assert np.all((np.log2(np.array(errors[:-1])/errors[1:]) > 1.95))
        assert errors[-1] < .001


    def test_mesh_validation(self):
        with self.assertRaises(ValueError):
            assemble(np.array([0., .4, 1.]), manufactured())
