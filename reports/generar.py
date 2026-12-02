"""Informe reproducible. Ejecutar después del ejemplo numérico."""
import argparse
import csv
import subprocess
from pathlib import Path
from xml.sax.saxutils import escape
import matplotlib
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph

root = Path(__file__).resolve().parents[1]
args = argparse.ArgumentParser()
args.add_argument("--nombre", default="Identificación pendiente del estudiante")
args.add_argument("--url", default="Pendiente de publicación por el estudiante")
args.add_argument("--revision", default="Revisión personal pendiente. Registrar aquí las comprobaciones realizadas y los cambios propios antes de entregar.")
opt = args.parse_args()
commit = subprocess.check_output(["git","rev-parse","--short","HEAD"],cwd=root,text=True).strip()
for key, file in [("regular","DejaVuSans.ttf"),("bold","DejaVuSans-Bold.ttf")]:
    pdfmetrics.registerFont(TTFont(key,str(Path(matplotlib.get_data_path())/"fonts/ttf"/file)))
c = Canvas(str(root/"reports/actividad1.pdf"),pagesize=(595,842))
c.setTitle("Difusión estacionaria con conductividad variable")
y = 0


def top(section,title):
    global y
    c.setFillColor(HexColor("#165a68"))
    c.rect(0,831,595,11,fill=1,stroke=0)
    c.setFont("bold",10)
    c.drawString(46,787,section.upper())
    c.setFont("bold",22)
    c.drawString(46,750,title)
    y=720


def para(s,size=10.5):
    global y
    p=Paragraph(escape(s),ParagraphStyle("body",fontName="regular",fontSize=size,leading=size*1.55,textColor=HexColor("#203642")))
    _,h=p.wrap(503,800)
    y-=h
    p.drawOn(c,46,y)
    y-=11


def sub(s):
    global y
    c.setFillColor(HexColor("#165a68"))
    c.setFont("bold",13)
    c.drawString(46,y-14,s)
    y-=27


def fig(name,height=212):
    global y
    c.drawImage(str(root/"figures"/(name+".png")),46,y-height,width=503,height=height,preserveAspectRatio=True)
    y-=height+8


def end(n):
    assert y>41, (n,y)
    c.setFillColor(HexColor("#476476"))
    c.setFont("regular",8)
    c.drawString(46,28,"MiniPDE   /   Métodos Numéricos en Ecuaciones Diferenciales")
    c.drawRightString(549,28,n)
    c.showPage()


def rows(name):
    with (root/"results"/(name+".csv")).open() as f:
        return list(csv.DictReader(f))


def table(data):
    global y
    cols=[46,83,149,228,309,369,459]
    for i,row in enumerate(data):
        c.setFillColor(HexColor("#165a68" if i==0 else "#283e48"))
        c.setFont("bold" if i==0 else "regular",8.4)
        for pos,v in zip(cols,row):
            c.drawString(pos,y-12,v)
        y-=21
    y-=6


top("Proyecto transversal MiniPDE  /  Actividad 1","Difusión estacionaria")
sub("Conducción unidimensional con conductividad variable")
para("Curso 2026–2027  ·  Informe técnico  ·  Entrega del 6 de diciembre de 2026")
sub("Identificación")
para(opt.nombre)
para("Repositorio: "+opt.url)
para("Versión del código: "+commit+"   /   Etiqueta: actividad1-v1.0")
sub("Contenido")
for s in ["1   Modelo físico y resumen","2   Derivación del esquema conservativo","3   Implementación y pruebas","4   Solución manufacturada","5   Estudio de convergencia","6   Caso físico e interpretación","7   Conclusiones, alcance y declaración de IA"]:
    para(s)
