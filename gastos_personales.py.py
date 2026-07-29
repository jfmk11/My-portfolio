import json
import os
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, font

# =====================================================
#  CONFIGURACIÓN
# =====================================================

ARCHIVO_DATOS = "gastos.json"
MONEDA = "€"
COLOR_GASTO = "#e74c3c"    # rojo
COLOR_INGRESO = "#2ecc71"  # verde
COLOR_FONDO = "#f0f4f8"

# =====================================================
#  CLASE GESTOR DE GASTOS
# =====================================================

class GestorGastos:
    def __init__(self):
        self.datos = self.cargar_datos()

    def cargar_datos(self):
        if os.path.exists(ARCHIVO_DATOS):
            with open(ARCHIVO_DATOS, "r", encoding="utf-8") as f:
                try:
                    return json.load(f)
                except:
                    return {"movimientos": []}
        return {"movimientos": []}

    def guardar_datos(self):
        with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
            json.dump(self.datos, f, indent=4, ensure_ascii=False)

    def agregar_movimiento(self, tipo, categoria, concepto, monto, fecha):
        self.datos["movimientos"].append({
            "tipo": tipo,
            "categoria": categoria,
            "concepto": concepto,
            "monto": float(monto),
            "fecha": fecha
        })
        self.guardar_datos()

    def obtener_movimientos(self):
        return self.datos["movimientos"]

    def eliminar_movimiento(self, index):
        if 0 <= index < len(self.datos["movimientos"]):
            del self.datos["movimientos"][index]
            self.guardar_datos()
            return True
        return False

    def resumen_mes(self, mes, anio):
        gastos = 0
        ingresos = 0
        for m in self.datos["movimientos"]:
            fecha_obj = datetime.strptime(m["fecha"], "%Y-%m-%d")
            if fecha_obj.month == mes and fecha_obj.year == anio:
                if m["tipo"] == "gasto":
                    gastos += m["monto"]
                else:
                    ingresos += m["monto"]
        return gastos, ingresos, ingresos - gastos

# =====================================================
#  INTERFAZ GRÁFICA MEJORADA
# =====================================================

