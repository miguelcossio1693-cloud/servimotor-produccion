import sqlite3

def crear_base_datos():

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    # ==========================================
    # TABLA REPUESTOS
    # ==========================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS repuestos (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            codigo TEXT UNIQUE NOT NULL,
            codigo_oem TEXT,

            descripcion TEXT NOT NULL,

            marca_repuesto TEXT,
            categoria TEXT,

            unidad_medida TEXT,

            ubicacion TEXT,

            stock REAL DEFAULT 0,
            stock_minimo REAL DEFAULT 0,

            costo_unitario REAL DEFAULT 0,
            precio_venta REAL DEFAULT 0,

            estado TEXT DEFAULT 'ACTIVO',

            fecha_creacion TEXT,
            fecha_actualizacion TEXT

        )
    """)

    # ==========================================
    # TABLA APLICACIONES DE REPUESTO
    # ==========================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS aplicaciones_repuesto (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            repuesto_id INTEGER NOT NULL,

            marca_vehiculo TEXT NOT NULL,

            modelo_vehiculo TEXT NOT NULL,

            anio_desde INTEGER,

            anio_hasta INTEGER,

            motor TEXT,

            observacion TEXT,

            FOREIGN KEY (repuesto_id)
            REFERENCES repuestos(id)

        )
    """)

    # ==========================================
    # TABLA PROVEEDORES
    # ==========================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS proveedores (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            ruc TEXT UNIQUE NOT NULL,

            razon_social TEXT NOT NULL,

            direccion TEXT,

            telefono TEXT,

            correo TEXT,

            contacto TEXT,

            estado TEXT DEFAULT 'ACTIVO'

        )
    """)

    # ==========================================
    # TABLA MOVIMIENTOS
    # ==========================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movimientos (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            fecha TEXT NOT NULL,

            tipo TEXT NOT NULL,

            codigo_repuesto TEXT NOT NULL,

            cantidad REAL NOT NULL,

            costo_unitario REAL,

            proveedor_id INTEGER,

            documento TEXT,

            observacion TEXT

        )
    """)

    conexion.commit()
    conexion.close()

    print("Base de datos creada correctamente")


if __name__ == "__main__":
    crear_base_datos()