import pandas as pd

df = pd.read_excel('crea_demanda_bot/tables/GUEVEL TF 2025 (22-12-2025).xlsx')

print('=== COLUMNAS DISPONIBLES EN LA TABLA ===')
for i, col in enumerate(df.columns, 1):
    print(f'{i}. {col}')

print('\n=== COLUMNAS REQUERIDAS POR main_escaneados.py ===')
required = [
    'Presentación',
    'Archivo', 
    'CUIT',
    'Causa Nro.',
    'Nombre',
    'Repartición',
    'Orden',
    'Año',
    'Domicilio',
    'Monto',
    'Tipo de Persona'
]

print('\nColumnas requeridas:')
for col in required:
    exists = col in df.columns
    status = '✓' if exists else '✗'
    print(f'{status} {col}')

print('\n=== COLUMNAS FALTANTES ===')
missing = [col for col in required if col not in df.columns]
if missing:
    for col in missing:
        print(f'- {col}')
else:
    print('¡Todas las columnas están presentes!')
