# MiniPDE · Difusión estacionaria

Entrega individual del 6 de diciembre de 2026. Esta versión de apoyo contiene código e informe generados con ChatGPT/Codex. Revisa los cálculos, ejecuta las pruebas y declara tu revisión real.

## Ejecutar en Windows
Instala Python 3.12 y Git. Extrae todo el ZIP, incluida la carpeta oculta .git, y abre una terminal en la carpeta MiniPDE (donde está este README). En PowerShell:

```powershell
py -3.12 -m venv .venv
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

## Personalizar y entregar
En la web de tu proveedor Git crea un repositorio vacío y da permiso de lectura al profesor. Copia su URL (sin credenciales). La etiqueta actividad1-v1.0 ya existe en el repositorio local. Si mantienes el mismo código:
```
git remote add origin URL_DEL_REPOSITORIO
git push -u origin main
git push origin actividad1-v1.0
git rev-parse --short actividad1-v1.0
```
Genera el PDF final desde la carpeta MiniPDE después de generar los resultados. Sustituye los tres textos entre comillas:
```powershell
.\.venv\Scripts\python reports/generar.py --nombre "Tu nombre y apellidos" --url "URL real del repositorio" --revision "Comprobaciones que realizaste y cambios concretos, o motivo de conservar el método."
```
El archivo resultante es reports/actividad1.pdf. Se genera a partir del commit actual y lee las tablas locales. Comprueba que el hash impreso coincida con la etiqueta. El PDF se distribuye aparte para poder incluir el hash del código que lo genera. Puedes adjuntarlo además a la publicación de la etiqueta en tu proveedor.

Si modificas el código antes de publicar, vuelve a generar resultados y ejecutar tests, registra un commit con tu identidad Git, mueve la etiqueta local con git tag -f actividad1-v1.0 HEAD y regenera el PDF. Publica solo la versión que efectivamente revisaste. Entrega el PDF y la URL en el campus.
