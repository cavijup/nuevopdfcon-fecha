import fitz  # PyMuPDF
import os
from datetime import datetime

def pedir_fecha(prompt="Ingresa la fecha (DD/MM/AAAA) o Enter para hoy: "):
    while True:
        s = input(prompt).strip()
        if not s:
            return datetime.now().strftime("%d/%m/%Y")
        # Acepta 3 formatos comunes
        for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d"):
            try:
                return datetime.strptime(s, fmt).strftime("%d/%m/%Y")
            except ValueError:
                pass
        print("Formato inválido. Usa DD/MM/AAAA (ej: 07/10/2025).")

def add_text_to_pdf(
    input_pdf,
    output_pdf,
    text_items,
    pages="all",  # "all", "first" o lista [0, 2]
):
    """
    Inserta texto (por ejemplo una fecha) en el/los PDF.

    text_items: lista de dicts con:
      {
        "text": "10/09/2025",
        "x": 287, "y": 779,
        "fontname": "helv",          # 'helv','tiro','cour','symb','zapf'
        "fontsize": 10,
        "color": (0, 0, 0),          # RGB 0–1
        "rotate": 0,
        "align": 0                   # 0=izquierda, 1=centro, 2=derecha
      }
    """
    doc = fitz.open(input_pdf)

    if pages == "all":
        page_idxs = range(len(doc))
    elif pages == "first":
        page_idxs = [0]
    else:
        page_idxs = pages

    for i in page_idxs:
        page = doc[i]
        for ti in text_items:
            rect = fitz.Rect(ti["x"], ti["y"], ti["x"] + 200, ti["y"] + 50)
            page.insert_textbox(
                rect,
                ti["text"],
                fontname=ti.get("fontname", "helv"),
                fontsize=ti.get("fontsize", 10),
                color=ti.get("color", (0, 0, 0)),
                rotate=ti.get("rotate", 0),
                align=ti.get("align", 0),
            )

    doc.save(output_pdf)
    doc.close()

def process_pdfs_with_text(input_folder, output_folder, text_items, pages="all"):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for file_name in os.listdir(input_folder):
        if file_name.lower().endswith(".pdf"):
            input_pdf = os.path.join(input_folder, file_name)
            output_pdf = os.path.join(output_folder, file_name)
            add_text_to_pdf(input_pdf, output_pdf, text_items, pages=pages)
            print(f"Texto agregado a: {file_name}")
    print("Proceso completado.")

# ------------------ EJECUCIÓN ------------------
if __name__ == "__main__":
    # 1) Pide la fecha al usuario (o usa hoy)
    fecha = pedir_fecha()

    # 2) Define cómo y dónde estampar
    text_items = [
        {
            "text": fecha,
            "x": 288, "y": 790,     # ajusta a tu coordenada
            "fontname": "helv",
            "fontsize": 6,
            "color": (0, 0, 0),
            "rotate": 0,
            "align": 0
        }
    ]

    # 3) Carpetas
    input_folder = "input_pdfs"
    output_folder = "output_pdfs"

    # 4) Páginas a procesar: "all" | "first" | [0,2,5]
    pages = "all"

    process_pdfs_with_text(input_folder, output_folder, text_items, pages)
