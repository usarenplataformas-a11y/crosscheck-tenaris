import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font
from openpyxl.styles import PatternFill
from openpyxl.styles import Alignment
from datetime import datetime
import os


# =====================================================
# GENERAR EXCEL
# =====================================================

def generar_excel(datos1, datos2, validacion):

    filas = [

        ["Fecha ejecución",
         datetime.now().strftime("%Y-%m-%d %H:%M")],

        ["Orden PDF CUSTOMER",
         datos1["orden"]],

        ["Orden PDF OC",
         datos2["orden"]],

        ["Resultado Final",
         validacion["resultado_final"]],

        ["", ""],

        ["VALIDACIÓN GENERAL", ""],

        ["Orden",
         str(validacion["orden_valida"])],

        ["Fecha",
         str(validacion["fecha_valida"])],

        ["Cliente",
         str(validacion["cliente_valido"])],

        ["Destino",
         str(validacion["destino_valido"])],

        ["Forma Pago",
         str(validacion["pago_valido"])],

        ["Tipo/Gama",
         str(validacion["tipo_valido"])],

        ["Diámetro",
         str(validacion["diametro_valido"])],

        ["Cantidades",
         str(validacion["cantidades_validas"])],

        ["Estado Total",
         str(validacion["estado_total"])],

        ["", ""],

        ["OBSERVACIONES",
         validacion["resultado_revision"]]

    ]

    df = pd.DataFrame(

        filas,

        columns=[

            "Campo",
            "Estado"

        ]

    )

    # =====================================================
    # RUTA PROYECTO
    # =====================================================

    ruta_actual = os.getcwd()

    ruta_excel = os.path.join(

        ruta_actual,
        "resultado_crosscheck.xlsx"

    )

    # =====================================================
    # GUARDAR EXCEL
    # =====================================================

    df.to_excel(

        ruta_excel,

        index=False

    )

    # =====================================================
    # ABRIR EXCEL
    # =====================================================

    wb = load_workbook(

        ruta_excel

    )

    ws = wb.active

    # =====================================================
    # ESTILOS
    # =====================================================

    azul = PatternFill(

        start_color="1F4E78",
        end_color="1F4E78",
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
        bold=True

    )

    # =====================================================
    # ENCABEZADO
    # =====================================================

    for cell in ws[1]:

        cell.fill = azul

        cell.font = blanco

        cell.alignment = Alignment(

            horizontal="center"

        )

    # =====================================================
    # COLORES VALIDACIÓN
    # =====================================================

    for row in ws.iter_rows(min_row=2):

        valor = str(row[1].value)

        if valor == "True":

            row[1].fill = verde

        elif valor == "False":

            row[1].fill = rojo

    # =====================================================
    # ANCHO COLUMNAS
    # =====================================================

    for column in ws.columns:

        max_length = 0

        column_letter = column[0].column_letter

        for cell in column:

            try:

                if len(str(cell.value)) > max_length:

                    max_length = len(str(cell.value))

            except:

                pass

        adjusted_width = max_length + 5

        ws.column_dimensions[
            column_letter
        ].width = adjusted_width

    # =====================================================
    # GUARDAR FINAL
    # =====================================================

    wb.save(

        ruta_excel

    )

    return ruta_excel