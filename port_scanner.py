"""
Escáner de Puertos y Servicios
Escanea una IP o dominio en busca de puertos abiertos e identifica servicios comunes.
Usa multihilo para un escaneo rápido.
"""

import socket
import threading
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import time

# ============================================================
#  DICCIONARIO DE SERVICIOS COMUNES
# ============================================================

PUERTOS_SERVICIOS = {
    20: "FTP (datos)",
    21: "FTP (control)",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    111: "RPCbind",
    135: "RPC",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    993: "IMAPS",
    995: "POP3S",
    1433: "MSSQL",
    1521: "Oracle DB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    6379: "Redis",
    8080: "HTTP Proxy",
    8443: "HTTPS Alt",
    27017: "MongoDB",
}

# ============================================================
#  FUNCIONES DE ESCANEO
# ============================================================

def escanear_puerto(ip, puerto, timeout=1.0):
    """
    Intenta conectar a un puerto específico.
    Retorna True si está abierto, False en caso contrario.
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        resultado = sock.connect_ex((ip, puerto))
        sock.close()
        return resultado == 0
    except:
        return False

def escanear_rango(ip, puerto_inicio, puerto_fin, timeout=1.0, callback=None):
    """
    Escanea un rango de puertos usando multihilo.
    callback se ejecuta por cada puerto escaneado con (puerto, abierto, servicio).
    """
    def escanear(puerto):
        abierto = escanear_puerto(ip, puerto, timeout)
        servicio = PUERTOS_SERVICIOS.get(puerto, "Desconocido")
        if callback:
            callback(puerto, abierto, servicio)
    
    hilos = []
    for puerto in range(puerto_inicio, puerto_fin + 1):
        hilo = threading.Thread(target=escanear, args=(puerto,))
        hilo.daemon = True
        hilo.start()
        hilos.append(hilo)
    
    # Esperar a que terminen todos
    for hilo in hilos:
        hilo.join()

def obtener_ip(dominio):
    """Resuelve un dominio a su dirección IP."""
    try:
        return socket.gethostbyname(dominio)
    except:
        return None

# ============================================================
#  INTERFAZ GRÁFICA
# ============================================================

class PortScannerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🖥️ Escáner de Puertos")
        self.root.geometry("750x600")
        self.root.minsize(650, 500)
        self.root.configure(bg="#f0f8ff")

        # Estilo
        self.font_titulo = ("Segoe UI", 16, "bold")
        self.font_subtitulo = ("Segoe UI", 11)
        self.font_boton = ("Segoe UI", 10, "bold")

        self.crear_widgets()

    def crear_widgets(self):
        # ---- Título ----
        tk.Label(self.root, text="🖥️ Escáner de Puertos y Servicios",
                 font=self.font_titulo, bg="#f0f8ff", fg="#2c3e50").pack(pady=10)

        # ---- Frame de configuración ----
        frame_config = tk.LabelFrame(self.root, text="Configuración del escaneo",
                                     font=self.font_subtitulo, bg="#e8f4fd",
                                     fg="#1a5276", padx=10, pady=10, relief=tk.GROOVE, bd=2)
        frame_config.pack(fill="x", padx=20, pady=5)

        # IP/Dominio
        tk.Label(frame_config, text="IP o Dominio:", bg="#e8f4fd", fg="#2c3e50",
                 font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w", pady=2)
        self.entry_ip = tk.Entry(frame_config, width=25, bg="white", fg="#2c3e50",
                                 relief=tk.FLAT)
        self.entry_ip.grid(row=0, column=1, padx=5, pady=2)
        self.entry_ip.insert(0, "localhost")

        # Rango de puertos
        tk.Label(frame_config, text="Puerto inicial:", bg="#e8f4fd", fg="#2c3e50",
                 font=("Segoe UI", 10)).grid(row=1, column=0, sticky="w", pady=2)
        self.entry_puerto_inicio = tk.Entry(frame_config, width=8, bg="white",
                                            fg="#2c3e50", relief=tk.FLAT)
        self.entry_puerto_inicio.grid(row=1, column=1, padx=5, pady=2, sticky="w")
        self.entry_puerto_inicio.insert(0, "1")

        tk.Label(frame_config, text="Puerto final:", bg="#e8f4fd", fg="#2c3e50",
                 font=("Segoe UI", 10)).grid(row=1, column=2, sticky="w", pady=2)
        self.entry_puerto_fin = tk.Entry(frame_config, width=8, bg="white",
                                         fg="#2c3e50", relief=tk.FLAT)
        self.entry_puerto_fin.grid(row=1, column=3, padx=5, pady=2, sticky="w")
        self.entry_puerto_fin.insert(0, "1024")

        # Timeout
        tk.Label(frame_config, text="Timeout (seg):", bg="#e8f4fd", fg="#2c3e50",
                 font=("Segoe UI", 10)).grid(row=2, column=0, sticky="w", pady=2)
        self.entry_timeout = tk.Entry(frame_config, width=8, bg="white",
                                      fg="#2c3e50", relief=tk.FLAT)
        self.entry_timeout.grid(row=2, column=1, padx=5, pady=2, sticky="w")
        self.entry_timeout.insert(0, "1.0")

        # Botón escanear
        self.btn_escanear = tk.Button(frame_config, text="🔍 Iniciar escaneo",
                                      command=self.iniciar_escaneo,
                                      bg="#3498db", fg="white", font=self.font_boton,
                                      cursor="hand2", relief=tk.RAISED, bd=3, padx=15)
        self.btn_escanear.grid(row=2, column=2, columnspan=2, padx=5, pady=2)
        self.btn_escanear.bind("<Enter>", lambda e: self.btn_escanear.config(bg="#2980b9"))
        self.btn_escanear.bind("<Leave>", lambda e: self.btn_escanear.config(bg="#3498db"))

        # Barra de progreso
        self.progress = ttk.Progressbar(frame_config, mode='determinate', length=300)
        self.progress.grid(row=3, column=0, columnspan=4, pady=5, sticky="ew")

        # Etiqueta de estado
        self.label_estado = tk.Label(frame_config, text="Listo", bg="#e8f4fd",
                                     fg="#2c3e50", font=("Segoe UI", 9))
        self.label_estado.grid(row=4, column=0, columnspan=4, pady=2)

        # ---- Frame de resultados ----
        frame_resultados = tk.LabelFrame(self.root, text="📋 Puertos abiertos encontrados",
                                         font=self.font_subtitulo, bg="#fdf2e9",
                                         fg="#7d6608", padx=10, pady=10, relief=tk.GROOVE, bd=2)
        frame_resultados.pack(fill="both", expand=True, padx=20, pady=5)

        self.text_resultados = scrolledtext.ScrolledText(frame_resultados, wrap=tk.WORD,
                                                         bg="#fef9e7", fg="#2c3e50",
                                                         font=("Consolas", 10), height=12)
        self.text_resultados.pack(fill="both", expand=True)

        # ---- Botones de acción ----
        frame_acciones = tk.Frame(frame_resultados, bg="#fdf2e9")
        frame_acciones.pack(fill="x", pady=5)

        self.btn_copiar = tk.Button(frame_acciones, text="📋 Copiar resultados",
                                    command=self.copiar_resultados,
                                    bg="#1abc9c", fg="white", font=self.font_boton,
                                    cursor="hand2", relief=tk.RAISED, bd=3, padx=10)
        self.btn_copiar.pack(side="left", padx=5)
        self.btn_copiar.bind("<Enter>", lambda e: self.btn_copiar.config(bg="#16a085"))
        self.btn_copiar.bind("<Leave>", lambda e: self.btn_copiar.config(bg="#1abc9c"))

        self.btn_limpiar = tk.Button(frame_acciones, text="🧹 Limpiar",
                                     command=self.limpiar_resultados,
                                     bg="#e74c3c", fg="white", font=self.font_boton,
                                     cursor="hand2", relief=tk.RAISED, bd=3, padx=10)
        self.btn_limpiar.pack(side="left", padx=5)
        self.btn_limpiar.bind("<Enter>", lambda e: self.btn_limpiar.config(bg="#c0392b"))
        self.btn_limpiar.bind("<Leave>", lambda e: self.btn_limpiar.config(bg="#e74c3c"))

        # ---- Variables de estado ----
        self.escaneando = False

    # ============================================================
    #  FUNCIONES DE LA INTERFAZ
    # ============================================================

    def iniciar_escaneo(self):
        if self.escaneando:
            messagebox.showwarning("Escaneo en curso", "Ya hay un escaneo en ejecución.")
            return

        # Validar entrada
        ip = self.entry_ip.get().strip()
        if not ip:
            messagebox.showerror("Error", "Ingresa una IP o dominio.")
            return

        try:
            puerto_inicio = int(self.entry_puerto_inicio.get().strip())
            puerto_fin = int(self.entry_puerto_fin.get().strip())
            if puerto_inicio < 1 or puerto_fin > 65535 or puerto_inicio > puerto_fin:
                raise ValueError
        except:
            messagebox.showerror("Error", "Rango de puertos inválido (1-65535, inicio <= fin).")
            return

        try:
            timeout = float(self.entry_timeout.get().strip())
            if timeout <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Timeout debe ser un número positivo (ej: 1.0).")
            return

        # Resolver IP
        ip_resuelta = obtener_ip(ip)
        if not ip_resuelta:
            messagebox.showerror("Error", f"No se pudo resolver el dominio '{ip}'.")
            return

        self.limpiar_resultados()
        self.text_resultados.insert(tk.END, f"🌐 Escaneando: {ip} ({ip_resuelta})\n")
        self.text_resultados.insert(tk.END, f"📡 Rango: {puerto_inicio} - {puerto_fin}\n")
        self.text_resultados.insert(tk.END, f"⏱️ Timeout: {timeout}s\n")
        self.text_resultados.insert(tk.END, "-" * 50 + "\n")
        self.text_resultados.see(tk.END)

        # Deshabilitar botón y preparar progreso
        self.btn_escanear.config(state="disabled")
        self.escaneando = True
        self.progress['maximum'] = puerto_fin - puerto_inicio + 1
        self.progress['value'] = 0
        self.label_estado.config(text="Escaneando...")

        # Iniciar escaneo en hilo
        def callback(puerto, abierto, servicio):
            self.root.after(0, self.actualizar_resultado, puerto, abierto, servicio)

        def finalizar():
            self.root.after(0, self.finalizar_escaneo)

        def tarea():
            escanear_rango(ip_resuelta, puerto_inicio, puerto_fin, timeout, callback)
            finalizar()

        threading.Thread(target=tarea, daemon=True).start()

    def actualizar_resultado(self, puerto, abierto, servicio):
        self.progress['value'] += 1
        if abierto:
            self.text_resultados.insert(tk.END, f"✅ Puerto {puerto} ABIERTO - {servicio}\n")
        else:
            self.text_resultados.insert(tk.END, f"❌ Puerto {puerto} cerrado\n")
        self.text_resultados.see(tk.END)

    def finalizar_escaneo(self):
        self.btn_escanear.config(state="normal")
        self.escaneando = False
        self.label_estado.config(text="✅ Escaneo completado.")
        self.text_resultados.insert(tk.END, "\n" + "=" * 50 + "\n")
        self.text_resultados.insert(tk.END, "🏁 Escaneo finalizado.\n")
        self.text_resultados.see(tk.END)

    def copiar_resultados(self):
        contenido = self.text_resultados.get(1.0, tk.END).strip()
        if contenido:
            self.root.clipboard_clear()
            self.root.clipboard_append(contenido)
            self.root.update()
            messagebox.showinfo("Copiado", "Resultados copiados al portapapeles.")
        else:
            messagebox.showwarning("Sin resultados", "No hay resultados para copiar.")

    def limpiar_resultados(self):
        self.text_resultados.delete(1.0, tk.END)
        self.progress['value'] = 0
        self.label_estado.config(text="Listo")

# ============================================================
#  EJECUCIÓN
# ============================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = PortScannerApp(root)
    root.mainloop()