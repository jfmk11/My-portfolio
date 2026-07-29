import json
import os
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

ARCHIVO_DATOS = "gastos.json"

# =====================================================
#  CLASE PARA MANEJAR LOS DATOS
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
            "tipo": tipo,          # "gasto" o "ingreso"
            "categoria": categoria,
            "concepto": concepto,
            "monto": float(monto),
            "fecha": fecha
        })
        self.guardar_datos()

    def obtener_movimientos(self):
        return self.datos["movimientos"]

    def resumen_mes(self, mes, anio):
        gastos = 0
        ingresos = 0
        for m in self.datos["movimientos"]:
            # formato fecha: "YYYY-MM-DD"
            fecha_obj = datetime.strptime(m["fecha"], "%Y-%m-%d")
            if fecha_obj.month == mes and fecha_obj.year == anio:
                if m["tipo"] == "gasto":
                    gastos += m["monto"]
                else:
                    ingresos += m["monto"]
        return gastos, ingresos, ingresos - gastos

# =====================================================
#  INTERFAZ GRÁFICA
# =====================================================

class AppGastos:
    def __init__(self, root):
        self.root = root
        self.root.title("💰 Mis Gastos Personales")
        self.root.geometry("700x600")

        self.gestor = GestorGastos()

        # ----- Frame superior: agregar movimiento -----
        frame_alta = tk.LabelFrame(root, text="Nuevo movimiento", padx=10, pady=10)
        frame_alta.pack(fill="x", padx=10, pady=5)

        # Tipo
        tk.Label(frame_alta, text="Tipo:").grid(row=0, column=0, sticky="w")
        self.tipo_var = tk.StringVar(value="gasto")
        ttk.Radiobutton(frame_alta, text="Gasto", variable=self.tipo_var, value="gasto").grid(row=0, column=1, sticky="w")
        ttk.Radiobutton(frame_alta, text="Ingreso", variable=self.tipo_var, value="ingreso").grid(row=0, column=2, sticky="w")

        # Categoría
        tk.Label(frame_alta, text="Categoría:").grid(row=1, column=0, sticky="w")
        self.categoria_var = tk.StringVar()
        categorias = ["Alimentación", "Transporte", "Vivienda", "Salud", "Educación", "Entretenimiento", "Otros"]
        self.categoria_combo = ttk.Combobox(frame_alta, textvariable=self.categoria_var, values=categorias, width=20)
        self.categoria_combo.grid(row=1, column=1, columnspan=2, sticky="w")
        self.categoria_combo.set("Alimentación")

        # Concepto
        tk.Label(frame_alta, text="Concepto:").grid(row=2, column=0, sticky="w")
        self.concepto_entry = tk.Entry(frame_alta, width=40)
        self.concepto_entry.grid(row=2, column=1, columnspan=2, sticky="w")

        # Monto
        tk.Label(frame_alta, text="Monto (€):").grid(row=3, column=0, sticky="w")
        self.monto_entry = tk.Entry(frame_alta, width=15)
        self.monto_entry.grid(row=3, column=1, sticky="w")

        # Fecha (por defecto hoy)
        tk.Label(frame_alta, text="Fecha (YYYY-MM-DD):").grid(row=4, column=0, sticky="w")
        self.fecha_entry = tk.Entry(frame_alta, width=15)
        self.fecha_entry.grid(row=4, column=1, sticky="w")
        self.fecha_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

        # Botón agregar
        ttk.Button(frame_alta, text="Agregar movimiento", command=self.agregar).grid(row=5, column=0, columnspan=3, pady=5)

        # ----- Frame resumen mensual -----
        frame_resumen = tk.LabelFrame(root, text="Resumen del mes", padx=10, pady=10)
        frame_resumen.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_resumen, text="Mes (1-12):").grid(row=0, column=0, sticky="w")
        self.mes_entry = tk.Entry(frame_resumen, width=5)
        self.mes_entry.grid(row=0, column=1, sticky="w")
        self.mes_entry.insert(0, datetime.now().month)

        tk.Label(frame_resumen, text="Año:").grid(row=0, column=2, sticky="w")
        self.anio_entry = tk.Entry(frame_resumen, width=6)
        self.anio_entry.grid(row=0, column=3, sticky="w")
        self.anio_entry.insert(0, datetime.now().year)

        ttk.Button(frame_resumen, text="Calcular resumen", command=self.mostrar_resumen).grid(row=0, column=4, padx=5)

        self.label_resumen = tk.Label(frame_resumen, text="Gastos: 0.00 € | Ingresos: 0.00 € | Balance: 0.00 €")
        self.label_resumen.grid(row=1, column=0, columnspan=5, pady=5)

        # ----- Tabla de movimientos -----
        frame_tabla = tk.LabelFrame(root, text="Todos los movimientos", padx=10, pady=10)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=5)

        self.tree = ttk.Treeview(frame_tabla, columns=("fecha", "tipo", "categoria", "concepto", "monto"), show="headings")
        self.tree.heading("fecha", text="Fecha")
        self.tree.heading("tipo", text="Tipo")
        self.tree.heading("categoria", text="Categoría")
        self.tree.heading("concepto", text="Concepto")
        self.tree.heading("monto", text="Monto (€)")
        self.tree.column("fecha", width=100)
        self.tree.column("tipo", width=70)
        self.tree.column("categoria", width=100)
        self.tree.column("concepto", width=200)
        self.tree.column("monto", width=100)
        self.tree.pack(fill="both", expand=True)

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        # Botón para eliminar movimiento seleccionado
        ttk.Button(frame_tabla, text="Eliminar seleccionado", command=self.eliminar_movimiento).pack(pady=5)

        # Cargar datos iniciales
        self.actualizar_tabla()
        self.mostrar_resumen()

    # -------------------------------------------------
    #  FUNCIONES DE LA INTERFAZ
    # -------------------------------------------------

    def agregar(self):
        tipo = self.tipo_var.get()
        categoria = self.categoria_var.get()
        concepto = self.concepto_entry.get().strip()
        monto_text = self.monto_entry.get().strip()
        fecha = self.fecha_entry.get().strip()

        if not concepto:
            messagebox.showerror("Error", "El concepto no puede estar vacío.")
            return
        try:
            monto = float(monto_text)
            if monto <= 0:
                messagebox.showerror("Error", "El monto debe ser mayor que 0.")
                return
        except:
            messagebox.showerror("Error", "Monto inválido. Usa números (ej: 12.50).")
            return

        # Validar fecha
        try:
            datetime.strptime(fecha, "%Y-%m-%d")
        except:
            messagebox.showerror("Error", "Fecha inválida. Usa formato YYYY-MM-DD.")
            return

        self.gestor.agregar_movimiento(tipo, categoria, concepto, monto, fecha)
        self.actualizar_tabla()
        self.mostrar_resumen()
        # Limpiar campos
        self.concepto_entry.delete(0, tk.END)
        self.monto_entry.delete(0, tk.END)
        self.fecha_entry.delete(0, tk.END)
        self.fecha_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        messagebox.showinfo("Éxito", "Movimiento guardado.")

    def actualizar_tabla(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for m in self.gestor.obtener_movimientos():
            self.tree.insert("", "end", values=(
                m["fecha"],
                "💰" if m["tipo"] == "ingreso" else "💸",
                m["categoria"],
                m["concepto"],
                f"{m['monto']:.2f}"
            ))

    def mostrar_resumen(self):
        try:
            mes = int(self.mes_entry.get().strip())
            anio = int(self.anio_entry.get().strip())
            if mes < 1 or mes > 12:
                raise ValueError
        except:
            messagebox.showerror("Error", "Mes (1-12) y año válidos.")
            return
        gastos, ingresos, balance = self.gestor.resumen_mes(mes, anio)
        self.label_resumen.config(
            text=f"Gastos: {gastos:.2f} € | Ingresos: {ingresos:.2f} € | Balance: {balance:.2f} €"
        )

    def eliminar_movimiento(self):
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Sin selección", "Selecciona un movimiento de la lista.")
            return
        # Obtener la fecha del elemento seleccionado (primer campo) para identificar el movimiento exacto
        item = seleccion[0]
        valores = self.tree.item(item, "values")
        fecha = valores[0]
        concepto = valores[3]
        monto = float(valores[4])
        # Buscar y eliminar el movimiento (coincidencia exacta: fecha, concepto y monto)
        movimientos = self.gestor.datos["movimientos"]
        for i, m in enumerate(movimientos):
            if m["fecha"] == fecha and m["concepto"] == concepto and abs(m["monto"] - monto) < 0.01:
                del movimientos[i]
                self.gestor.guardar_datos()
                self.actualizar_tabla()
                self.mostrar_resumen()
                messagebox.showinfo("Eliminado", "Movimiento eliminado correctamente.")
                return
        messagebox.showerror("Error", "No se pudo eliminar el movimiento.")

# =====================================================
#  EJECUCIÓN
# =====================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = AppGastos(root)
    root.mainloop()