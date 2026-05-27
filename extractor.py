import pdfplumber
import re


# =====================================================
# EXTRAER TEXTO PDF
# =====================================================

def extraer_texto_pdf(ruta_pdf):

    texto = ""

    with pdfplumber.open(ruta_pdf) as pdf:

        for pagina in pdf.pages:

            contenido = pagina.extract_text()

            if contenido:

                texto += contenido + "\n"

    return texto.upper()


# =====================================================
# EXTRAER ORDEN
# =====================================================

def extraer_orden(texto):

    patrones = [

        r"ORD(\d{6,12})",

        r"PO NR[: ]+(\d{6,12})",

        r"CUSTOMER PO NR[: ]+(\d{6,12})",

        r"SO[: ]+(\d{6,12})",

        r"ORDEN DE COMPRA[: ]+(\d{6,12})",

        r"OC[: ]+(\d{6,12})",

        r"(\d{7,12})"

    ]

    for patron in patrones:

        encontrado = re.search(

            patron,

            texto,

            re.IGNORECASE

        )

        if encontrado:

            return encontrado.group(1)

    return "NO DETECTADO"


# =====================================================
# EXTRAER FECHA
# =====================================================

def extraer_fecha(texto):

    encontrado = re.search(

        r"(\d{2}[./-]\d{2}[./-]\d{4})",

        texto

    )

    if encontrado:

        return encontrado.group(1)

    return "NO DETECTADO"


# =====================================================
# EXTRAER CLIENTE
# =====================================================

def extraer_cliente(texto):

    texto = texto.upper()

    clientes = [

        "SONEPAR",
        "REDES ELECTRICAS",
        "ELECTROVERA",
        "DISICO",
        "SIEMENS",
        "SCHNEIDER"

    ]

    for cliente in clientes:

        if cliente in texto:

            return cliente

    return "NO DETECTADO"


# =====================================================
# EXTRAER DESTINO
# =====================================================

def extraer_destino(texto):

    texto = texto.upper()

    lineas = texto.split("\n")


    ciudades = [

        "BOGOTA",
        "CALI",
        "MEDELLIN",
        "BARRANQUILLA",
        "BARRANCABERMEJA",
        "BUCARAMANGA",
        "CARTAGENA",
        "TURBACO",
        "MOSQUERA",
        "FUNZA"

    ]


    palabras_clave = [

        "FINAL DESTINATION",
        "DESTINO",
        "CIUDAD",
        "DELIVERY",
        "DESPACHO",
        "SHIP TO",
        "ENTREGA",
        "DIRECCION"

    ]


    # =============================================
    # BUSCAR CERCA DE PALABRAS CLAVE
    # =============================================

    for i, linea in enumerate(lineas):

        if any(p in linea for p in palabras_clave):

            # misma linea + siguientes 3

            bloque = " ".join(

                lineas[i:i+4]

            )

            for ciudad in ciudades:

                if ciudad in bloque:

                    return ciudad


    # =============================================
    # SEGUNDA OPCION
    # =============================================

    for ciudad in ciudades:

        if ciudad in texto:

            return ciudad


    return "NO DETECTADO"

# =====================================================
# EXTRAER PAGO
# =====================================================

def extraer_pago(texto):

    texto = texto.upper()

    lineas = texto.split("\n")

    for linea in lineas:

        if (

            "DAYS" in linea

            or

            "DIAS" in linea

            or

            "CREDITO" in linea

            or

            "O/A" in linea

        ):

            numeros = re.findall(

                r"\d{2,3}",

                linea

            )

            if numeros:

                dias = str(

                    int(numeros[0])

                )

                return dias + " DIAS"

    return "NO DETECTADO"


# =====================================================
# EXTRAER TIPO
# =====================================================

def extraer_tipo(texto):

    texto = texto.upper()

    if "RIGID" in texto or "RIG " in texto:

        return "RIGID"

    if "IMC" in texto:

        return "IMC"

    if "EMT" in texto:

        return "EMT"

    return "NO DETECTADO"


# =====================================================
# EXTRAER TOTAL
# =====================================================

def extraer_total(texto):

    texto = texto.upper()

    lineas = texto.split("\n")


    # =================================================
    # CUSTOMER
    # =================================================

    for linea in lineas:

        if "TOTAL COP" in linea:

            numeros = re.findall(

                r"[\d\.]+(?:,\d+)?",

                linea

            )

            for n in numeros:

                try:

                    limpio = n.replace(".", "")
                    limpio = limpio.replace(",", ".")

                    valor = float(limpio)

                    if valor > 100000:

                        return int(valor)

                except:
                    pass


    # =================================================
    # OC
    # =================================================

    prioridades = [

        "SUBTOTAL",
        "TOTAL BRUTO",
        "NETO",
        "TOTAL SIN IVA"

    ]

    for palabra in prioridades:

        for i, linea in enumerate(lineas):

            if palabra in linea:

                numeros = re.findall(

                    r"[\d\.]+(?:,\d+)?",

                    linea

                )

                for n in numeros:

                    try:

                        limpio = n.replace(".", "")
                        limpio = limpio.replace(",", ".")

                        valor = float(limpio)

                        if valor > 100000:

                            return int(valor)

                    except:
                        pass

                for j in range(i + 1, min(i + 4, len(lineas))):

                    numeros2 = re.findall(

                        r"[\d\.]+(?:,\d+)?",

                        lineas[j]

                    )

                    for n2 in numeros2:

                        try:

                            limpio = n2.replace(".", "")
                            limpio = limpio.replace(",", ".")

                            valor = float(limpio)

                            if valor > 100000:

                                return int(valor)

                        except:
                            pass

    return 0


# =====================================================
# EXTRAER DATOS
# =====================================================

def extraer_datos(texto):

    datos = {

        "orden": extraer_orden(texto),

        "fecha": extraer_fecha(texto),

        "cliente": extraer_cliente(texto),

        "destino": extraer_destino(texto),

        "pago": extraer_pago(texto),

        "tipo": extraer_tipo(texto),

        "total": extraer_total(texto)

    }

    return datos