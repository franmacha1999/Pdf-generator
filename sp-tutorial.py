import jinja2
from datetime import datetime
import os
from weasyprint import HTML, CSS
import sys

# ----------------------------
# 🔹 1. Entrada de datos por consola
# ----------------------------
client_name = input("Ingrese nombre del cliente: ")

# Pedimos productos y subtotales dinámicos
items = []
for i in range(3):
    descripcion = input(f"Ingrese producto {i+1}: ")
    try:
        subtotal = float(input(f"Ingrese precio de {descripcion}: "))
    except ValueError:
        subtotal = 0.0
    items.append({"descripcion": descripcion, "subtotal": subtotal})

# ----------------------------
# 🔹 2. Fechas
# ----------------------------
today_date = datetime.today().strftime("%d %b, %Y")
month = datetime.today().strftime("%B")

# ----------------------------
# 🔹 3. Contexto para Jinja2
# ----------------------------
context = {
    "client_name": client_name,
    "items": items,
    "total": sum(i["subtotal"] for i in items),
    "today_date": today_date,
    "month": month
}

# ----------------------------
# 🔹 4. Cargar plantilla
# ----------------------------
template_loader = jinja2.FileSystemLoader("./")
template_env = jinja2.Environment(loader=template_loader)

html_template = "plantilla.html"
template = template_env.get_template(html_template)

output_text = template.render(context)

# ----------------------------
# 🔹 5. Generar PDF
# ----------------------------
desktop_path = os.path.join(
    os.path.expanduser("~"),
    r"C:\Users\franm\OneDrive\Escritorio\pdf_generados"
)
os.makedirs(desktop_path, exist_ok=True)

output_pdf = os.path.join(desktop_path, f"recibo_{client_name}_{today_date}.pdf")

css_path = os.path.join(os.getcwd(), "estilo.css")

# --- NUEVO MÉTODO PARA SUPRIMIR WARNINGS ---
# Usamos un contexto de redirección
with open(os.devnull, "w") as f:
    old_stderr = sys.stderr
    sys.stderr = f
    try:
        HTML(string=output_text).write_pdf(output_pdf, stylesheets=[CSS(filename=css_path)])
    finally:
        sys.stderr = old_stderr
# ----------------------------------------

# ----------------------------
# 🔹 6. Abrir PDF
# ----------------------------
try:
    os.startfile(output_pdf)
except Exception:
    print("Abrí el PDF manualmente:", output_pdf)

print("✅ PDF generado y guardado en:", output_pdf)