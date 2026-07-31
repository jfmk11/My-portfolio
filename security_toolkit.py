"""
🛡️ Security Toolkit – Suite de Ciberseguridad Personal
Incluye: Escáner de Puertos, Comprobador de Contraseñas, Headers HTTP,
         Integridad de Archivos, Detector de Phishing, Monitor con Alertas por Correo.
"""

import os
import socket
import threading
import hashlib
import requests
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import time
import re
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import Header
import json
import datetime

# ============================================================
#  CONSTANTES Y DICCIONARIOS
# ============================================================

PUERTOS_SERVICIOS = {
    20: "FTP (datos)", 21: "FTP (control)", 22: "SSH", 23: "Telnet",
    25: "SMTP", 53: "DNS", 80: "HTTP", 110: "POP3", 111: "RPCbind",
    135: "RPC", 139: "NetBIOS", 143: "IMAP", 443: "HTTPS", 445: "SMB",
    993: "IMAPS", 995: "POP3S", 1433: "MSSQL", 1521: "Oracle DB",
    3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL", 5900: "VNC",
    6379: "Redis", 8080: "HTTP Proxy", 8443: "HTTPS Alt", 27017: "MongoDB"
}

HEADERS_SEGURIDAD = {
    "Strict-Transport-Security": "HSTS: fuerza HTTPS",
    "X-Frame-Options": "Protege contra clickjacking",
    "X-Content-Type-Options": "Evita MIME sniffing",
    "Content-Security-Policy": "CSP: controla recursos cargados",
    "X-XSS-Protection": "Protección XSS (obsoleto, pero aún presente)",
    "Referrer-Policy": "Controla información de referencia",
}

# ============================================================
#  HERRAMIENTA 1: ESCÁNER DE PUERTOS
# ============================================================

def escanear_puerto(ip, puerto, timeout=1.0):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        resultado = sock.connect_ex((ip, puerto))
        sock.close()
        return resultado == 0
    except:
        return False

def escanear_rango(ip, inicio, fin, timeout=1.0, callback=None):
    def tarea(puerto):
        abierto = escanear_puerto(ip, puerto, timeout)
        servicio = PUERTOS_SERVICIOS.get(puerto, "Desconocido")
        if callback:
            callback(puerto, abierto, servicio)
    hilos = []
    for puerto in range(inicio, fin+1):
        h = threading.Thread(target=tarea, args=(puerto,))
        h.daemon = True
        h.start()
        hilos.append(h)
    for h in hilos:
        h.join()

# ============================================================
#  HERRAMIENTA 2: COMPROBADOR DE CONTRASEÑAS (HIBP)
# ============================================================

def verificar_contrasena(contrasena):
    sha1 = hashlib.sha1(contrasena.encode('utf-8')).hexdigest().upper()
    prefix = sha1[:5]
    suffix = sha1[5:]
    try:
        url = f"https://api.pwnedpasswords.com/range/{prefix}"
        r = requests.get(url, timeout=10)
        if r.status_code != 200:
            return None, None
        for line in r.text.splitlines():
            if line.startswith(suffix):
                veces = int(line.split(':')[1])
                return True, veces
        return False, 0
    except:
        return None, None

# ============================================================
#  HERRAMIENTA 3: VERIFICADOR DE HEADERS HTTP
# ============================================================

def verificar_headers(url):
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    try:
        r = requests.get(url, timeout=10, allow_redirects=True)
        headers = r.headers
        resultados = {}
        for h, desc in HEADERS_SEGURIDAD.items():
            valor = headers.get(h, 'No presente')
            resultados[h] = (valor, desc)
        return resultados, r.status_code
    except:
        return None, None

# ============================================================
#  HERRAMIENTA 4: ANALIZADOR DE INTEGRIDAD DE ARCHIVOS
# ============================================================

