import pandas as pd

# Cargar el archivo
file_path = 'crea_demanda_bot/tables/GUEVEL TF 2025 (22-12-2025).xlsx'
df = pd.read_excel(file_path)

print(f'Columnas originales: {len(df.columns)}')
print(f'Filas: {len(df)}')

# 1. Agregar columna "Causa Nro." copiando de "Causa"
if 'Causa' in df.columns and 'Causa Nro.' not in df.columns:
    df['Causa Nro.'] = df['Causa']
    print('✓ Columna "Causa Nro." agregada (copiada de "Causa")')

# 2. Agregar columna "Presentación" vacía (se llenará cuando se ejecute el bot)
if 'Presentación' not in df.columns:
    df['Presentación'] = None
    print('✓ Columna "Presentación" agregada (vacía)')

# Guardar el archivo
df.to_excel(file_path, index=False)
print(f'\n✓ Archivo actualizado: {file_path}')
print(f'Columnas finales: {len(df.columns)}')
print('\nColumnas:', df.columns.tolist())
