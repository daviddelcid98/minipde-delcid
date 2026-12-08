# MiniPDE · Difusión estacionaria

Entrega individual del 6 de diciembre de 2026. Esta versión de apoyo contiene código e informe generados con ChatGPT/Codex. Revisa los cálculos, ejecuta las pruebas y declara tu revisión real.

## Ejecutar en Windows
Instala Python 3.12 y Git. Extrae todo el ZIP, incluida la carpeta oculta .git, y abre una terminal en la carpeta MiniPDE (donde está este README). En PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m pytest -q
.\.venv\Scripts\python examples/activity1_diffusion.py
```

En Linux/macOS usa python3 -m venv .venv y sustituye el ejecutable de Windows por .venv/bin/python. Las cuatro pruebas deben pasar. El ejemplo ejecuta ambos casos y genera tres PNG en figures/ y tres CSV en results/. Los números en notación científica usan punto decimal. El redondeo de residuos depende del entorno.

## Estudiar y revisar
1. Lee minipde/models.py. Diferencia el polinomio exacto, obtén q y verifica Robin a mano.
2. Sigue assemble en minipde/operators.py con tres nodos. El primer test muestra la matriz completa que debes obtener.
3. En minipde/solvers.py sigue una eliminación y la sustitución de atrás hacia delante. El ejemplo compara con NumPy.
4. Abre results/manufacturado.csv. Divide dos errores consecutivos y aplica log2. Abre el PNG de convergencia y explica su pendiente.
5. En results/fisico.csv verifica FL − F0 = 4000 W/m². Localiza el máximo de temperatura en perfil_fisico.csv.

## Publicar la actividad
Desde la carpeta extraída MiniPDE, comprueba que git rev-parse --short HEAD coincide con la portada. Para publicar el código y la etiqueta en el GitHub personal sin sustituir main, ejecuta:
```powershell
git push origin HEAD:refs/heads/actividad/difusion-estacionaria
git push origin actividad1-v1.0
```
Si el servidor rechaza una rama o etiqueta existente, revisa el conflicto antes de continuar. Comprueba que el profesor tenga acceso. Para incluir tu revisión real, ejecuta el generador de PDF con --revision seguido de tus comprobaciones entre comillas. Entrega el PDF y la URL del repositorio en el campus.
