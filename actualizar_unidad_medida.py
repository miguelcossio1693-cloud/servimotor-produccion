import sqlite3

conexion = sqlite3.connect("inventario.db")
cursor = conexion.cursor()

try:

    cursor.execute("""
        ALTER TABLE repuestos
        ADD COLUMN unidad_medida TEXT
    """)

    print("Campo unidad_medida agregado")

except Exception:

    print("El campo ya existe")

conexion.commit()
conexion.close()