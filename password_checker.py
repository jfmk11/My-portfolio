"""
Comprobador de Contraseñas Filtradas (Have I Been Pwned)
Consulta la API de HIBP usando el método de k-anonimato.
Nunca envía la contraseña completa, solo los primeros 5 caracteres del hash SHA-1.
"""

import hashlib
import requests
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading

# ============================================================
#  FUNCIONES DE CONSULTA A LA API
# ============================================================

def verificar_contrasena(contrasena: str):
    """
    Verifica si una contraseña ha sido filtrada usando la API de HIBP.
    Retorna (filtrada, veces) donde filtrada es bool y veces es el número de ocurrencias.
    """
    # Calcular SHA-1 de la contraseña
    sha1 = hashlib.sha1(contrasena.encode('utf-8')).hexdigest().upper()
    prefix = sha1[:5]
    suffix = sha1[5:]

    try:
        # Consultar la API con el prefijo
        url = f"https://api.pwnedpasswords.com/range/{prefix}"
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            return None, None  # Error

        # Buscar el sufijo en la respuesta
        for line in response.text.splitlines():
            if line.startswith(suffix):
                veces = int(line.split(':')[1])
                return True, veces
        return False, 0
    except:
        return None, None

def verificar_archivo(ruta_archivo, callback_por_linea, callback_final):
    """
    Verifica todas las contraseñas en un archivo (una por línea).
    callback_por_linea se ejecuta por cada contraseña procesada.
    callback_final se ejecuta al terminar.
    """
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as f:
            lineas = [linea.strip() for linea in f if linea.strip()]
        
        total = len(lineas)
        resultados = []
        
        for i, contrasena in enumerate(lineas, 1):
            filtrada, veces = verificar_contrasena(contrasena)
            resultados.append((contrasena, filtrada, veces))
            callback_por_linea(i, total, contrasena, filtrada, veces)
        
        callback_final(resultados)
    except Exception as e:
        callback_final(None, str(e))

# ============================================================
#  INTERFAZ GRÁFICA
# ============================================================

class PasswordCheckerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔍 Comprobador de Contraseñas Filtradas")
        self.root.geometry("700x550")
        self.root.minsize(600, 400)
        self.root.configure(bg="#f0f8ff")

        # Estilo moderno
        self.font_titulo = ("Segoe UI", 16, "bold")
        self.font_subtitulo = ("Segoe UI", 11)
        self.font_boton = ("Segoe UI", 10, "bold")

        self.crear_widgets()

    def crear_widgets(self):
        # ---- Título ----
        tk.Label(self.root, text="🔍 Comprobador de Contraseñas Filtradas",
                 font=self.font_titulo, bg="#f0f8ff", fg="#2c3e50").pack(pady=10)

        # ---- Frame de entrada individual ----
        frame_individual = tk.LabelFrame(self.root, text="Verificar una contraseña",
                                         font=self.font_subtitulo, bg="#e8f4fd",
                                         fg="#1a5276", padx=10, pady=10, relief=tk.GROOVE, bd=2)
        frame_individual.pack(fill="x", padx=20, pady=5)

        tk.Label(frame_individual, text="Contraseña:", bg="#e8f4fd", fg="#2c3e50",
                 font=("Segoe UI", 10)).pack(anchor="w")
        self.entry_password = tk.Entry(frame_individual, width=40, show="*",
                                       bg="white", fg="#2c3e50", relief=tk.FLAT)
        self.entry_password.pack(side="left", padx=5, pady=5, fill="x", expand=True)

        self.btn_mostrar = tk.Button(frame_individual, text="👁️", command=self.toggle_mostrar,
                                     bg="#f39c12", fg="white", cursor="hand2", relief=tk.RAISED, bd=2)
        self.btn_mostrar.pack(side="left", padx=5)

        self.btn_verificar = tk.Button(frame_individual, text="🔍 Verificar",
                                       command=self.verificar_individual,
                                       bg="#3498db", fg="white", font=self.font_boton,
                                       cursor="hand2", relief=tk.RAISED, bd=3, padx=10)
        self.btn_verificar.pack(side="left", padx=5)
        self.btn_verificar.bind("<Enter>", lambda e: self.btn_verificar.config(bg="#2980b9"))
        self.btn_verificar.bind("<Leave>", lambda e: self.btn_verificar.config(bg="#3498db"))

        # ---- Botón para copiar resultado ----
        self.btn_copiar = tk.Button(frame_individual, text="📋 Copiar resultado",
                                    command=self.copiar_resultado,
                                    bg="#1abc9c", fg="white", font=self.font_boton,
                                    cursor="hand2", relief=tk.RAISED, bd=3, padx=10)
        self.btn_copiar.pack(side="left", padx=5)
        self.btn_copiar.bind("<Enter>", lambda e: self.btn_copiar.config(bg="#16a085"))
        self.btn_copiar.bind("<Leave>", lambda e: self.btn_copiar.config(bg="#1abc9c"))

        # ---- Etiqueta de resultado individual ----
        self.label_resultado = tk.Label(frame_individual, text="", bg="#e8f4fd", fg="#2c3e50",
                                        font=("Segoe UI", 10, "italic"), anchor="w")
        self.label_resultado.pack(fill="x", pady=5)

        # ---- Frame de carga de archivo ----
        frame_archivo = tk.LabelFrame(self.root, text="Verificar múltiples contraseñas (archivo)",
                                      font=self.font_subtitulo, bg="#fdf2e9",
                                      fg="#7d6608", padx=10, pady=10, relief=tk.GROOVE, bd=2)
        frame_archivo.pack(fill="x", padx=20, pady=5)

        self.btn_cargar = tk.Button(frame_archivo, text="📂 Cargar archivo (una contraseña por línea)",
                                    command=self.cargar_archivo,
                                    bg="#e67e22", fg="white", font=self.font_boton,
                                    cursor="hand2", relief=tk.RAISED, bd=3, padx=10)
        self.btn_cargar.pack(side="left", padx=5)
        self.btn_cargar.bind("<Enter>", lambda e: self.btn_cargar.config(bg="#ca6f1e"))
        self.btn_cargar.bind("<Leave>", lambda e: self.btn_cargar.config(bg="#e67e22"))

        self.btn_verificar_archivo = tk.Button(frame_archivo, text="▶️ Verificar todas",
                                                command=self.verificar_archivo,
                                                bg="#2ecc71", fg="white", font=self.font_boton,
                                                cursor="hand2", relief=tk.RAISED, bd=3, padx=10,
                                                state="disabled")
        self.btn_verificar_archivo.pack(side="left", padx=5)
        self.btn_verificar_archivo.bind("<Enter>", lambda e: self.btn_verificar_archivo.config(bg="#27ae60"))
        self.btn_verificar_archivo.bind("<Leave>", lambda e: self.btn_verificar_archivo.config(bg="#2ecc71"))

        # Barra de progreso y estado
        self.progress = ttk.Progressbar(frame_archivo, mode='determinate', length=200)
        self.progress.pack(side="left", padx=10, fill="x", expand=True)

        self.label_estado = tk.Label(frame_archivo, text="", bg="#fdf2e9", fg="#2c3e50",
                                     font=("Segoe UI", 9))
        self.label_estado.pack(side="left", padx=5)

        # ---- Frame de resultados ----
        frame_resultados = tk.LabelFrame(self.root, text="📋 Resultados detallados",
                                         font=self.font_subtitulo, bg="#eafaf1",
                                         fg="#1a7a3a", padx=10, pady=10, relief=tk.GROOVE, bd=2)
        frame_resultados.pack(fill="both", expand=True, padx=20, pady=5)

        self.text_resultados = scrolledtext.ScrolledText(frame_resultados, wrap=tk.WORD,
                                                         bg="#fef9e7", fg="#2c3e50",
                                                         font=("Consolas", 9), height=8)
        self.text_resultados.pack(fill="both", expand=True)

        # ---- Botón limpiar ----
        self.btn_limpiar = tk.Button(frame_resultados, text="🧹 Limpiar resultados",
                                     command=self.limpiar_resultados,
                                     bg="#e74c3c", fg="white", font=self.font_boton,
                                     cursor="hand2", relief=tk.RAISED, bd=3, padx=10)
        self.btn_limpiar.pack(pady=5)

        # ---- Variables de estado ----
        self.ruta_archivo = None
        self.ultimo_resultado = ""
        self.mostrar = False

    # ============================================================
    #  FUNCIONES DE LA INTERFAZ
    # ============================================================

    def toggle_mostrar(self):
        self.mostrar = not self.mostrar
        self.entry_password.config(show="" if self.mostrar else "*")
        self.btn_mostrar.config(text="🙈" if self.mostrar else "👁️")

    def copiar_resultado(self):
        if self.ultimo_resultado:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.ultimo_resultado)
            self.root.update()
            messagebox.showinfo("Copiado", "Resultado copiado al portapapeles.")
        else:
            messagebox.showwarning("Sin resultado", "No hay resultado para copiar.")

    def verificar_individual(self):
        contrasena = self.entry_password.get().strip()
        if not contrasena:
            messagebox.showerror("Error", "Ingresa una contraseña.")
            return

        self.label_resultado.config(text="⏳ Verificando...")
        self.btn_verificar.config(state="disabled")
        self.root.update()

        # Ejecutar en hilo para no bloquear la interfaz
        def tarea():
            filtrada, veces = verificar_contrasena(contrasena)
            self.root.after(0, self.mostrar_resultado_individual, contrasena, filtrada, veces)

        threading.Thread(target=tarea, daemon=True).start()

    def mostrar_resultado_individual(self, contrasena, filtrada, veces):
        self.btn_verificar.config(state="normal")
        if filtrada is None:
            self.label_resultado.config(text="❌ Error al consultar la API. Verifica tu conexión.")
            self.ultimo_resultado = "Error de conexión"
        elif filtrada:
            mensaje = f"⚠️ ¡La contraseña '{contrasena}' ha aparecido en {veces} filtraciones! Cámbiala inmediatamente."
            self.label_resultado.config(text=mensaje, fg="#c0392b")
            self.ultimo_resultado = mensaje
            self.text_resultados.insert(tk.END, f"🔴 {contrasena}: Filtrada ({veces} veces)\n")
        else:
            mensaje = f"✅ La contraseña '{contrasena}' no ha sido filtrada. ¡Está segura!"
            self.label_resultado.config(text=mensaje, fg="#1a7a3a")
            self.ultimo_resultado = mensaje
            self.text_resultados.insert(tk.END, f"🟢 {contrasena}: No filtrada\n")
        self.text_resultados.see(tk.END)

    def cargar_archivo(self):
        ruta = filedialog.askopenfilename(
            title="Seleccionar archivo con contraseñas",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        )
        if ruta:
            self.ruta_archivo = ruta
            self.btn_verificar_archivo.config(state="normal")
            self.label_estado.config(text=f"📂 {ruta.split('/')[-1]}")
            # Contar líneas no vacías
            try:
                with open(ruta, 'r', encoding='utf-8') as f:
                    lineas = [l for l in f.read().splitlines() if l.strip()]
                self.progress['maximum'] = len(lineas)
            except:
                self.progress['maximum'] = 1
        else:
            self.ruta_archivo = None
            self.btn_verificar_archivo.config(state="disabled")
            self.label_estado.config(text="")

    def verificar_archivo(self):
        if not self.ruta_archivo:
            messagebox.showerror("Error", "Carga un archivo primero.")
            return

        self.btn_verificar_archivo.config(state="disabled")
        self.progress['value'] = 0
        self.text_resultados.insert(tk.END, "📋 Procesando archivo...\n")
        self.text_resultados.see(tk.END)
        self.root.update()

        def callback_por_linea(i, total, contrasena, filtrada, veces):
            self.root.after(0, self.actualizar_progreso, i, total, contrasena, filtrada, veces)

        def callback_final(resultados, error=None):
            self.root.after(0, self.finalizar_archivo, resultados, error)

        threading.Thread(target=verificar_archivo,
                         args=(self.ruta_archivo, callback_por_linea, callback_final),
                         daemon=True).start()

    def actualizar_progreso(self, i, total, contrasena, filtrada, veces):
        self.progress['value'] = i
        self.label_estado.config(text=f"Procesando {i}/{total}...")
        if filtrada is True:
            self.text_resultados.insert(tk.END, f"🔴 {contrasena}: Filtrada ({veces} veces)\n")
        elif filtrada is False:
            self.text_resultados.insert(tk.END, f"🟢 {contrasena}: No filtrada\n")
        else:
            self.text_resultados.insert(tk.END, f"⚪ {contrasena}: Error en consulta\n")
        self.text_resultados.see(tk.END)

    def finalizar_archivo(self, resultados, error=None):
        self.btn_verificar_archivo.config(state="normal")
        self.progress['value'] = 0
        if error:
            self.label_estado.config(text="❌ Error procesando archivo")
            self.text_resultados.insert(tk.END, f"\n❌ Error: {error}\n")
        else:
            total = len(resultados)
            filtradas = sum(1 for _, f, _ in resultados if f is True)
            self.label_estado.config(text=f"✅ Completado: {filtradas} filtradas de {total}")
            self.text_resultados.insert(tk.END, f"\n📊 Resumen: {filtradas} filtradas, {total - filtradas} seguras\n")
        self.text_resultados.see(tk.END)

    def limpiar_resultados(self):
        self.text_resultados.delete(1.0, tk.END)
        self.label_resultado.config(text="")
        self.ultimo_resultado = ""
        self.progress['value'] = 0
        self.label_estado.config(text="")

# ============================================================
#  EJECUCIÓN
# ============================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordCheckerApp(root)
    root.mainloop()