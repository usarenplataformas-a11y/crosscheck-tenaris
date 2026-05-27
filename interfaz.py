import streamlit as st
import tempfile
import pandas as pd

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

from extractor import extraer_texto_pdf, extraer_datos
from validator import validar_datos


# =====================================================
# CONFIGURACION
# =====================================================

st.set_page_config(

    page_title="CrossCheck Tenaris",

    layout="wide"

)


# =====================================================
# ESTILOS
# =====================================================

st.markdown("""

<style>

.main {

    background-color: #f4f8fb;

}

h1 {

    color: #004B87;

    text-align: center;

    font-weight: bold;

}

h2, h3 {

    color: #004B87;

}

.resultado-ok {

    background-color: #d4edda;

    padding: 20px;

    border-radius: 12px;

    color: #155724;

    font-size: 26px;

    font-weight: bold;

    text-align: center;

}

.resultado-bad {

    background-color: #f8d7da;

    padding: 20px;

    border-radius: 12px;

    color: #721c24;

    font-size: 26px;

    font-weight: bold;

    text-align: center;

}

</style>

""", unsafe_allow_html=True)


# =====================================================
# TITULO
# =====================================================

st.title("CROSSCHECK TENARIS")

st.subheader("Validación automática de documentos PDF")

st.write("Elaborado por Diana Torres")


# =====================================================
# SUBIR ARCHIVOS
# =====================================================

col1, col2 = st.columns(2)

with col1:

    pdf_customer = st.file_uploader(

        "SUBIR PDF CUSTOMER",

        type=["pdf"]

    )

with col2:

    pdf_oc = st.file_uploader(

        "SUBIR PDF OC",

        type=["pdf"]

    )


# =====================================================
# PROCESAR
# =====================================================

if pdf_customer and pdf_oc:

    st.success("PDFs cargados correctamente")


    # =================================================
    # TEMPORALES
    # =================================================

    with tempfile.NamedTemporaryFile(delete=False) as temp1:

        temp1.write(pdf_customer.read())

        ruta_customer = temp1.name


    with tempfile.NamedTemporaryFile(delete=False) as temp2:

        temp2.write(pdf_oc.read())

        ruta_oc = temp2.name


    # =================================================
    # EXTRAER TEXTO
    # =================================================

    texto_customer = extraer_texto_pdf(

        ruta_customer

    )

    texto_oc = extraer_texto_pdf(

        ruta_oc

    )


    # =================================================
    # EXTRAER DATOS
    # =================================================

    datos_customer = extraer_datos(

        texto_customer

    )

    datos_oc = extraer_datos(

        texto_oc

    )


    # =================================================
    # VALIDACION
    # =================================================

    resultado_validacion = validar_datos(

        datos_customer,

        datos_oc

    )


    # =================================================
    # RESULTADO
    # =================================================

    st.subheader("RESULTADO FINAL")


    if resultado_validacion["resultado"] == "DOCUMENTO VALIDO":

        st.markdown(

            """

            <div class="resultado-ok">

            DOCUMENTO VALIDO

            </div>

            """,

            unsafe_allow_html=True

        )

    else:

        st.markdown(

            """

            <div class="resultado-bad">

            REVISAR DOCUMENTO

            </div>

            """,

            unsafe_allow_html=True

        )


    # =================================================
    # TABLA EXCEL
    # =================================================

    items = [

        "Cliente",
        "Destino",
        "Forma pago",
        "Tipo",
        "Subtotal"

    ]


    resultados = [

        resultado_validacion["cliente_ok"],
        resultado_validacion["destino_ok"],
        resultado_validacion["pago_ok"],
        resultado_validacion["tipo_ok"],
        resultado_validacion["total_ok"]

    ]


    observaciones = []


    for resultado, item in zip(resultados, items):

        if resultado == "SI":

            observaciones.append("VALIDADO CORRECTAMENTE")

        else:

            observaciones.append("ERROR EN " + item.upper())


    datos_excel = {

        "ITEM VALIDADO": items,

        "RESULTADO": resultados,

        "OBSERVACION": observaciones

    }


    df = pd.DataFrame(

        datos_excel

    )


    archivo_excel = "crosscheck_tenaris.xlsx"


    df.to_excel(

        archivo_excel,

        index=False

    )


    # =================================================
    # FORMATO EXCEL
    # =================================================

    wb = load_workbook(

        archivo_excel

    )

    ws = wb.active


    azul = PatternFill(

        start_color="004B87",

        end_color="004B87",

        fill_type="solid"

    )


    verde = PatternFill(

        start_color="C6EFCE",

        end_color="C6EFCE",

        fill_type="solid"

    )


    rojo = PatternFill(

        start_color="FFC7CE",

        end_color="FFC7CE",

        fill_type="solid"

    )


    blanco = Font(

        color="FFFFFF",

        bold=True,

        size=12

    )


    # =================================================
    # CABECERAS
    # =================================================

    for cell in ws[1]:

        cell.fill = azul

        cell.font = blanco

        cell.alignment = Alignment(

            horizontal="center"

        )


    # =================================================
    # COLORES RESULTADO
    # =================================================

    for fila in range(2, ws.max_row + 1):

        celda = ws[f"B{fila}"]

        if celda.value == "SI":

            celda.fill = verde

        else:

            celda.fill = rojo


    # =================================================
    # TAMAÑOS
    # =================================================

    ws.column_dimensions["A"].width = 35
    ws.column_dimensions["B"].width = 18
    ws.column_dimensions["C"].width = 45


    wb.save(

        archivo_excel

    )


    # =================================================
    # DESCARGA
    # =================================================

    with open(

        archivo_excel,

        "rb"

    ) as file:

        st.download_button(

            label="DESCARGAR CROSSCHECK EXCEL",

            data=file,

            file_name="crosscheck_tenaris.xlsx",

            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

        )