end("Portada")
top("01   /   Formulación","Modelo físico y resumen")
sub("Resumen")
para("Se estudia la conducción estacionaria de calor en una barra con conductividad variable, generación interna y dos condiciones de contorno diferentes. El extremo izquierdo se mantiene a temperatura fija y el derecho intercambia calor con el ambiente por convección. Se aproxima el flujo entre nodos mediante diferencias centradas y se integra el balance sobre el medio volumen situado junto a la frontera convectiva. El sistema tridiagonal se resuelve con el algoritmo de Thomas y se contrasta con una resolución independiente mediante NumPy. Para verificar la implementación se prescribe un perfil polinómico, se deduce su fuente y se comparan errores sobre cinco mallas uniformes. Los errores máximo y cuadrático disminuyen aproximadamente por un factor de cuatro al dividir el paso por dos. En un segundo caso, una barra con generación uniforme alcanza su temperatura máxima en el interior y disipa calor por ambos extremos. El estudio distingue la precisión espacial, el cumplimiento del sistema algebraico y la conservación global de energía.")
sub("Dominio, variables y unidades")
para("En 0 < x < L, sea u(x) la temperatura en °C y F(x) = −k(x)u′(x) el flujo positivo hacia la derecha. El balance por unidad de área es F′ = q. La frontera izquierda prescribe u(0) = u₀ y la derecha F(L) = H[u(L) − u∞]. Se usa H para el coeficiente convectivo y Δx para el paso de malla.")
para("k se expresa en W/(m·K), q en W/m³ y H en W/(m²·K). El producto k u′ tiene unidades de W/m² y su derivada tiene las mismas unidades que q. Las diferencias de temperaturas en °C y K tienen igual valor numérico.")
sub("Supuestos")
para("Régimen permanente, sección constante, un único gradiente axial y superficie lateral aislada. Se prescriben k y q como funciones de posición. No se consideran radiación, variación temporal ni resistencia de contacto.")
end("1 / 7")
top("02   /   Método","Derivación del esquema conservativo")
para("Con N nodos, xᵢ = i Δx y Δx = L/(N−1), i va de 0 a N−1. La ecuación integrada entre dos caras exige que la diferencia de flujos iguale la generación del segmento.")
sub("Caras y nodos interiores")
para("Definimos gᵢ = (kᵢ + kᵢ₊₁)/(2 Δx) y Fᵢ₊½ = −gᵢ(uᵢ₊₁ − uᵢ). La media aritmética aproxima k en la cara con error O(Δx²) para k suave. En ambos casos estudiados es exacta porque k es lineal.")
para("Al sustituir los flujos en Fᵢ₊½ − Fᵢ₋½ = qᵢ Δx se obtiene la fila tridiagonal")
para("−gᵢ₋₁ uᵢ₋₁ + (gᵢ₋₁ + gᵢ)uᵢ − gᵢ uᵢ₊₁ = qᵢ Δx.")
sub("Ambas fronteras")
para("En la primera fila se usa directamente u₀ = temperatura prescrita. En la última, j = N−1, el segmento tiene longitud Δx/2. Por tanto F(L) − Fⱼ₋½ ≈ qⱼ Δx/2. Al sustituir Robin resulta")
para("−gⱼ₋₁ uⱼ₋₁ + (gⱼ₋₁ + H)uⱼ = H u∞ + qⱼ Δx/2.")
para("El flujo que entra por la izquierda se recupera con F(0) ≈ F½ − q₀ Δx/2. En ambos extremos se conserva la orientación positiva hacia x creciente. Un F(0) negativo representa calor saliente por la izquierda.")
sub("Error principal y orden formal")
para("En el punto medio, la diferencia entre nodos aproxima u′ con término principal Δx²u‴/24. La media de k añade Δx²k″/8. El error de flujo es −Δx²(ku‴/24 + k″u′/8) más términos superiores. Al restar caras y dividir por Δx se conserva el orden dos para campos suaves. La cuadratura del medio segmento derecho tiene error integrado O(Δx²), pues ∫q dx = qⱼ Δx/2 − q′ⱼ Δx²/8 + O(Δx³). La ecuación de frontera aproxima así el flujo a segundo orden. El refinamiento comprueba el orden global en u.")
end("2 / 7")
top("03   /   Implementación","Resolución y pruebas automatizadas")
sub("De los datos al sistema")
para("models.py define la longitud, las funciones k y q y las tres temperaturas o coeficientes de frontera. operators.py valida una malla uniforme creciente, extremos correctos, dimensiones compatibles, valores finitos, conductividad positiva y H ≥ 0. Devuelve tres diagonales y el vector independiente. Cambiar de caso consiste en suministrar nuevos datos al mismo ensamblador.")
sub("Dos métodos de resolución")
para("El algoritmo de Thomas elimina la diagonal inferior fila a fila. Con multiplicador m = aᵢ/dᵢ₋₁ actualiza dᵢ ← dᵢ − m cᵢ₋₁ y bᵢ ← bᵢ − m bᵢ₋₁. Resuelve el último nodo y recupera los demás por sustitución hacia atrás. La conectividad con una frontera fija y los coeficientes de cara positivos garantizan un problema difusivo no singular. El algoritmo emplea memoria y trabajo proporcionales a N.")
para("La segunda ruta reconstruye la matriz densa y usa numpy.linalg.solve. Sirve como control de la implementación de Thomas. Ambos métodos comparten el ensamblaje, por lo que se necesitan pruebas independientes que detecten una ecuación mal construida.")
sub("Cuatro pruebas y el fallo que detectarían")
para("1. Ensamblaje. Con N = 3, L = 1, k = 2, q = 6, H = 3, u₀ = 9 y u∞ = 2, las filas son (1,0,0), (−4,8,−4) y (0,−4,7). El vector es (9,3,7.5). Esta prueba detecta signos o factores de media celda incorrectos.")
para("2. Fronteras. El perfil u = 5−2x, con k = 3, q = 0, H = 2 y u∞ = 0, tiene flujo constante 6. Se comparan todos los nodos con la recta dentro de 10⁻¹² °C.")
para("3. Referencia. Se exige orden mayor de 1.95 en dos refinamientos y error máximo inferior a 0.001 °C con 81 nodos.")
para("4. Validación. La malla (0, 0.4, 1) debe rechazarse porque el operador implementado requiere paso uniforme.")
end("3 / 7")
top("04   /   Verificación","Construcción de una referencia exacta")
para("Se elige L = 1 m, k(x) = 2+x y u*(x) = 60−10x−5x²−2x³. En las fórmulas numéricas se introduce x en metros y los coeficientes incluyen las unidades necesarias. La temperatura izquierda es 60 °C. Un polinomio cúbico evita que el gradiente centrado reproduzca exactamente toda la solución.")
para("Al derivar se obtiene u*′ = −10−10x−6x² y u*″ = −10−12x. La regla del producto da q = −k′u*′ − ku*″ = 30+44x+18x² W/m³. En x = 1, u* = 43 °C, u*′ = −26 K/m y k = 3 W/(m·K). El flujo es 78 W/m². Al elegir H = 6 W/(m²·K), la condición Robin exige u∞ = 43−78/6 = 30 °C.")
fig("manufacturado")
para("Figura 1. La curva es la referencia continua y los círculos son los 21 nodos de la malla gruesa. El flujo pasa de 20 a 78 W/m² a lo largo de la barra. La diferencia coincide con la integral exacta de la fuente, 58 W/m².")
sub("Tres preguntas distintas")
para("El error eᵢ = uᵢ − u*(xᵢ) mide precisión espacial. El residuo r = Au−b mide cuánto satisface el vector las filas ensambladas. El defecto B = F(L)−F(0)−Q mide el cierre energético, con Q calculada por trapecios. El balance discreto usa los mismos medios volúmenes que el operador. Para verificar también el flujo físico se pueden contrastar sus valores con 20 y 78 W/m².")
end("4 / 7")
top("05   /   Refinamiento","¿A qué velocidad disminuye el error?")
para("Se duplican los intervalos en cada paso. E∞ = máx |eᵢ| y E₂ = [Δx Σ wᵢ eᵢ²]½, con peso ½ en los extremos y 1 en el interior. E∞ se expresa en °C y E₂ en °C·m½. El orden entre dos mallas es p = log₂(Egruesa/Efina).")
data=rows("manufacturado")
tab=[["N","Δx (m)","E∞","E₂","p∞","‖r‖∞","|B|"]]
for r in data:
    tab.append([r["N"],f'{float(r["dx"]):.5f}',*[f'{float(r[k]):.3e}' for k in ("Linf","L2")],f'{float(r["p_inf"]):.4f}' if r["p_inf"] else "—",*[f'{abs(float(r[k])):.2e}' for k in ("residual_inf","balance")]])
