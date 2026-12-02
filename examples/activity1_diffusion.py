"""Ejecutar desde cualquier directorio con Python."""
import csv
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from minipde.models import manufactured, physical, exact, physical_exact
from minipde.operators import assemble, diagnostics
from minipde.solvers import dense, thomas


def study(name, model, reference):
    rows = []
    fig, ax = plt.subplots(figsize=(6.8, 3.3), layout="constrained")
    fine = np.linspace(0, model.length, 401)
    ax.plot(fine, reference(fine), color="#164660", label="Referencia analítica")
    for n in (21,41,81,161,321):
        x = np.linspace(0, model.length, n)
        dx = x[1]-x[0]
        lo, d, hi, b = assemble(x, model)
        a = dense(lo,d,hi)
        u = thomas(lo,d,hi,b)
        delta = np.max(np.abs(np.linalg.solve(a,b)-u))
        e = np.abs(u-reference(x))
        einf = e.max()
        e2 = np.sqrt(dx*((e[0]**2+e[-1]**2)/2+e[1:-1]@e[1:-1]))
        p, p2 = (np.log2(rows[-1][2]/einf), np.log2(rows[-1][3]/e2)) if rows else ('','')
        f0, fl, source, balance = diagnostics(x,model,u)
        rows.append([n,dx,einf,e2,p,p2,np.linalg.norm(a@u-b,np.inf),balance,delta,f0,fl,source])
        if n == 21:
            ax.scatter(x,u,facecolors="white",edgecolors="#b04b1c",label="Thomas · 21 nodos",zorder=3)
    ax.set(xlabel="Posición x (m)", ylabel="Temperatura (°C)")
    ax.legend()
    fig.savefig(ROOT/"figures"/f"{name}.png", dpi=170)
    plt.close(fig)
    with (ROOT/"results"/f"{name}.csv").open("w",newline="") as f:
        w = csv.writer(f)
        w.writerow("N dx Linf L2 p_inf p_2 residual_inf balance diferencia_solvers F0 FL integral_q".split())
        w.writerows(rows)
    if name == "fisico":
        np.savetxt(ROOT/"results"/"perfil_fisico.csv",np.c_[x,u,reference(x)],delimiter=",",
                   header="x_m,T_numerica_C,T_analitica_C",comments="")
    return np.array([r[:4] for r in rows])


def main():
    for folder in ("figures","results"):
        (ROOT/folder).mkdir(exist_ok=True)
    data = study("manufacturado",manufactured(),exact)
    study("fisico",physical(),physical_exact)
    dx, einf, e2 = data[:,1:].T
    fig, ax = plt.subplots(figsize=(6.8,3.3),layout="constrained")
    # Longitud del caso verificado = 1 m. Normalizar L2 permite compartir unidades.
    ax.loglog(dx,einf,"o-",label="Error máximo")
    ax.loglog(dx,e2/np.sqrt(manufactured().length),"s-",label="Error L2 / √L")
    ax.loglog(dx,2*einf[0]*(dx/dx[0])**2,"k--",label="Pendiente 2")
    ax.set(xlabel="Paso de malla Δx (m)",ylabel="Error (°C)")
    ax.legend()
    ax.grid(which="both",alpha=.2)
    fig.savefig(ROOT/"figures"/"convergencia.png",dpi=170)
    plt.close(fig)
    print("Figuras y tablas generadas en", ROOT)


if __name__ == "__main__":
    main()
