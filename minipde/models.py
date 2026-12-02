"""Modelos en SI. La temperatura se expresa en grados Celsius."""
from dataclasses import dataclass
from typing import Callable
import numpy as np


@dataclass(frozen=True)
class Bar:
    length: float
    k: Callable
    q: Callable
    left: float
    h: float
    ambient: float


def manufactured():
    return Bar(1., lambda x: 2+x,
               lambda x: 10+10*x+6*x**2+(2+x)*(10+12*x),
               60., 6., 30.)


def exact(x):
    return 60-10*x-5*x**2-2*x**3


def physical():
    return Bar(.1, lambda x: 10*(1+x/.1), lambda x: np.full_like(x, 40000.),
               60., 50., 25.)


def physical_exact(x):
    # F(x)=F0+q*x. Las integrales son de 1/k y de x/k desde 0 hasta x.
    bar = physical()
    q = 40000.
    def integrals(z):
        i0 = .01*np.log1p(z/.1)
        return i0, .01*z-.1*i0
    i0, i1 = integrals(bar.length)
    f0 = (bar.h*(bar.left-bar.ambient-q*i1)-q*bar.length)/(1+bar.h*i0)
    i0, i1 = integrals(x)
    return bar.left-f0*i0-q*i1
