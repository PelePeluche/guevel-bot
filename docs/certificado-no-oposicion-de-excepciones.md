# Certificado de No Oposición de Excepciones (CNO)

## Objetivo
- Presentar el Certificado de No Oposición de Excepciones junto con el título (PDF) correspondiente a cada causa, según lo indicado en la planilla Excel.

## Prerrequisitos de archivos y ubicaciones
- Excel (planilla) con columnas mínimas:
  - Archivo: nombre del PDF del título a subir.
  - IdSAC: número de expediente.
  - Ubicación: guevel-bot/presenta_escrito_bot/tables/

- Títulos (PDFs):
  - Ubicación: guevel-bot/titles/<carpeta de trabajo>
  - Nota: esta carpeta está un nivel por encima de presenta_escrito_bot.

- Certificado (DOCX) a presentar:
  - Documento: CERTIFICADO NO OPOSICION DE EXCEPCIONES-Solicita.docx
  - Ubicación: guevel-bot/presenta_escrito_bot/certificates/

## Generación de la planilla base de títulos

Si los títulos (PDFs) son soportados por el lector de PDFs del proyecto, se puede generar una planilla base automáticamente usando el script `convert_title_to_excel/convert_title_to_excel.py`:

1. En `convert_title_to_excel/config.py`, configurar la constante:
   - `titles_foldername = "<nombre de la carpeta de títulos>"`
   - Este nombre debe coincidir con la carpeta dentro de `guevel-bot/titles/` donde están los PDFs (por ejemplo, `Pedir CNO (15-11-2025)`).
2. Desde la raíz de `guevel-bot`, ejecutar:
   - `python3 convert_title_to_excel/convert_title_to_excel.py`
3. El script genera un archivo Excel con los títulos leídos de esa carpeta.

Importante:
- La planilla generada **no queda en el formato final** que necesita el bot de CNO.
- Es necesario **editarla a mano** para dejarla con al menos las columnas:
  - `Archivo`: nombre del PDF (por ejemplo, `11700244.pdf`).
  - `IdSAC`: número de expediente asociado a cada título.
  - `Observación`: puede crearse vacía; el bot la irá completando (por ejemplo, `"Escrito presentado"`).

## Configuración del script (`main_one_attachment.py`)

En el bloque `if __name__ == "__main__":` del archivo `presenta_escrito_bot/main_one_attachment.py` se configuran las constantes que deben coincidir con los nombres reales de archivos, carpetas y columnas del Excel:

- `excel_path`
  - Ruta del archivo Excel dentro de `presenta_escrito_bot/tables/`.
  - Debe apuntar al nombre exacto de la planilla, por ejemplo:
    - `Pedir CNO (15-11-2025).xlsx`.

- `docx_path`
  - Ruta del certificado `.docx` dentro de `presenta_escrito_bot/certificates/`.
  - Debe coincidir con el nombre del certificado que se va a presentar, por ejemplo:
    - `CERTIFICADO NO OPOSICION DE EXCEPCIONES-Solicita.docx`.

- `user_key`
  - Clave del usuario en el diccionario `users` definido en `presenta_escrito_bot/config.py`.
  - Para este bot se utiliza `"GUEVEL"`.

- `attachments_folder` y `attachments_base_path`
  - `attachments_base_path` apunta a la carpeta `guevel-bot/titles/`.
  - `attachments_folder` es el nombre de la subcarpeta dentro de `titles` donde están los PDFs, por ejemplo:
    - `Pedir CNO (15-11-2025)`.
  - El nombre de `attachments_folder` debe coincidir exactamente con la carpeta donde se copiaron los títulos.

- `col_idsac`, `col_archivo`, `col_observacion`
  - Nombres de las columnas del Excel:
    - `col_idsac = "IdSAC"`
    - `col_archivo = "Archivo"`
    - `col_observacion = "Observación"`
  - Los encabezados de la planilla deben tener exactamente estos nombres para que el script pueda leerlos.

- `observacion_ok`
  - Valor que el script escribe en la columna `Observación` cuando el escrito se presenta correctamente.
  - Para este bot se usa: `"Escrito presentado"`.

- `document_type_text`
  - Texto del tipo de documento que se selecciona en el sistema al presentar el escrito.
  - Debe coincidir con la opción exacta que aparece en el combo del Poder Judicial, por ejemplo:
    - `"CERTIFICACION DE NO OPOSICIÓN DE EXCEPCIONES - SOLICITA"`.

## Resultado esperado

Al ejecutar el script de CNO:

- Cada fila válida del Excel genera una presentación del certificado de no oposición para el `IdSAC` indicado.
- El archivo PDF indicado en la columna `Archivo` se adjunta al escrito.
- La columna `Observación` se actualiza por fila:
  - `"Escrito presentado"` cuando la presentación fue exitosa.
  - Otros mensajes de error si faltan datos o hay fallos puntuales.
- El Excel se guarda nuevamente en `presenta_escrito_bot/tables/`, manteniendo el progreso fila por fila.

## Estado
- Documento inicial con objetivo, prerrequisitos, configuración y resultado esperado. Puede ampliarse con sección de errores frecuentes si es necesario.