table(tab)
fig("convergencia",196)
para("Figura 2. Las dos normas siguen la pendiente dos en los cuatro refinamientos. Para L = 1 m los valores numéricos de E₂/√L coinciden con los tabulados. Entre 21 y 41 nodos, E∞ cae de 0.003081 a 0.0007702 °C. El cociente de aproximadamente cuatro corresponde a p ≈ 2.")
para("La norma del residuo es el máximo numérico sobre filas con distinta escala: la fila fija está en °C y las filas de balance en W/m². En esta ejecución la primera fila de Thomas se cumple exactamente. B se expresa en W/m². El pequeño aumento de ambos diagnósticos al refinar es compatible con redondeo y cancelación al restar temperaturas cercanas. La discrepancia máxima entre Thomas y NumPy en este caso fue inferior a 2 × 10⁻¹¹ °C.")
end("5 / 7")
top("06   /   Aplicación","Barra con generación interna")
para("Se modela una barra idealizada de 0.10 m con generación uniforme q = 40 000 W/m³, k(x) = 10(1+x/0.10) W/(m·K), base a 60 °C y extremo expuesto a aire a 25 °C con H = 50 W/(m²·K). La conductividad crece de 10 a 20 W/(m·K). Los parámetros son ilustrativos.")
fig("fisico",182)
para("Figura 3. El máximo interior se alcanza cerca de x = 0.0531 m, con 64.855 °C. La fuente eleva parte de la barra por encima de la base. El gradiente cambia de signo en el máximo y allí el flujo se anula. En el extremo convectivo u(L) ≈ 62.467 °C.")
sub("Referencia independiente y balance")
para("Integrar F′ = q da F(x) = F₀ + qx. Definiendo I₀(x) = ∫₀ˣ 1/k(s) ds e I₁(x) = ∫₀ˣ s/k(s) ds, se obtiene u(x) = 60 − F₀I₀(x) − qI₁(x). Para esta k: I₀ = 0.01 ln(1+x/0.10) e I₁ = 0.01x − 0.10I₀. Robin fija F₀ = [H(60−25−qI₁(L))−qL]/[1+HI₀(L)].")
para("En la malla de 321 nodos salen 2126.662 W/m² por la base y 1873.338 W/m² por convección. Su suma reproduce qL = 4000 W/m². La base extrae aproximadamente el 53.2 % del calor generado. El máximo aparece donde F₀ + qx = 0, en acuerdo con la curva numérica.")
para("Para N = 21, 41, 81, 161 y 321, E∞ vale 3.553×10⁻³, 8.885×10⁻⁴, 2.222×10⁻⁴, 5.554×10⁻⁵ y 1.388×10⁻⁵ °C. El último orden observado es 2.0000. Los datos completos se generan en results/fisico.csv.")
end("6 / 7")
top("07   /   Cierre","Conclusiones y revisión")
sub("Qué respaldan los cálculos")
para("Los dos experimentos recuperan el orden dos esperado para k suave. La concordancia de Thomas y NumPy verifica la resolución lineal. La comparación con perfiles exactos comprueba conjuntamente las caras, la fuente y la frontera Robin. En el caso físico, el cambio de signo de F y el reparto de calor por ambos extremos explican la forma del perfil.")
sub("Alcance y mejoras")
para("El modelo prescribe la generación, la conductividad axial y un coeficiente convectivo uniforme. La verificación analítica evalúa la implementación. Para validar una barra real se necesitarían mediciones de temperaturas, conductividad y condiciones del aire. Si k presenta saltos, convendría alinear las interfaces de material con la malla y calcular la conductancia por resistencias en serie. Para estudiar pérdidas laterales habría que añadir su contribución al balance axial.")
sub("Declaración de uso de inteligencia artificial")
para("Se utilizó ChatGPT (Codex) para proponer ambos casos, derivar las ecuaciones, escribir el programa y las pruebas, generar las figuras y redactar el informe. La ejecución automatizada verifica los sistemas de prueba, contrasta Thomas con NumPy y compara con dos soluciones analíticas. La elección del caso y esta redacción proceden de la herramienta.")
para("Revisión del estudiante: "+opt.revision)
sub("Referencias y materiales reproducibles")
para("Enunciado de la Actividad 1, Difusión estacionaria con conductividad variable, Métodos Numéricos en Ecuaciones Diferenciales, curso 2026–2027, apartados 2–8.")
para("Repositorio adjunto. Las derivaciones están en las páginas 2, 4 y 6. El script examples/activity1_diffusion.py produce las tablas y figuras. Las pruebas están en tests/test_bar.py. El README explica cómo regenerar los resultados y el informe a partir del código etiquetado.")
end("7 / 7")
c.save()
