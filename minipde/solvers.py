import numpy as np


def dense(lower, diag, upper):
    return np.diag(lower, -1)+np.diag(diag)+np.diag(upper, 1)


def thomas(lower, diag, upper, rhs):
    """Eliminación hacia delante y sustitución hacia atrás."""
    pivots = diag.copy()
    u = rhs.copy()
    for i in range(1, len(u)):
        factor = lower[i-1]/pivots[i-1]
        pivots[i] -= factor*upper[i-1]
        u[i] -= factor*u[i-1]
    u[-1] /= pivots[-1]
    for i in range(len(u)-2, -1, -1):
        u[i] = (u[i]-upper[i]*u[i+1])/pivots[i]
    return u
