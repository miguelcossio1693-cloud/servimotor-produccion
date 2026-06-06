from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# ==========================================
# CONEXION BASE DE DATOS
# ==========================================

def conectar_bd():

    conexion = sqlite3.connect("inventario.db")
    conexion.row_factory = sqlite3.Row

    return conexion


# ==========================================
# CONSULTAS DASHBOARD
# ==========================================

def obtener_repuestos():

    conexion = conectar_bd()

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT *
        FROM repuestos
        ORDER BY descripcion
    """)

    datos = cursor.fetchall()

    conexion.close()

    return datos


def total_repuestos():

    conexion = conectar_bd()

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM repuestos
    """)

    total = cursor.fetchone()[0]

    conexion.close()

    return total


def valor_inventario():

    conexion = conectar_bd()

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT IFNULL(
            SUM(stock * costo_unitario),
            0
        )
        FROM repuestos
    """)

    valor = cursor.fetchone()[0]

    conexion.close()

    return valor

def stock_critico():

    conexion = conectar_bd()

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM repuestos
        WHERE stock <= stock_minimo
    """)

    cantidad = cursor.fetchone()[0]

    conexion.close()

    return cantidad


def unidades_totales():

    conexion = conectar_bd()

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT IFNULL(
            SUM(stock),
            0
        )
        FROM repuestos
    """)

    total = cursor.fetchone()[0]

    conexion.close()

    return total


# ==========================================
# DASHBOARD
# ==========================================

@app.route("/")
def inicio():

    return render_template(
        "index.html",
        repuestos=obtener_repuestos(),
        total_repuestos=total_repuestos(),
        valor_inventario=valor_inventario(),
        stock_critico=stock_critico(),
        unidades_totales=unidades_totales()
    )


# ==========================================
# NUEVO REPUESTO
# ==========================================

@app.route("/nuevo")
def nuevo():

    return render_template(
        "nuevo_repuesto.html"
    )


# ==========================================
# INGRESO DE MERCADERIA
# ==========================================

@app.route("/ingreso")
def ingreso():

    return render_template(
        "ingreso_mercaderia.html"
    )


# ==========================================
# GUARDAR REPUESTO
# ==========================================

@app.route("/guardar", methods=["POST"])
def guardar():

    try:

        conexion = conectar_bd()

        cursor = conexion.cursor()

        # ==========================================
        # GUARDAR REPUESTO
        # ==========================================

        cursor.execute("""
            INSERT INTO repuestos (
                codigo,
                codigo_oem,
                descripcion,
                marca_repuesto,
                categoria,
                unidad_medida,
                ubicacion,
                stock,
                stock_minimo,
                costo_unitario,
                precio_venta,
                estado
            )
            VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
            )
        """, (

            request.form["codigo"],
            request.form["codigo_oem"],
            request.form["descripcion"],
            request.form["marca_repuesto"],
            request.form["categoria"],
            request.form["unidad_medida"],
            request.form["ubicacion"],

            float(request.form["stock"]),
            float(request.form["stock_minimo"]),

            (
                float(request.form["costo_total_compra"]) /
                float(request.form["stock"])
            ) if float(request.form["stock"]) > 0 else 0,

            float(request.form["precio_venta"]),
            request.form["estado"]

        ))

        # ==========================================
        # OBTENER ID DEL REPUESTO
        # ==========================================

        repuesto_id = cursor.lastrowid

        # ==========================================
        # GUARDAR APLICACION VEHICULAR
        # ==========================================

        cursor.execute("""
            INSERT INTO aplicaciones_repuesto (
                repuesto_id,
                marca_vehiculo,
                modelo_vehiculo,
                anio_desde,
                anio_hasta,
                motor,
                observacion
            )
            VALUES (
                ?, ?, ?, ?, ?, ?, ?
            )
        """, (

            repuesto_id,
            request.form["marca_vehiculo"],
            request.form["modelo_vehiculo"],
            request.form["anio_desde"],
            request.form["anio_hasta"],
            request.form["motor"],
            request.form.get("observacion_aplicacion", "")

        ))

        conexion.commit()
        conexion.close()

        return redirect("/")

    except Exception as e:

        return f"Error al guardar repuesto: {e}"


# ==========================================
# CONSULTA DE STOCK
# ==========================================

@app.route("/stock")
def consulta_stock():

    conexion = conectar_bd()

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT

            r.codigo,
            r.codigo_oem,
            r.descripcion,
            r.stock,

            a.marca_vehiculo,
            a.modelo_vehiculo,
            a.anio_desde,
            a.anio_hasta,
            a.motor

        FROM repuestos r

        LEFT JOIN aplicaciones_repuesto a
            ON r.id = a.repuesto_id

        ORDER BY r.descripcion

    """)

    repuestos = cursor.fetchall()

    conexion.close()

    return render_template(
        "consulta_stock.html",
        repuestos=repuestos
    )

# ==========================================
# PROVEEDORES
# ==========================================

@app.route("/proveedores")
def proveedores():

    return render_template(
        "proveedores.html"
    )


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)

