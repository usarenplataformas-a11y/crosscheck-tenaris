from extractor import extraer_texto_pdf, extraer_datos
from validator import validar_datos
from excel_generator import generar_excel


def main():

    # ======================================
    # PDF 1
    # ======================================

    ruta_pdf1 = "uploads/pdf1.pdf"

    texto1 = extraer_texto_pdf(ruta_pdf1)

    datos1 = extraer_datos(texto1)

    # ======================================
    # PDF 2
    # ======================================

    ruta_pdf2 = "uploads/pdf2.pdf"

    texto2 = extraer_texto_pdf(ruta_pdf2)

    datos2 = extraer_datos(texto2)

    # ======================================
    # VALIDACIÓN
    # ======================================

    validacion = validar_datos(

        datos1,
        datos2

    )

    # ======================================
    # DEBUG FORMA DE PAGO
    # ======================================

    print("\n========== DEBUG PAGO ==========")

    print("PDF1:", datos1["pago"])

    print("PDF2:", datos2["pago"])

    # ======================================
    # RESULTADOS
    # ======================================

    print("\n======================")
    print("RESULTADO CROSSCHECK")
    print("======================")

    print("\nORDEN VÁLIDA:")
    print(validacion["orden_valida"])

    print("\nFECHA VÁLIDA:")
    print(validacion["fecha_valida"])

    print("\nCLIENTE VÁLIDO:")
    print(validacion["cliente_valido"])

    print("\nDESTINO VÁLIDO:")
    print(validacion["destino_valido"])

    print("\nFORMA PAGO VÁLIDA:")
    print(validacion["pago_valido"])

    print("\nTIPO/GAMA VÁLIDO:")
    print(validacion["tipo_valido"])

    print("\nDIÁMETRO VÁLIDO:")
    print(validacion["diametro_valido"])

    print("\nCANTIDADES VÁLIDAS:")
    print(validacion["cantidades_validas"])

    print("\nTOTAL PDF CUSTOMER:")
    print(validacion["total_pdf1"])

    print("\nTOTAL PDF OC:")
    print(validacion["total_pdf2"])

    print("\nDIFERENCIA:")
    print(validacion["diferencia_total"])

    print("\nESTADO TOTAL:")
    print(validacion["estado_total"])

    print("\nRESULTADO FINAL:")
    print(validacion["resultado_final"])

    print("\nOBSERVACIONES:")
    print(validacion["resultado_revision"])

    # ======================================
    # GENERAR EXCEL
    # ======================================

    generar_excel(

        datos1,
        datos2,
        validacion

    )

    print("\n======================")
    print("VALIDACIÓN FINALIZADA")
    print("======================")

    print("\nEXCEL GENERADO:")
    print("resultado_crosscheck.xlsx")


if __name__ == "__main__":

    main()