class AppGastos:
    def __init__(self, root):
        self.root = root
        self.root.title("💰 Mis Finanzas Personales")
        self.root.geometry("850x650")
        self.root.configure(bg=COLOR_FONDO)

        # Fuente
        self.fuente_titulo = font.Font(family="Segoe UI", size=14, weight="bold")
        self.fuente_normal = font.Font(family="Segoe UI", size=10)

        self.gestor = GestorGastos()

        # ----- Título principal -----
        titulo = tk.Label(root, text="💰 Gestor de Gastos e Ingresos", font=self.fuente_titulo, bg=COLOR_FONDO, fg="#2c3e50")
        titulo.pack(pady=10)

        # ----- Notebook (pestañas) -----
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=5)

        # Pestaña 1: Agregar movimiento
        self.tab_agregar = tk.Frame(self.notebook, bg=COLOR_FONDO)
        self.notebook.add(self.tab_agregar, text="➕ Agregar")

        # Pestaña 2: Lista de movimientos
        self.tab_lista = tk.Frame(self.notebook, bg=COLOR_FONDO)
        self.notebook.add(self.tab_lista, text="📋 Movimientos")

        # Pestaña 3: Resumen
        self.tab_resumen = tk.Frame(self.notebook, bg=COLOR_FONDO)
        self.notebook.add(self.tab_resumen, text="📊 Resumen")

        # ----- Construir cada pestaña -----
        self.construir_tab_agregar()
        self.construir_tab_lista()
        self.construir_tab_resumen()

        # Cargar datos iniciales
        self.actualizar_tabla()
        self.actualizar_resumen()

    # =====================================================
    #  PESTAÑA 1: AGREGAR MOVIMIENTO
    # =====================================================

    def construir_tab_agregar(self):
        frame = self.tab_agregar

        # Contenedor centrado
        contenedor = tk.Frame(frame, bg=COLOR_FONDO)
        contenedor.pack(pady=30, padx=30)

        # Tipo: Gasto / Ingreso (botones grandes)
        tk.Label(contenedor, text="Tipo:", font=self.fuente_normal, bg=COLOR_FONDO).grid(row=0, column=0, sticky="w", pady=5)
        self.tipo_var = tk.StringVar(value="gasto")
        frame_tipo = tk.Frame(contenedor, bg=COLOR_FONDO)
        frame_tipo.grid(row=0, column=1, columnspan=2, sticky="w", pady=5)

        self.btn_gasto = tk.Button(frame_tipo, text="💸 Gasto", command=lambda: self.tipo_var.set("gasto"),
                                   bg="#e74c3c", fg="white", font=self.fuente_normal, width=12)
        self.btn_gasto.pack(side="left", padx=5)

        self.btn_ingreso = tk.Button(frame_tipo, text="💰 Ingreso", command=lambda: self.tipo_var.set("ingreso"),
                                     bg="#2ecc71", fg="white", font=self.fuente_normal, width=12)
        self.btn_ingreso.pack(side="left", padx=5)

        # Categoría
        tk.Label(contenedor, text="Categoría:", font=self.fuente_normal, bg=COLOR_FONDO).grid(row=1, column=0, sticky="w", pady=5)
        categorias = ["Alimentación", "Transporte", "Vivienda", "Salud", "Educación", 
                      "Entretenimiento", "Ropa", "Tecnología", "Hogar", "Otros"]
        self.categoria_var = tk.StringVar()
        self.categoria_combo = ttk.Combobox(contenedor, textvariable=self.categoria_var, values=categorias, width=30, font=self.fuente_normal)
        self.categoria_combo.grid(row=1, column=1, columnspan=2, sticky="w", pady=5)
        self.categoria_combo.set("Alimentación")

        # Concepto
        tk.Label(contenedor, text="Concepto (ej: 'Supermercado'):", font=self.fuente_normal, bg=COLOR_FONDO).grid(row=2, column=0, sticky="w", pady=5)
        self.concepto_entry = tk.Entry(contenedor, width=35, font=self.fuente_normal)
        self.concepto_entry.grid(row=2, column=1, columnspan=2, sticky="w", pady=5)

        # Monto
        tk.Label(contenedor, text=f"Monto ({MONEDA}):", font=self.fuente_normal, bg=COLOR_FONDO).grid(row=3, column=0, sticky="w", pady=5)
        self.monto_entry = tk.Entry(contenedor, width=15, font=self.fuente_normal)
        self.monto_entry.grid(row=3, column=1, sticky="w", pady=5)
        tk.Label(contenedor, text="(ej: 12.50)", font=("Segoe UI", 8), bg=COLOR_FONDO, fg="gray").grid(row=3, column=2, sticky="w", pady=5)

        # Fecha
        tk.Label(contenedor, text="Fecha (YYYY-MM-DD):", font=self.fuente_normal, bg=COLOR_FONDO).grid(row=4, column=0, sticky="w", pady=5)
        self.fecha_entry = tk.Entry(contenedor, width=15, font=self.fuente_normal)
        self.fecha_entry.grid(row=4, column=1, sticky="w", pady=5)
        self.fecha_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        tk.Label(contenedor, text="(por defecto hoy)", font=("Segoe UI", 8), bg=COLOR_FONDO, fg="gray").grid(row=4, column=2, sticky="w", pady=5)

        # Botón agregar
        btn_agregar = tk.Button(contenedor, text="✅ Agregar movimiento", command=self.agregar,
                                bg="#3498db", fg="white", font=self.fuente_titulo, padx=20, pady=5)
        btn_agregar.grid(row=5, column=0, columnspan=3, pady=20)

        # Actualizar estilo de botones según tipo seleccionado
        self.actualizar_botones_tipo()

    def actualizar_botones_tipo(self):
        tipo = self.tipo_var.get()
        if tipo == "gasto":
            self.btn_gasto.config(bg="#c0392b")
            self.btn_ingreso.config(bg="#2ecc71")
        else:
            self.btn_gasto.config(bg="#e74c3c")
            self.btn_ingreso.config(bg="#27ae60")

    # =====================================================
    #  PESTAÑA 2: LISTA DE MOVIMIENTOS
    # =====================================================

    def construir_tab_lista(self):
        frame = self.tab_lista

        # Frame para tabla y scroll
        frame_tabla = tk.Frame(frame, bg=COLOR_FONDO)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=10)

        # Treeview con columnas
        self.tree = ttk.Treeview(frame_tabla, columns=("fecha", "tipo", "categoria", "concepto", "monto"),
                                 show="headings", height=15)
        self.tree.heading("fecha", text="📅 Fecha")
        self.tree.heading("tipo", text="Tipo")
        self.tree.heading("categoria", text="Categoría")
        self.tree.heading("concepto", text="Concepto")
        self.tree.heading("monto", text=f"Monto ({MONEDA})")

        self.tree.column("fecha", width=100, anchor="center")
        self.tree.column("tipo", width=80, anchor="center")
        self.tree.column("categoria", width=120, anchor="center")
        self.tree.column("concepto", width=250)
        self.tree.column("monto", width=100, anchor="e")

        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Botones de acción
        frame_botones = tk.Frame(frame, bg=COLOR_FONDO)
        frame_botones.pack(fill="x", padx=10, pady=5)

        btn_eliminar = tk.Button(frame_botones, text="🗑️ Eliminar seleccionado", command=self.eliminar_movimiento,
                                 bg="#e67e22", fg="white", font=self.fuente_normal, padx=10)
        btn_eliminar.pack(side="left", padx=5)

        btn_refrescar = tk.Button(frame_botones, text="🔄 Refrescar lista", command=self.actualizar_tabla,
                                  bg="#95a5a6", fg="white", font=self.fuente_normal, padx=10)
        btn_refrescar.pack(side="left", padx=5)

        # Etiqueta de total de movimientos
        self.label_total_mov = tk.Label(frame, text="Total de movimientos: 0", bg=COLOR_FONDO, font=self.fuente_normal)
        self.label_total_mov.pack(pady=5)

    def actualizar_tabla(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        movimientos = self.gestor.obtener_movimientos()
        for i, m in enumerate(movimientos):
            tipo_icono = "💰" if m["tipo"] == "ingreso" else "💸"
            color = COLOR_INGRESO if m["tipo"] == "ingreso" else COLOR_GASTO
            # Insertar con tag para colorear
            item = self.tree.insert("", "end", values=(
                m["fecha"],
                tipo_icono,
                m["categoria"],
                m["concepto"],
                f"{m['monto']:.2f}"
            ))
            # Asignar color al monto
            self.tree.tag_configure("ingreso", foreground=COLOR_INGRESO)
            self.tree.tag_configure("gasto", foreground=COLOR_GASTO)
            if m["tipo"] == "ingreso":
                self.tree.item(item, tags=("ingreso",))
            else:
                self.tree.item(item, tags=("gasto",))

        self.label_total_mov.config(text=f"Total de movimientos: {len(movimientos)}")

    # =====================================================
    #  PESTAÑA 3: RESUMEN
    # =====================================================

    def construir_tab_resumen(self):
        frame = self.tab_resumen

        # Contenedor
        contenedor = tk.Frame(frame, bg=COLOR_FONDO)
        contenedor.pack(pady=30, padx=30, fill="x")

        # Mes y año
        tk.Label(contenedor, text="Mes (1-12):", font=self.fuente_normal, bg=COLOR_FONDO).grid(row=0, column=0, sticky="w", pady=5)
        self.mes_entry = tk.Entry(contenedor, width=5, font=self.fuente_normal)
        self.mes_entry.grid(row=0, column=1, sticky="w", pady=5, padx=5)
        self.mes_entry.insert(0, datetime.now().month)

        tk.Label(contenedor, text="Año:", font=self.fuente_normal, bg=COLOR_FONDO).grid(row=0, column=2, sticky="w", pady=5)
        self.anio_entry = tk.Entry(contenedor, width=6, font=self.fuente_normal)
        self.anio_entry.grid(row=0, column=3, sticky="w", pady=5, padx=5)
        self.anio_entry.insert(0, datetime.now().year)

        btn_calcular = tk.Button(contenedor, text="📊 Calcular", command=self.actualizar_resumen,
                                 bg="#3498db", fg="white", font=self.fuente_normal, padx=10)
        btn_calcular.grid(row=0, column=4, padx=10)

        # Frame para mostrar resumen con colores
        frame_resumen = tk.Frame(contenedor, bg=COLOR_FONDO)
        frame_resumen.grid(row=1, column=0, columnspan=5, pady=20, sticky="ew")

        # Tarjetas de resumen
        self.label_gastos = tk.Label(frame_resumen, text="Gastos: 0.00 €", font=self.fuente_titulo, bg="#e74c3c", fg="white",
                                     padx=20, pady=10, width=15)
        self.label_gastos.pack(side="left", padx=10)

        self.label_ingresos = tk.Label(frame_resumen, text="Ingresos: 0.00 €", font=self.fuente_titulo, bg="#2ecc71", fg="white",
                                       padx=20, pady=10, width=15)
        self.label_ingresos.pack(side="left", padx=10)

        self.label_balance = tk.Label(frame_resumen, text="Balance: 0.00 €", font=self.fuente_titulo, bg="#3498db", fg="white",
                                      padx=20, pady=10, width=15)
        self.label_balance.pack(side="left", padx=10)

        # Consejo rápido
        consejo = tk.Label(contenedor, text="💡 Consejo: Llevar un registro diario te ayuda a controlar tus finanzas.",
                           font=("Segoe UI", 10, "italic"), bg=COLOR_FONDO, fg="#7f8c8d")
        consejo.grid(row=2, column=0, columnspan=5, pady=10)

    def actualizar_resumen(self):
        try:
            mes = int(self.mes_entry.get().strip())
            anio = int(self.anio_entry.get().strip())
            if mes < 1 or mes > 12:
                raise ValueError
        except:
            messagebox.showerror("Error", "Ingresa un mes válido (1-12) y año.")
            return

        gastos, ingresos, balance = self.gestor.resumen_mes(mes, anio)

        self.label_gastos.config(text=f"Gastos: {gastos:.2f} {MONEDA}")
        self.label_ingresos.config(text=f"Ingresos: {ingresos:.2f} {MONEDA}")
        self.label_balance.config(text=f"Balance: {balance:.2f} {MONEDA}")

        # Cambiar color del balance según sea positivo o negativo
        if balance >= 0:
            self.label_balance.config(bg="#2ecc71")
        else:
            self.label_balance.config(bg="#e74c3c")

    # =====================================================
    #  ACCIONES
    # =====================================================

    def agregar(self):
        # Actualizar botones
        self.actualizar_botones_tipo()

        tipo = self.tipo_var.get()
        categoria = self.categoria_var.get()
        concepto = self.concepto_entry.get().strip()
        monto_text = self.monto_entry.get().strip()
        fecha = self.fecha_entry.get().strip()

        if not concepto:
            messagebox.showerror("Error", "✏️ El concepto no puede estar vacío.\nEjemplo: 'Supermercado'")
            return

        try:
            monto = float(monto_text)
            if monto <= 0:
                messagebox.showerror("Error", "⚠️ El monto debe ser mayor que 0.")
                return
        except:
            messagebox.showerror("Error", f"⚠️ Monto inválido.\nUsa números como: 12.50")
            return

        try:
            datetime.strptime(fecha, "%Y-%m-%d")
        except:
            messagebox.showerror("Error", "📅 Fecha inválida.\nUsa el formato: YYYY-MM-DD (ej: 2026-07-29)")
            return

        self.gestor.agregar_movimiento(tipo, categoria, concepto, monto, fecha)
        self.actualizar_tabla()
        self.actualizar_resumen()

        # Limpiar campos
        self.concepto_entry.delete(0, tk.END)
        self.monto_entry.delete(0, tk.END)
        self.fecha_entry.delete(0, tk.END)
        self.fecha_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

        messagebox.showinfo("Éxito", "✅ Movimiento guardado correctamente.")

    def eliminar_movimiento(self):
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Sin selección", "⚠️ Selecciona un movimiento de la lista para eliminar.")
            return

        # Obtener índice del movimiento seleccionado
        item = seleccion[0]
        valores = self.tree.item(item, "values")
        fecha = valores[0]
        concepto = valores[3]
        monto = float(valores[4])

        # Buscar el movimiento en la lista
        movimientos = self.gestor.datos["movimientos"]
        for i, m in enumerate(movimientos):
            if (m["fecha"] == fecha and m["concepto"] == concepto and
                abs(m["monto"] - monto) < 0.01):
                if messagebox.askyesno("Confirmar", f"¿Eliminar '{concepto}' de {monto:.2f} {MONEDA}?"):
                    self.gestor.eliminar_movimiento(i)
                    self.actualizar_tabla()
                    self.actualizar_resumen()
                    messagebox.showinfo("Eliminado", "🗑️ Movimiento eliminado correctamente.")
                return

        messagebox.showerror("Error", "No se encontró el movimiento.")

# =====================================================
#  EJECUCIÓN
# =====================================================

if __name__ == "__main__":
    # Para ejecutar en entornos sin display (como Colab o servidores)
    try:
        root = tk.Tk()
        app = AppGastos(root)
        root.mainloop()
    except tk.TclError as e:
        print("❌ Error al abrir la ventana. Si estás en un servidor sin interfaz gráfica, usa el modo terminal.")
        print("   Para ejecutar en modo texto, descomenta la sección 'MODO TERMINAL' en el código.")