def calcular_hash(ruta, algoritmo='sha256'):
    try:
        hash_func = hashlib.new(algoritmo)
        with open(ruta, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                hash_func.update(chunk)
        return hash_func.hexdigest()
    except:
        return None

def escanear_carpeta(carpeta, callback=None):
    resultados = {}
    for raiz, dirs, archivos in os.walk(carpeta):
        for archivo in archivos:
            ruta = os.path.join(raiz, archivo)
            # Ignorar archivos de sistema y temporales (opcional)
            if archivo.startswith('.'):
                continue
            hash_val = calcular_hash(ruta)
            resultados[ruta] = hash_val
            if callback:
                callback(ruta, hash_val)
    return resultados

def comparar_integridad(base_datos, carpeta_actual, callback=None):
    cambios = {'nuevos': [], 'modificados': [], 'eliminados': []}
    actual = escanear_carpeta(carpeta_actual, callback)
    for ruta, hash_actual in actual.items():
        if ruta not in base_datos:
            cambios['nuevos'].append(ruta)
        elif base_datos[ruta] != hash_actual:
            cambios['modificados'].append(ruta)
    for ruta in base_datos:
        if ruta not in actual:
            cambios['eliminados'].append(ruta)
    return cambios

# ============================================================
#  HERRAMIENTA 5: DETECTOR DE PHISHING EN URLS
# ============================================================

def detectar_phishing(url):
    sospechoso = False
    razones = []
    if re.match(r'https?://\d+\.\d+\.\d+\.\d+', url):
        sospechoso = True
        razones.append("La URL usa una dirección IP en lugar de un dominio.")
    if not url.startswith('https://'):
        sospechoso = True
        razones.append("La URL no usa HTTPS (conexión no cifrada).")
    if '@' in url:
        sospechoso = True
        razones.append("La URL contiene '@', que puede ser una técnica de engaño.")
    dominios_sospechosos = ['bit.ly', 'tinyurl', 'goo.gl', 'ow.ly', 'is.gd']
    for d in dominios_sospechosos:
        if d in url.lower():
            sospechoso = True
            razones.append(f"La URL usa un acortador de enlaces ({d}).")
    if len(url) > 100:
        sospechoso = True
        razones.append("La URL es muy larga, puede ocultar el dominio real.")
    return sospechoso, razones

# ============================================================
#  HERRAMIENTA 6: MONITOR DE INTEGRIDAD CON ALERTAS POR CORREO
# ============================================================

def enviar_alerta_correo(destinatario, remitente, password, smtp_server, smtp_port, asunto, cuerpo):
    """Envía un correo electrónico con la alerta."""
    try:
        msg = MIMEMultipart()
        msg['From'] = remitente
        msg['To'] = destinatario
        msg['Subject'] = Header(asunto, 'utf-8')
        msg.attach(MIMEText(cuerpo, 'plain', 'utf-8'))

        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(remitente, password)
        server.sendmail(remitente, destinatario, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        return str(e)

def monitorizar_carpeta(carpeta, base_datos, config_correo, callback_estado):
    """
    Escanea la carpeta y compara con la base de datos.
    Si hay cambios, envía un correo y actualiza la base de datos.
    """
    def tarea():
        try:
            callback_estado("🔍 Escaneando carpeta...")
            cambios = comparar_integridad(base_datos, carpeta)
            if not any(cambios.values()):
                callback_estado("✅ No se detectaron cambios.")
                return

            # Construir mensaje de alerta
            mensaje = f"⚠️ ALERTA DE INTEGRIDAD - {datetime.datetime.now()}\n\n"
            mensaje += f"Carpeta: {carpeta}\n\n"

            if cambios['nuevos']:
                mensaje += f"🆕 Archivos NUEVOS ({len(cambios['nuevos'])}):\n"
                for r in cambios['nuevos']:
                    mensaje += f"   + {os.path.basename(r)}\n"
                mensaje += "\n"

            if cambios['modificados']:
                mensaje += f"🔄 Archivos MODIFICADOS ({len(cambios['modificados'])}):\n"
                for r in cambios['modificados']:
                    mensaje += f"   ~ {os.path.basename(r)}\n"
                mensaje += "\n"

            if cambios['eliminados']:
                mensaje += f"🗑️ Archivos ELIMINADOS ({len(cambios['eliminados'])}):\n"
                for r in cambios['eliminados']:
                    mensaje += f"   - {os.path.basename(r)}\n"
                mensaje += "\n"

            # Enviar correo
            if config_correo and all(config_correo.values()):
                resultado = enviar_alerta_correo(
                    config_correo['destinatario'],
                    config_correo['remitente'],
                    config_correo['password'],
                    config_correo['smtp_server'],
                    int(config_correo['smtp_port']),
                    f"🚨 Alerta de Integridad - {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}",
                    mensaje
                )
                if resultado is True:
                    callback_estado("📧 Alerta enviada por correo.")
                else:
                    callback_estado(f"❌ Error al enviar correo: {resultado}")
            else:
                callback_estado("⚠️ Configuración de correo incompleta. No se envió alerta.")

            # Actualizar base de datos con el nuevo estado (opcional)
            # Aquí podrías guardar la nueva base de datos para futuras comparaciones.
            # Por simplicidad, mostramos los cambios pero no actualizamos automáticamente.
            # El usuario puede regenerar la base de datos manualmente.
            callback_estado("✅ Monitorización completada.")

        except Exception as e:
            callback_estado(f"❌ Error en monitorización: {e}")

    threading.Thread(target=tarea, daemon=True).start()

# ============================================================
#  CLASE PRINCIPAL DE LA SUITE (CON 6 PESTAÑAS)
# ============================================================

class SecurityToolkit:
    def __init__(self, root):
        self.root = root
        self.root.title("🛡️ Security Toolkit - Suite de Ciberseguridad")
        self.root.geometry("820x680")
        self.root.minsize(780, 600)
        self.root.configure(bg="#f0f8ff")

        self.font_titulo = ("Segoe UI", 14, "bold")
        self.font_sub = ("Segoe UI", 10)
        self.font_boton = ("Segoe UI", 9, "bold")

        self.crear_notebook()

    def crear_notebook(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Pestaña 1: Escáner de Puertos
        self.tab_puertos = tk.Frame(self.notebook, bg="#f0f8ff")
        self.notebook.add(self.tab_puertos, text="🖥️ Puertos")
        self.crear_tab_puertos()

        # Pestaña 2: Contraseñas filtradas
        self.tab_passwords = tk.Frame(self.notebook, bg="#f0f8ff")
        self.notebook.add(self.tab_passwords, text="🔑 Contraseñas")
        self.crear_tab_passwords()

        # Pestaña 3: Headers HTTP
        self.tab_headers = tk.Frame(self.notebook, bg="#f0f8ff")
        self.notebook.add(self.tab_headers, text="🌐 Headers HTTP")
        self.crear_tab_headers()

        # Pestaña 4: Integridad de archivos
        self.tab_integridad = tk.Frame(self.notebook, bg="#f0f8ff")
        self.notebook.add(self.tab_integridad, text="📁 Integridad")
        self.crear_tab_integridad()

        # Pestaña 5: Detector de Phishing
        self.tab_phishing = tk.Frame(self.notebook, bg="#f0f8ff")
        self.notebook.add(self.tab_phishing, text="🎣 Phishing")
        self.crear_tab_phishing()

        # Pestaña 6: Monitor con Alertas por Correo
        self.tab_monitor = tk.Frame(self.notebook, bg="#f0f8ff")
        self.notebook.add(self.tab_monitor, text="📧 Monitor")
        self.crear_tab_monitor()

    # ============================================================
    #  PESTAÑA 1: ESCÁNER DE PUERTOS
    # ============================================================

    def crear_tab_puertos(self):
        frame = self.tab_puertos
        tk.Label(frame, text="🔍 Escáner de Puertos", font=self.font_titulo,
                 bg="#f0f8ff", fg="#2c3e50").pack(pady=5)

        f_config = tk.LabelFrame(frame, text="Configuración", bg="#e8f4fd",
                                 fg="#1a5276", padx=10, pady=10)
        f_config.pack(fill="x", padx=10, pady=5)

        tk.Label(f_config, text="IP/Dominio:", bg="#e8f4fd").grid(row=0, column=0, sticky="w")
        self.entry_ip = tk.Entry(f_config, width=25, relief=tk.FLAT)
        self.entry_ip.grid(row=0, column=1, padx=5, pady=2)
        self.entry_ip.insert(0, "localhost")

        tk.Label(f_config, text="Puerto inicio:", bg="#e8f4fd").grid(row=1, column=0, sticky="w")
        self.entry_p_ini = tk.Entry(f_config, width=8, relief=tk.FLAT)
        self.entry_p_ini.grid(row=1, column=1, sticky="w", padx=5)
        self.entry_p_ini.insert(0, "1")

        tk.Label(f_config, text="Puerto fin:", bg="#e8f4fd").grid(row=1, column=2, sticky="w")
        self.entry_p_fin = tk.Entry(f_config, width=8, relief=tk.FLAT)
        self.entry_p_fin.grid(row=1, column=3, sticky="w", padx=5)
        self.entry_p_fin.insert(0, "1024")

        tk.Label(f_config, text="Timeout (seg):", bg="#e8f4fd").grid(row=2, column=0, sticky="w")
        self.entry_timeout = tk.Entry(f_config, width=8, relief=tk.FLAT)
        self.entry_timeout.grid(row=2, column=1, sticky="w", padx=5)
        self.entry_timeout.insert(0, "1.0")

        self.btn_scan = tk.Button(f_config, text="🔍 Escanear", command=self.iniciar_scan,
                                  bg="#3498db", fg="white", font=self.font_boton,
                                  cursor="hand2", relief=tk.RAISED, bd=3)
        self.btn_scan.grid(row=2, column=2, columnspan=2, padx=5)

        self.progress_scan = ttk.Progressbar(f_config, mode='determinate', length=300)
        self.progress_scan.grid(row=3, column=0, columnspan=4, pady=5, sticky="ew")

        self.label_estado_scan = tk.Label(f_config, text="Listo", bg="#e8f4fd", fg="#2c3e50")
        self.label_estado_scan.grid(row=4, column=0, columnspan=4)

        f_resultados = tk.LabelFrame(frame, text="Resultados", bg="#fdf2e9", fg="#7d6608")
        f_resultados.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.text_scan = scrolledtext.ScrolledText(f_resultados, wrap=tk.WORD,
                                                   bg="#fef9e7", fg="#2c3e50", font=("Consolas", 9))
        self.text_scan.pack(fill=tk.BOTH, expand=True)

        f_acciones = tk.Frame(f_resultados, bg="#fdf2e9")
        f_acciones.pack(fill="x")
        btn_copiar = tk.Button(f_acciones, text="📋 Copiar", command=lambda: self.copiar_texto(self.text_scan),
                               bg="#1abc9c", fg="white", font=self.font_boton, cursor="hand2")
        btn_copiar.pack(side="left", padx=5)
        btn_limpiar = tk.Button(f_acciones, text="🧹 Limpiar", command=lambda: self.limpiar_texto(self.text_scan),
                                bg="#e74c3c", fg="white", font=self.font_boton, cursor="hand2")
        btn_limpiar.pack(side="left", padx=5)

        self.scaneando = False

    def iniciar_scan(self):
        if self.scaneando:
            return
        ip = self.entry_ip.get().strip()
        if not ip:
            messagebox.showerror("Error", "Ingresa IP o dominio.")
            return
        try:
            ini = int(self.entry_p_ini.get())
            fin = int(self.entry_p_fin.get())
            if ini < 1 or fin > 65535 or ini > fin:
                raise ValueError
        except:
            messagebox.showerror("Error", "Rango inválido (1-65535).")
            return
        try:
            timeout = float(self.entry_timeout.get())
            if timeout <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Timeout debe ser > 0.")
            return

        ip_resuelta = socket.gethostbyname(ip)
        self.limpiar_texto(self.text_scan)
        self.text_scan.insert(tk.END, f"🌐 Escaneando: {ip} ({ip_resuelta})\n")
        self.text_scan.insert(tk.END, f"📡 Rango: {ini} - {fin}\n")
        self.text_scan.insert(tk.END, "-"*40 + "\n")
        self.text_scan.see(tk.END)

        self.btn_scan.config(state="disabled")
        self.scaneando = True
        self.progress_scan['maximum'] = fin - ini + 1
        self.progress_scan['value'] = 0
        self.label_estado_scan.config(text="Escaneando...")

        def callback(puerto, abierto, servicio):
            self.root.after(0, self.actualizar_scan, puerto, abierto, servicio)

        def finalizar():
            self.root.after(0, self.finalizar_scan)

        def tarea():
            escanear_rango(ip_resuelta, ini, fin, timeout, callback)
            finalizar()

        threading.Thread(target=tarea, daemon=True).start()

    def actualizar_scan(self, puerto, abierto, servicio):
        self.progress_scan['value'] += 1
        if abierto:
            self.text_scan.insert(tk.END, f"✅ Puerto {puerto} ABIERTO - {servicio}\n")
        else:
            self.text_scan.insert(tk.END, f"❌ Puerto {puerto} cerrado\n")
        self.text_scan.see(tk.END)

    def finalizar_scan(self):
        self.btn_scan.config(state="normal")
        self.scaneando = False
        self.label_estado_scan.config(text="✅ Escaneo completado.")
        self.text_scan.insert(tk.END, "\n🏁 Escaneo finalizado.\n")
        self.text_scan.see(tk.END)

    # ============================================================
    #  PESTAÑA 2: CONTRASEÑAS FILTRADAS
    # ============================================================

    def crear_tab_passwords(self):
        frame = self.tab_passwords
        tk.Label(frame, text="🔑 Comprobador de Contraseñas Filtradas", font=self.font_titulo,
                 bg="#f0f8ff", fg="#2c3e50").pack(pady=5)

        f_individual = tk.LabelFrame(frame, text="Verificar una contraseña", bg="#e8f4fd",
                                     fg="#1a5276", padx=10, pady=10)
        f_individual.pack(fill="x", padx=10, pady=5)

        tk.Label(f_individual, text="Contraseña:", bg="#e8f4fd").pack(anchor="w")
        self.entry_pass = tk.Entry(f_individual, width=40, show="*", relief=tk.FLAT)
        self.entry_pass.pack(side="left", padx=5, pady=5, fill="x", expand=True)

        self.btn_pass_verificar = tk.Button(f_individual, text="🔍 Verificar", command=self.verificar_pass,
                                            bg="#3498db", fg="white", font=self.font_boton, cursor="hand2")
        self.btn_pass_verificar.pack(side="left", padx=5)

        self.label_pass_resultado = tk.Label(f_individual, text="", bg="#e8f4fd", fg="#2c3e50", font=("Segoe UI", 9, "italic"))
        self.label_pass_resultado.pack(fill="x", pady=5)

        f_masivo = tk.LabelFrame(frame, text="Verificar archivo (una por línea)", bg="#fdf2e9",
                                 fg="#7d6608", padx=10, pady=10)
        f_masivo.pack(fill="x", padx=10, pady=5)

        self.btn_cargar_archivo = tk.Button(f_masivo, text="📂 Cargar archivo", command=self.cargar_archivo_pass,
                                            bg="#e67e22", fg="white", font=self.font_boton, cursor="hand2")
        self.btn_cargar_archivo.pack(side="left", padx=5)

        self.btn_verificar_archivo = tk.Button(f_masivo, text="▶️ Verificar todas", command=self.verificar_archivo_pass,
                                               bg="#2ecc71", fg="white", font=self.font_boton, cursor="hand2", state="disabled")
        self.btn_verificar_archivo.pack(side="left", padx=5)

        self.progress_pass = ttk.Progressbar(f_masivo, mode='determinate', length=200)
        self.progress_pass.pack(side="left", padx=10, fill="x", expand=True)

        self.label_estado_pass = tk.Label(f_masivo, text="", bg="#fdf2e9", fg="#2c3e50")
        self.label_estado_pass.pack(side="left", padx=5)

        f_resultados = tk.LabelFrame(frame, text="Resultados", bg="#fdf2e9", fg="#7d6608")
        f_resultados.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.text_pass = scrolledtext.ScrolledText(f_resultados, wrap=tk.WORD,
                                                   bg="#fef9e7", fg="#2c3e50", font=("Consolas", 9))
        self.text_pass.pack(fill=tk.BOTH, expand=True)

        f_acciones = tk.Frame(f_resultados, bg="#fdf2e9")
        f_acciones.pack(fill="x")
        btn_copiar = tk.Button(f_acciones, text="📋 Copiar", command=lambda: self.copiar_texto(self.text_pass),
                               bg="#1abc9c", fg="white", font=self.font_boton, cursor="hand2")
        btn_copiar.pack(side="left", padx=5)
        btn_limpiar = tk.Button(f_acciones, text="🧹 Limpiar", command=lambda: self.limpiar_texto(self.text_pass),
                                bg="#e74c3c", fg="white", font=self.font_boton, cursor="hand2")
        btn_limpiar.pack(side="left", padx=5)

        self.ruta_archivo_pass = None

    def verificar_pass(self):
        contrasena = self.entry_pass.get().strip()
        if not contrasena:
            messagebox.showerror("Error", "Ingresa una contraseña.")
            return
        self.label_pass_resultado.config(text="⏳ Verificando...")
        self.btn_pass_verificar.config(state="disabled")
        self.root.update()

        def tarea():
            filtrada, veces = verificar_contrasena(contrasena)
            self.root.after(0, self.mostrar_resultado_pass, contrasena, filtrada, veces)

        threading.Thread(target=tarea, daemon=True).start()

    def mostrar_resultado_pass(self, contrasena, filtrada, veces):
        self.btn_pass_verificar.config(state="normal")
        if filtrada is None:
            self.label_pass_resultado.config(text="❌ Error de conexión.")
            self.text_pass.insert(tk.END, f"⚪ {contrasena}: Error de conexión\n")
        elif filtrada:
            self.label_pass_resultado.config(text=f"⚠️ ¡Filtrada {veces} veces! Cámbiala.")
            self.text_pass.insert(tk.END, f"🔴 {contrasena}: Filtrada ({veces} veces)\n")
        else:
            self.label_pass_resultado.config(text="✅ ¡No filtrada! Segura.")
            self.text_pass.insert(tk.END, f"🟢 {contrasena}: No filtrada\n")
        self.text_pass.see(tk.END)

    def cargar_archivo_pass(self):
        ruta = filedialog.askopenfilename(filetypes=[("Textos", "*.txt")])
        if ruta:
            self.ruta_archivo_pass = ruta
            self.btn_verificar_archivo.config(state="normal")
            self.label_estado_pass.config(text=f"📂 {os.path.basename(ruta)}")

    def verificar_archivo_pass(self):
        if not self.ruta_archivo_pass:
            return
        self.btn_verificar_archivo.config(state="disabled")
        self.progress_pass['value'] = 0
        self.text_pass.insert(tk.END, "📋 Procesando archivo...\n")
        self.text_pass.see(tk.END)
        self.root.update()

        def callback(i, total, contrasena, filtrada, veces):
            self.root.after(0, self.actualizar_progreso_pass, i, total, contrasena, filtrada, veces)

        def finalizar(resultados):
            self.root.after(0, self.finalizar_archivo_pass, resultados)

        def tarea():
            try:
                with open(self.ruta_archivo_pass, 'r', encoding='utf-8') as f:
                    lineas = [l.strip() for l in f if l.strip()]
                total = len(lineas)
                resultados = []
                for i, c in enumerate(lineas, 1):
                    filtrada, veces = verificar_contrasena(c)
                    resultados.append((c, filtrada, veces))
                    callback(i, total, c, filtrada, veces)
                finalizar(resultados)
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Error", str(e)))

        threading.Thread(target=tarea, daemon=True).start()

    def actualizar_progreso_pass(self, i, total, contrasena, filtrada, veces):
        self.progress_pass['value'] = i
        self.label_estado_pass.config(text=f"Procesando {i}/{total}")
        if filtrada is True:
            self.text_pass.insert(tk.END, f"🔴 {contrasena}: Filtrada ({veces} veces)\n")
        elif filtrada is False:
            self.text_pass.insert(tk.END, f"🟢 {contrasena}: No filtrada\n")
        else:
            self.text_pass.insert(tk.END, f"⚪ {contrasena}: Error\n")
        self.text_pass.see(tk.END)

    def finalizar_archivo_pass(self, resultados):
        self.btn_verificar_archivo.config(state="normal")
        self.progress_pass['value'] = 0
        filtradas = sum(1 for _, f, _ in resultados if f is True)
        self.label_estado_pass.config(text=f"✅ Completado: {filtradas} filtradas de {len(resultados)}")
        self.text_pass.insert(tk.END, f"\n📊 Resumen: {filtradas} filtradas\n")
        self.text_pass.see(tk.END)

    # ============================================================
    #  PESTAÑA 3: HEADERS HTTP
    # ============================================================

    def crear_tab_headers(self):
        frame = self.tab_headers
        tk.Label(frame, text="🌐 Verificador de Seguridad de Headers HTTP", font=self.font_titulo,
                 bg="#f0f8ff", fg="#2c3e50").pack(pady=5)

        f_config = tk.LabelFrame(frame, text="Configuración", bg="#e8f4fd", fg="#1a5276", padx=10, pady=10)
        f_config.pack(fill="x", padx=10, pady=5)

        tk.Label(f_config, text="URL (ej: google.com):", bg="#e8f4fd").pack(anchor="w")
        self.entry_url = tk.Entry(f_config, width=50, relief=tk.FLAT)
        self.entry_url.pack(fill="x", pady=5)
        self.entry_url.insert(0, "google.com")

        self.btn_headers = tk.Button(f_config, text="🔍 Verificar Headers", command=self.verificar_headers,
                                     bg="#3498db", fg="white", font=self.font_boton, cursor="hand2")
        self.btn_headers.pack(pady=5)

        f_resultados = tk.LabelFrame(frame, text="Resultados", bg="#fdf2e9", fg="#7d6608")
        f_resultados.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.text_headers = scrolledtext.ScrolledText(f_resultados, wrap=tk.WORD,
                                                      bg="#fef9e7", fg="#2c3e50", font=("Consolas", 9))
        self.text_headers.pack(fill=tk.BOTH, expand=True)

        f_acciones = tk.Frame(f_resultados, bg="#fdf2e9")
        f_acciones.pack(fill="x")
        btn_copiar = tk.Button(f_acciones, text="📋 Copiar", command=lambda: self.copiar_texto(self.text_headers),
                               bg="#1abc9c", fg="white", font=self.font_boton, cursor="hand2")
        btn_copiar.pack(side="left", padx=5)
        btn_limpiar = tk.Button(f_acciones, text="🧹 Limpiar", command=lambda: self.limpiar_texto(self.text_headers),
                                bg="#e74c3c", fg="white", font=self.font_boton, cursor="hand2")
        btn_limpiar.pack(side="left", padx=5)

    def verificar_headers(self):
        url = self.entry_url.get().strip()
        if not url:
            messagebox.showerror("Error", "Ingresa una URL.")
            return
        self.text_headers.delete(1.0, tk.END)
        self.text_headers.insert(tk.END, f"🌐 Consultando: {url}\n")
        self.text_headers.insert(tk.END, "-"*40 + "\n")
        self.text_headers.see(tk.END)
        self.btn_headers.config(state="disabled")
        self.root.update()

        def tarea():
            resultados, status = verificar_headers(url)
            self.root.after(0, self.mostrar_headers, resultados, status)

        threading.Thread(target=tarea, daemon=True).start()

    def mostrar_headers(self, resultados, status):
        self.btn_headers.config(state="normal")
        if resultados is None:
            self.text_headers.insert(tk.END, "❌ Error al conectar con el sitio.\n")
            return
        self.text_headers.insert(tk.END, f"📡 Código de estado HTTP: {status}\n\n")
        for h, (valor, desc) in resultados.items():
            if valor == "No presente":
                self.text_headers.insert(tk.END, f"❌ {h} - {desc}\n   → No presente (riesgo)\n\n")
            else:
                self.text_headers.insert(tk.END, f"✅ {h} - {desc}\n   → {valor}\n\n")
        self.text_headers.see(tk.END)

    # ============================================================
    #  PESTAÑA 4: INTEGRIDAD DE ARCHIVOS
    # ============================================================

    def crear_tab_integridad(self):
        frame = self.tab_integridad
        tk.Label(frame, text="📁 Analizador de Integridad de Archivos (Tripwire)", font=self.font_titulo,
                 bg="#f0f8ff", fg="#2c3e50").pack(pady=5)

        f_config = tk.LabelFrame(frame, text="Configuración", bg="#e8f4fd", fg="#1a5276", padx=10, pady=10)
        f_config.pack(fill="x", padx=10, pady=5)

        tk.Label(f_config, text="Carpeta a escanear:", bg="#e8f4fd").pack(anchor="w")
        self.entry_carpeta = tk.Entry(f_config, width=50, relief=tk.FLAT)
        self.entry_carpeta.pack(fill="x", pady=5)

        f_botones = tk.Frame(f_config, bg="#e8f4fd")
        f_botones.pack(pady=5)
        tk.Button(f_botones, text="📂 Seleccionar carpeta", command=self.seleccionar_carpeta,
                  bg="#e67e22", fg="white", font=self.font_boton, cursor="hand2").pack(side="left", padx=5)
        tk.Button(f_botones, text="💾 Crear base de datos (hash)", command=self.crear_base_integridad,
                  bg="#3498db", fg="white", font=self.font_boton, cursor="hand2").pack(side="left", padx=5)
        tk.Button(f_botones, text="🔍 Verificar cambios", command=self.verificar_integridad,
                  bg="#2ecc71", fg="white", font=self.font_boton, cursor="hand2").pack(side="left", padx=5)

        f_resultados = tk.LabelFrame(frame, text="Resultados", bg="#fdf2e9", fg="#7d6608")
        f_resultados.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.text_integridad = scrolledtext.ScrolledText(f_resultados, wrap=tk.WORD,
                                                         bg="#fef9e7", fg="#2c3e50", font=("Consolas", 9))
        self.text_integridad.pack(fill=tk.BOTH, expand=True)

        f_acciones = tk.Frame(f_resultados, bg="#fdf2e9")
        f_acciones.pack(fill="x")
        btn_copiar = tk.Button(f_acciones, text="📋 Copiar", command=lambda: self.copiar_texto(self.text_integridad),
                               bg="#1abc9c", fg="white", font=self.font_boton, cursor="hand2")
        btn_copiar.pack(side="left", padx=5)
        btn_limpiar = tk.Button(f_acciones, text="🧹 Limpiar", command=lambda: self.limpiar_texto(self.text_integridad),
                                bg="#e74c3c", fg="white", font=self.font_boton, cursor="hand2")
        btn_limpiar.pack(side="left", padx=5)

        self.base_datos = {}

    def seleccionar_carpeta(self):
        carpeta = filedialog.askdirectory()
        if carpeta:
            self.entry_carpeta.delete(0, tk.END)
            self.entry_carpeta.insert(0, carpeta)

    def crear_base_integridad(self):
        carpeta = self.entry_carpeta.get().strip()
        if not os.path.isdir(carpeta):
            messagebox.showerror("Error", "Carpeta no válida.")
            return
        self.text_integridad.delete(1.0, tk.END)
        self.text_integridad.insert(tk.END, f"📂 Creando base de datos para: {carpeta}\n")
        self.text_integridad.see(tk.END)

        def callback(ruta, hash_val):
            if hash_val:
                self.text_integridad.insert(tk.END, f"✅ {os.path.basename(ruta)}: {hash_val[:8]}...\n")
                self.text_integridad.see(tk.END)

        self.base_datos = escanear_carpeta(carpeta, callback)
        with open("integridad_db.txt", "w") as f:
            for r, h in self.base_datos.items():
                f.write(f"{r}|{h}\n")
        self.text_integridad.insert(tk.END, f"\n💾 Base de datos guardada en integridad_db.txt ({len(self.base_datos)} archivos)\n")
        self.text_integridad.see(tk.END)

    def verificar_integridad(self):
        carpeta = self.entry_carpeta.get().strip()
        if not os.path.isdir(carpeta):
            messagebox.showerror("Error", "Carpeta no válida.")
            return
        if not self.base_datos:
            try:
                with open("integridad_db.txt", "r") as f:
                    for linea in f:
                        r, h = linea.strip().split("|")
                        self.base_datos[r] = h
            except:
                messagebox.showerror("Error", "No hay base de datos. Crea una primero.")
                return
        self.text_integridad.delete(1.0, tk.END)
        self.text_integridad.insert(tk.END, f"🔍 Verificando cambios en: {carpeta}\n")
        self.text_integridad.see(tk.END)

        def callback(ruta, hash_val):
            pass

        cambios = comparar_integridad(self.base_datos, carpeta, callback)
        if cambios['nuevos']:
            self.text_integridad.insert(tk.END, f"🆕 Archivos nuevos ({len(cambios['nuevos'])}):\n")
            for r in cambios['nuevos']:
                self.text_integridad.insert(tk.END, f"  ➕ {os.path.basename(r)}\n")
        if cambios['modificados']:
            self.text_integridad.insert(tk.END, f"🔄 Archivos modificados ({len(cambios['modificados'])}):\n")
            for r in cambios['modificados']:
                self.text_integridad.insert(tk.END, f"  ✏️ {os.path.basename(r)}\n")
        if cambios['eliminados']:
            self.text_integridad.insert(tk.END, f"🗑️ Archivos eliminados ({len(cambios['eliminados'])}):\n")
            for r in cambios['eliminados']:
                self.text_integridad.insert(tk.END, f"  ❌ {os.path.basename(r)}\n")
        if not any(cambios.values()):
            self.text_integridad.insert(tk.END, "✅ No se detectaron cambios.\n")
        self.text_integridad.see(tk.END)

    # ============================================================
    #  PESTAÑA 5: DETECTOR DE PHISHING
    # ============================================================

    def crear_tab_phishing(self):
        frame = self.tab_phishing
        tk.Label(frame, text="🎣 Detector de Phishing en URLs", font=self.font_titulo,
                 bg="#f0f8ff", fg="#2c3e50").pack(pady=5)

        f_config = tk.LabelFrame(frame, text="Analizar URL", bg="#e8f4fd", fg="#1a5276", padx=10, pady=10)
        f_config.pack(fill="x", padx=10, pady=5)

        tk.Label(f_config, text="URL completa:", bg="#e8f4fd").pack(anchor="w")
        self.entry_url_phish = tk.Entry(f_config, width=60, relief=tk.FLAT)
        self.entry_url_phish.pack(fill="x", pady=5)
        self.entry_url_phish.insert(0, "http://192.168.1.1/login")

        self.btn_phish = tk.Button(f_config, text="🔍 Analizar", command=self.analizar_phishing,
                                   bg="#3498db", fg="white", font=self.font_boton, cursor="hand2")
        self.btn_phish.pack(pady=5)

        f_resultados = tk.LabelFrame(frame, text="Resultados del análisis", bg="#fdf2e9", fg="#7d6608")
        f_resultados.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.text_phish = scrolledtext.ScrolledText(f_resultados, wrap=tk.WORD,
                                                    bg="#fef9e7", fg="#2c3e50", font=("Consolas", 10))
        self.text_phish.pack(fill=tk.BOTH, expand=True)

        f_acciones = tk.Frame(f_resultados, bg="#fdf2e9")
        f_acciones.pack(fill="x")
        btn_copiar = tk.Button(f_acciones, text="📋 Copiar", command=lambda: self.copiar_texto(self.text_phish),
                               bg="#1abc9c", fg="white", font=self.font_boton, cursor="hand2")
        btn_copiar.pack(side="left", padx=5)
        btn_limpiar = tk.Button(f_acciones, text="🧹 Limpiar", command=lambda: self.limpiar_texto(self.text_phish),
                                bg="#e74c3c", fg="white", font=self.font_boton, cursor="hand2")
        btn_limpiar.pack(side="left", padx=5)

    def analizar_phishing(self):
        url = self.entry_url_phish.get().strip()
        if not url:
            messagebox.showerror("Error", "Ingresa una URL.")
            return
        self.text_phish.delete(1.0, tk.END)
        self.text_phish.insert(tk.END, f"🔍 Analizando: {url}\n")
        self.text_phish.insert(tk.END, "-"*40 + "\n")

        sospechoso, razones = detectar_phishing(url)
        if sospechoso:
            self.text_phish.insert(tk.END, "⚠️ ESTA URL ES SOSPECHOSA DE PHISHING\n\n")
            for r in razones:
                self.text_phish.insert(tk.END, f"🔴 {r}\n")
            self.text_phish.insert(tk.END, "\n💡 Recomendación: No hagas clic en este enlace.")
        else:
            self.text_phish.insert(tk.END, "✅ No se detectaron características sospechosas.\n")
            self.text_phish.insert(tk.END, "👍 La URL parece segura a simple vista.")
        self.text_phish.see(tk.END)

    # ============================================================
    #  PESTAÑA 6: MONITOR CON ALERTAS POR CORREO
    # ============================================================

    def crear_tab_monitor(self):
        frame = self.tab_monitor
        tk.Label(frame, text="📧 Monitor de Integridad con Alertas por Correo", font=self.font_titulo,
                 bg="#f0f8ff", fg="#2c3e50").pack(pady=5)

        # --- Configuración de correo ---
        f_correo = tk.LabelFrame(frame, text="Configuración de correo (SMTP)", bg="#e8f4fd", fg="#1a5276", padx=10, pady=10)
        f_correo.pack(fill="x", padx=10, pady=5)

        tk.Label(f_correo, text="Remitente (correo):", bg="#e8f4fd").grid(row=0, column=0, sticky="w")
        self.entry_remitente = tk.Entry(f_correo, width=30, relief=tk.FLAT)
        self.entry_remitente.grid(row=0, column=1, padx=5, pady=2)
        self.entry_remitente.insert(0, "tu_correo@gmail.com")

        tk.Label(f_correo, text="Contraseña (app):", bg="#e8f4fd").grid(row=0, column=2, sticky="w")
        self.entry_password_correo = tk.Entry(f_correo, width=20, show="*", relief=tk.FLAT)
        self.entry_password_correo.grid(row=0, column=3, padx=5, pady=2)
        self.entry_password_correo.insert(0, "tu_contraseña_de_app")

        tk.Label(f_correo, text="Destinatario:", bg="#e8f4fd").grid(row=1, column=0, sticky="w")
        self.entry_destinatario = tk.Entry(f_correo, width=30, relief=tk.FLAT)
        self.entry_destinatario.grid(row=1, column=1, padx=5, pady=2)
        self.entry_destinatario.insert(0, "destinatario@email.com")

        tk.Label(f_correo, text="Servidor SMTP:", bg="#e8f4fd").grid(row=1, column=2, sticky="w")
        self.entry_smtp_server = tk.Entry(f_correo, width=20, relief=tk.FLAT)
        self.entry_smtp_server.grid(row=1, column=3, padx=5, pady=2)
        self.entry_smtp_server.insert(0, "smtp.gmail.com")

        tk.Label(f_correo, text="Puerto:", bg="#e8f4fd").grid(row=2, column=0, sticky="w")
        self.entry_smtp_port = tk.Entry(f_correo, width=8, relief=tk.FLAT)
        self.entry_smtp_port.grid(row=2, column=1, sticky="w", padx=5, pady=2)
        self.entry_smtp_port.insert(0, "587")

        # --- Carpeta a monitorizar ---
        f_carpeta = tk.LabelFrame(frame, text="Carpeta a monitorizar", bg="#fdf2e9", fg="#7d6608", padx=10, pady=10)
        f_carpeta.pack(fill="x", padx=10, pady=5)

        self.entry_carpeta_monitor = tk.Entry(f_carpeta, width=50, relief=tk.FLAT)
        self.entry_carpeta_monitor.pack(side="left", fill="x", expand=True, padx=5)
        self.entry_carpeta_monitor.insert(0, os.path.expanduser("~"))

        tk.Button(f_carpeta, text="📂 Seleccionar", command=self.seleccionar_carpeta_monitor,
                  bg="#e67e22", fg="white", font=self.font_boton, cursor="hand2").pack(side="left", padx=5)

        # --- Botones de acción ---
        f_acciones = tk.Frame(frame, bg="#f0f8ff")
        f_acciones.pack(pady=10)

        self.btn_cargar_db_monitor = tk.Button(f_acciones, text="📂 Cargar base de datos", command=self.cargar_db_monitor,
                                               bg="#3498db", fg="white", font=self.font_boton, cursor="hand2")
        self.btn_cargar_db_monitor.pack(side="left", padx=5)

        self.btn_monitorear = tk.Button(f_acciones, text="🔍 Monitorear ahora", command=self.iniciar_monitoreo,
                                        bg="#2ecc71", fg="white", font=self.font_boton, cursor="hand2")
        self.btn_monitorear.pack(side="left", padx=5)

        self.btn_programar = tk.Button(f_acciones, text="⏰ Programar monitoreo (cada hora)", command=self.programar_monitoreo,
                                       bg="#f39c12", fg="white", font=self.font_boton, cursor="hand2")
        self.btn_programar.pack(side="left", padx=5)

        # --- Estado ---
        self.label_estado_monitor = tk.Label(frame, text="Listo", bg="#f0f8ff", fg="#2c3e50", font=("Segoe UI", 9, "italic"))
        self.label_estado_monitor.pack(pady=5)

        # --- Resultados ---
        f_resultados = tk.LabelFrame(frame, text="Registro de actividad", bg="#fdf2e9", fg="#7d6608")
        f_resultados.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.text_monitor = scrolledtext.ScrolledText(f_resultados, wrap=tk.WORD,
                                                      bg="#fef9e7", fg="#2c3e50", font=("Consolas", 9))
        self.text_monitor.pack(fill=tk.BOTH, expand=True)

        f_acciones_text = tk.Frame(f_resultados, bg="#fdf2e9")
        f_acciones_text.pack(fill="x")
        btn_copiar = tk.Button(f_acciones_text, text="📋 Copiar", command=lambda: self.copiar_texto(self.text_monitor),
                               bg="#1abc9c", fg="white", font=self.font_boton, cursor="hand2")
        btn_copiar.pack(side="left", padx=5)
        btn_limpiar = tk.Button(f_acciones_text, text="🧹 Limpiar", command=lambda: self.limpiar_texto(self.text_monitor),
                                bg="#e74c3c", fg="white", font=self.font_boton, cursor="hand2")
        btn_limpiar.pack(side="left", padx=5)

        self.base_datos_monitor = {}
        self.monitoreo_programado = False

    def seleccionar_carpeta_monitor(self):
        carpeta = filedialog.askdirectory()
        if carpeta:
            self.entry_carpeta_monitor.delete(0, tk.END)
            self.entry_carpeta_monitor.insert(0, carpeta)

    def cargar_db_monitor(self):
        ruta = filedialog.askopenfilename(filetypes=[("Base de datos", "integridad_db.txt")])
        if ruta:
            try:
                self.base_datos_monitor = {}
                with open(ruta, 'r') as f:
                    for linea in f:
                        r, h = linea.strip().split("|")
                        self.base_datos_monitor[r] = h
                self.text_monitor.insert(tk.END, f"✅ Base de datos cargada desde {ruta} ({len(self.base_datos_monitor)} archivos)\n")
                self.text_monitor.see(tk.END)
                self.label_estado_monitor.config(text="Base de datos cargada.")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar: {e}")

    def iniciar_monitoreo(self):
        carpeta = self.entry_carpeta_monitor.get().strip()
        if not os.path.isdir(carpeta):
            messagebox.showerror("Error", "Carpeta no válida.")
            return
        if not self.base_datos_monitor:
            messagebox.showerror("Error", "Carga una base de datos primero (usa la pestaña Integridad para crearla).")
            return

        config = {
            'remitente': self.entry_remitente.get().strip(),
            'password': self.entry_password_correo.get().strip(),
            'destinatario': self.entry_destinatario.get().strip(),
            'smtp_server': self.entry_smtp_server.get().strip(),
            'smtp_port': self.entry_smtp_port.get().strip(),
        }

        if not all(config.values()):
            messagebox.showerror("Error", "Completa todos los campos de correo.")
            return

        self.label_estado_monitor.config(text="⏳ Monitorizando...")
        self.text_monitor.insert(tk.END, f"🔍 Iniciando monitorización de {carpeta}...\n")
        self.text_monitor.see(tk.END)

        monitorizar_carpeta(carpeta, self.base_datos_monitor, config, self.actualizar_estado_monitor)

    def actualizar_estado_monitor(self, mensaje):
        self.label_estado_monitor.config(text=mensaje)
        self.text_monitor.insert(tk.END, f"[{datetime.datetime.now().strftime('%H:%M:%S')}] {mensaje}\n")
        self.text_monitor.see(tk.END)

    def programar_monitoreo(self):
        if self.monitoreo_programado:
            messagebox.showinfo("Info", "El monitoreo ya está programado.")
            return

        def loop_monitoreo():
            while True:
                time.sleep(3600)  # 1 hora
                if self.monitoreo_programado:
                    self.root.after(0, self.iniciar_monitoreo)

        self.monitoreo_programado = True
        threading.Thread(target=loop_monitoreo, daemon=True).start()
        self.label_estado_monitor.config(text="⏰ Monitoreo programado cada hora.")
        self.text_monitor.insert(tk.END, "⏰ Monitoreo programado cada hora.\n")
        self.text_monitor.see(tk.END)

    # ============================================================
    #  FUNCIONES AUXILIARES
    # ============================================================

    def copiar_texto(self, widget):
        contenido = widget.get(1.0, tk.END).strip()
        if contenido:
            self.root.clipboard_clear()
            self.root.clipboard_append(contenido)
            self.root.update()
            messagebox.showinfo("Copiado", "Contenido copiado al portapapeles.")

    def limpiar_texto(self, widget):
        widget.delete(1.0, tk.END)

# ============================================================
#  EJECUCIÓN
# ============================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = SecurityToolkit(root)
    root.mainloop()