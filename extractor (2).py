import pdfplumber
import re

def extraer_texto_pdf(ruta_pdf):

```
texto = ""

with pdfplumber.open(ruta_pdf) as pdf:

    for pagina in pdf.pages:

        contenido = pagina.extract_text()

        if contenido:
            texto += contenido + "\n"

return texto
```

def extraer_datos(texto):

```
datos = {

    "orden": "PRUEBA",
    "fecha": "PRUEBA"

}

return datos
```
