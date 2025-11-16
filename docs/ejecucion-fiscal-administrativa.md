# Ejecución Fiscal Administrativa

## Objetivo
- Presentar el escrito de **EJECUCIÓN - PROCEDIMIENTO DE EJECUCIÓN FISCAL ADMINISTRATIVA**, utilizando como modelo el archivo DOCX correspondiente, y adjuntando para cada causa:
  - el **título** (PDF) de ese expediente, y
  - una **planilla fija** ubicada en `constants_files/`.

## Prerrequisitos de archivos y ubicaciones
- **Planilla Excel principal** (una fila por expediente):
  - Columnas mínimas:
    - `Archivo`: nombre del PDF del título a subir.
    - `IdSAC`: número de expediente.
    - `Observación`: columna que el bot usará para marcar el resultado (por ejemplo, `"Escrito presentado"`).
  - Ubicación: `guevel-bot/presenta_escrito_bot/tables/`.

- **Títulos (PDFs)**:
  - Ubicación: `guevel-bot/titles/<TITLES_FOLDERNAME>`.
  - Para este caso de ejemplo: `titles/Pedir Ejecución (15-11-2025)/`.

- **Modelo de escrito (DOCX)**:
  - Documento: `MODELO_ EJECUCIÓN - PROCEDIMIENTO DE EJECUCIÓN FISCAL ADMINISTRATIVA.docx`.
  - Ubicación: `guevel-bot/presenta_escrito_bot/certificates/`.

- **Planilla fija (constante)**:
  - Documento: `AFIP - Noe.pdf`.
  - Ubicación: `guevel-bot/constants_files/AFIP - Noe.pdf`.
  - Esta planilla se adjunta siempre junto con el título de cada fila.

## Configuración del script (`main_titulo_and_other_constant_file.py`)

En la parte superior del archivo se encuentran las constantes que deben revisarse y ajustarse antes de ejecutar el bot:

- `DOCUMENT_TYPE_TEXT`
  - Tipo de documento que se selecciona en el sistema:
  - `"EJECUCIÓN - PROCEDIMIENTO DE EJECUCIÓN FISCAL ADMINISTRATIVA"`.

- `DOCX_FILENAME`
  - Nombre del modelo de escrito dentro de `presenta_escrito_bot/certificates/`.
  - Ejemplo:
  - `"MODELO_ EJECUCIÓN - PROCEDIMIENTO DE EJECUCIÓN FISCAL ADMINISTRATIVA.docx"`.

- `TABLE_NAME`
  - Nombre del archivo Excel dentro de `presenta_escrito_bot/tables/`.
  - Debe coincidir exactamente con el nombre de la planilla que se va a usar, por ejemplo:
  - `"Pedir Ejecución (15-11-2025)"`.

- `TITLES_FOLDERNAME`
  - Nombre de la carpeta de títulos dentro de `guevel-bot/titles/`.
  - Debe coincidir con la carpeta donde están los PDFs, por ejemplo:
  - `"Pedir Ejecución (15-11-2025)"`.

- `PLANILLA_FIJA_FILENAME`
  - Nombre del PDF fijo dentro de `guevel-bot/constants_files/`.
  - En este caso: `"AFIP - Noe.pdf"`.

## Ejecución

1. Verificar que:
   - La planilla Excel `TABLE_NAME` esté en `presenta_escrito_bot/tables/` con las columnas `Archivo`, `IdSAC`, `Observación`.
   - Los títulos PDF estén en `titles/TITLES_FOLDERNAME/`.
   - El modelo DOCX (`DOCX_FILENAME`) esté en `presenta_escrito_bot/certificates/`.
   - La planilla fija (`PLANILLA_FIJA_FILENAME`) esté en `constants_files/`.

2. Desde la carpeta raíz de `guevel-bot`, ejecutar:
   - `python3 presenta_escrito_bot/main_titulo_and_other_constant_file.py`

3. El script:
   - Lee cada fila del Excel.
   - Rellena el modelo DOCX con las variables detectadas (`{{variable}}`).
   - Selecciona el tipo de documento `DOCUMENT_TYPE_TEXT` en la web.
   - Ingresa el `IdSAC` del expediente.
   - Adjunta el título de la fila (`Archivo`) y la planilla fija (`PLANILLA_FIJA_FILENAME`).
   - Presenta el escrito.
   - Actualiza la columna `Observación` (por ejemplo, `"Escrito presentado"`).

## Resultado esperado

Al ejecutar el script de ejecución fiscal administrativa:

- Para cada fila válida del Excel se genera un escrito de ejecución para el `IdSAC` indicado.
- Se adjuntan dos archivos por expediente:
  - El título PDF correspondiente (`Archivo`).
  - La planilla fija (`PLANILLA_FIJA_FILENAME`) desde `constants_files/`.
- La columna `Observación` se actualiza por fila:
  - `"Escrito presentado"` cuando todo el flujo se completa correctamente.
  - Otros textos si en el futuro se registran errores específicos.
- La planilla Excel se va guardando tras cada fila procesada, conservando el progreso.

## Notas
- La estructura general es similar al bot de **Certificado de No Oposición de Excepciones (CNO)**, pero este script:
  - Usa otro modelo DOCX y otro `DOCUMENT_TYPE_TEXT`.
  - Adjunta siempre una planilla fija adicional desde `constants_files/`.
