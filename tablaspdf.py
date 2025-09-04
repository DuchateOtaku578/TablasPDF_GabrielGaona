import pdfplumber
import json
import os
from datetime import datetime

# Ruta del PDF
ruta_pdf = "C:\\Users\\HP Victus\\Desktop\\01.pdf" #colocar la ruta donde este guardado el archivo PDF

# Carpeta donde guardaremos el JSON
carpeta_para_guardar = "C:\\Users\\HP Victus\\Downloads" #colocar la ruta donde desee guardar el archivo JSON con las tablas

# Creamos un nombre único con fecha y hora
fecha_hora = datetime.now().strftime("%Y%m%d_%H%M%S")
archivoPDF = f"tablas_extraidas_{fecha_hora}.json"
ruta_json = os.path.join(carpeta_para_guardar, archivoPDF)

tablas_detectadas = []

with pdfplumber.open(ruta_pdf) as pdf:
    for i, pagina in enumerate(pdf.pages):
        tablas = pagina.extract_tables()
        for j, tabla in enumerate(tablas):
            if tabla:
                encabezado = tabla[0]
                datos = []
                for fila in tabla[1:]:
                    fila_dict = {encabezado[k]: fila[k] for k in range(len(encabezado))}
                    datos.append(fila_dict)
                
                tablas_detectadas.append({
                    "pagina": i + 1,
                    "tabla": j + 1,
                    "datos": datos
                })

with open(ruta_json, "w", encoding="utf-8") as f:
    json.dump(tablas_detectadas, f, indent=4, ensure_ascii=False) 


