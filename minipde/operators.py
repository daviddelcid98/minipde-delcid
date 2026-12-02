import numpy as np


def assemble(x, model):
    """Ecuaciones por unidad de área. Cada fila libre expresa un flujo."""
    x = np.asarray(x, dtype=float)
    if x.ndim != 1 or x.size < 3 or not np.all(np.isfinite(x)):
        raise ValueError("Se requieren al menos tres nodos finitos")
    dx = x[1]-x[0]
    if dx <= 0 or not np.allclose(np.diff(x), dx, rtol=1e-10, atol=0):
        raise ValueError("Se requiere malla uniforme creciente")
    if not np.all(np.isfinite([model.length, model.h, model.left, model.ambient])):
        raise ValueError("Parámetros no finitos")
    if x[0] != 0 or not np.isclose(x[-1], model.length, atol=0) or model.h < 0:
        raise ValueError("Dominio o convección inadmisibles")
    k, q = np.asarray(model.k(x)), np.asarray(model.q(x))
    if k.shape != x.shape or q.shape != x.shape or not np.all(np.isfinite(k+q)) or np.any(k <= 0):
        raise ValueError("Se requiere un valor finito por nodo y k positiva")
    g = (k[:-1]+k[1:])/(2*dx)
    diag = np.r_[1., g[:-1]+g[1:], g[-1]+model.h]
    upper = np.r_[0., -g[1:]]
    rhs = q*dx
    rhs[0] = model.left
    rhs[-1] = .5*dx*q[-1]+model.h*model.ambient
    return -g, diag, upper, rhs


def diagnostics(x, model, u):
    dx = x[1]-x[0]
    k, q = model.k(x), model.q(x)
    left_flux = -.5*(k[0]+k[1])*(u[1]-u[0])/dx-.5*dx*q[0]
    right_flux = model.h*(u[-1]-model.ambient)
    integral = dx*(.5*(q[0]+q[-1])+q[1:-1].sum())
    return left_flux, right_flux, integral, right_flux-left_flux-integral
