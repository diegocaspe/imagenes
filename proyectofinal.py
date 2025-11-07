import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
import webbrowser
import os
from datetime import datetime
import sys
import os

# === RUTA CORRECTA PARA .exe Y .py ===
def resource_path(relative_path):
    """ Obtiene la ruta correcta si es .py o .exe """
    try:
        # PyInstaller crea una carpeta temporal _MEIxxxx
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    
    return os.path.join(base_path, relative_path)

# Usa esta función para todas las imágenes
IMG_DIR = resource_path("imagenes")

# ==============================
# CONFIGURACIÓN GLOBAL
# ==============================
ROOT = tk.Tk()
ROOT.title("Siete Sopas")
ROOT.geometry("1200x800")
ROOT.minsize(800, 600)
ROOT.resizable(True, True)
ROOT.configure(bg="#000000")

IMG_DIR = "imagenes"
os.makedirs(IMG_DIR, exist_ok=True)

frame_contenido = tk.Frame(ROOT, bg="#000000")
frame_contenido.pack(fill="both", expand=True)

pantallas_con_volver = {"contactar", "pedidos", "locales", "reservas", "empleado_reservas", "login_empleado"}

# Estado global de mesas
MESAS = [
    {"id": i+1, "status": "libre", "hora": None, "cliente": None} for i in range(10)
]

# ==============================
# CARGAR LOGO
# ==============================
def mostrar_logo_superior(padre):
    lbl = tk.Label(padre, bg="#000000")
    lbl.place(relx=0.5, rely=0.08, anchor="center")
    def resize(e=None):
        width = frame_contenido.winfo_width()
        if width < 200: return
        size = min(int(width * 0.15), 180)
        if size < 50: size = 50
        logo_tk = cargar_logo_tk((size, size))
        lbl.config(image=logo_tk)
        lbl.image = logo_tk
    padre.bind("<Configure>", resize)
    padre.after(100, resize)
    return lbl

def cargar_logo_tk(tamano=(180, 180)):
    W, H = tamano
    if W <= 0 or H <= 0: W = H = 180
    logo_path = os.path.join(IMG_DIR, "logo.png")
    try:
        img = Image.open(logo_path).convert("RGBA")
        img.thumbnail((W, H), Image.LANCZOS)
        return ImageTk.PhotoImage(img)
    except: return None

# ==============================
# NAVEGACIÓN
# ==============================
def crear_boton_volver(padre):
    btn = tk.Button(padre, text="Volver", bg="#FFFF00", fg="#000000", font=("Arial", 12, "bold"),
                    command=lambda: actualizar_contenido(ventana_principal_contenido), relief="flat", bd=0)
    btn.place(relx=0.05, rely=0.05, width=100, height=40)
    return btn

def actualizar_contenido(nueva_pantalla, nombre_pantalla=""):
    for widget in frame_contenido.winfo_children():
        widget.destroy()
    nueva_pantalla()
    if nombre_pantalla in pantallas_con_volver:
        crear_boton_volver(frame_contenido)

# ==============================
# VENTANA PRINCIPAL + PREGUNTA INTELIGENTE
# ==============================
def ventana_principal_contenido():
    mostrar_logo_superior(frame_contenido)
    frame_botones = tk.Frame(frame_contenido, bg="#000000")
    frame_botones.place(relx=0.5, rely=0.55, anchor="center")
    botones = [
        ("Contactar", lambda: actualizar_contenido(ventana_contactar, "contactar")),
        ("Pedidos", lambda: actualizar_contenido(ventana_pedidos, "pedidos")),
        ("Locales", lambda: actualizar_contenido(ventana_locales, "locales")),
        ("Reservas", lambda: actualizar_contenido(ventana_reservas, "reservas")),
        ("Login Empleados", lambda: actualizar_contenido(ventana_login_empleado, "login_empleado"))
    ]
    for i, (texto, comando) in enumerate(botones):
        btn = tk.Button(frame_botones, text=texto, bg="#FFFF00", fg="#000000",
                        font=("Arial",18,"bold"), command=comando,
                        width=28, height=2, relief="flat")
        btn.grid(row=i, column=0, pady=12)

    # === DICCIONARIO AMPLIO DE CONSULTAS ===
    CONSULTAS = {
        "pedidos": ["pedido", "pedir", "menu", "comida", "plato", "ordenar", "carta", "almuerzo", "desayuno", "cena", "comer", "hambre", "sopa", "bebida", "entrada", "postre"],
        "locales": ["local", "ubicacion", "direccion", "donde", "sucursal", "sede", "mapa", "cerca", "cerca de", "miraflores", "san isidro", "comas", "surco", "la molina", "san borja", "los olivos", "san miguel", "pueblo libre"],
        "reservas": ["reserva", "reservar", "mesa", "mesas", "ocupar", "lugar", "sentar", "llegar", "hora", "disponible"],
        "contactar": ["contacto", "whatsapp", "telefono", "llamar", "facebook", "instagram", "redes", "hablar", "preguntar", "web", "pagina", "sitio", "online"],
        "promociones": ["promo", "promocion", "descuento", "oferta", "barato", "2x1", "gratis", "combo", "especial", "happy hour", "lunes", "martes", "miercoles", "jueves", "viernes", "fin de semana"],
        "alergias": ["alergia", "alergico", "gluten", "lactosa", "mani", "mariscos", "soya", "huevo", "leche", "picante", "sin gluten", "vegano", "vegetariano", "celiaco", "intolerante"],
        "mascotas": ["mascota", "perro", "gato", "animal", "traer perro", "permiten perros", "pet friendly", "mascotas permitidas"],
        "horarios": ["horario", "abre", "cierra", "abierto", "hasta que hora", "lunes a domingo", "fines de semana"],
        "pago": ["pago", "tarjeta", "efectivo", "yape", "plin", "visa", "mastercard", "pos", "pagar"],
        "delivery": ["delivery", "domicilio", "reparto", "rappi", "pedidos ya", "uber eats", "entrega", "llevar"]
    }

    RESPUESTAS = {
        "promociones": "PROMOCIONES ACTIVAS!\n\n• Combo Familiar: 2 almuerzos + 2 bebidas + entrada = S/ 69.90\n• Lunes de Sopas: 2x1 en todas las sopas\n• Happy Hour (5pm-7pm): Bebidas 50% OFF\n• Miércoles de Postres: Compra un postre y llévate un café gratis\n• Delivery Gratis en pedidos > S/ 50 (Miraflores y San Isidro)\n\n¡Válido todo noviembre 2025!",
        "alergias": "INFORMACIÓN PARA ALÉRGICOS\n\n• Sopas: Todas contienen gluten (excepto Sopa de Verduras - apta celíacos)\n• Bebidas: Inka Kola y Coca Cola SIN GLUTEN\n• Entradas: Papa a la Huancaína y Causa Rellena contienen LACTOSA\n• Postres: Suspiro y Arroz con Leche contienen LACTOSA\n• Opciones VEGANAS: Sopa de Verduras, Chicha Morada, Limonada\n\n¡Pregunta al mesero por ingredientes!",
        "mascotas": "POLÍTICA DE MASCOTAS\n\nLo sentimos, por normas de salubridad (DIGESA) NO SE PERMITEN MASCOTAS en el interior del local.\nSí permitimos en terrazas exteriores (Miraflores y San Isidro) con correa y bozal si es necesario.\n\n¡Gracias por entender!",
        "horarios": "HORARIOS DE ATENCIÓN\n\nLunes a Jueves: 12:00 pm - 10:00 pm\nViernes y Sábado: 12:00 pm - 11:00 pm\nDomingo: 12:00 pm - 9:00 pm\n\nDelivery: Hasta 30 min antes del cierre\n¡Te esperamos!",
        "pago": "MÉTODOS DE PAGO\n\n• Efectivo (S/ y USD)\n• Tarjetas: Visa, Mastercard, American Express\n• Apps: Yape, Plin, Lukita\n• POS sin recargo\n\n¡Paga como prefieras!",
        "delivery": "DELIVERY DISPONIBLE\n\n• Rappi, PedidosYa, Uber Eats\n• Pedido mínimo: S/ 25.00\n• Gratis > S/ 50 (solo Miraflores/San Isidro)\n• Tiempo promedio: 35-45 min\n\n¡Pide desde la app o WhatsApp +51 999-123-456!"
    }

    frm_pregunta = tk.Frame(frame_contenido, bg="#000000", padx=20, pady=15)
    frm_pregunta.place(relx=0.5, rely=0.95, anchor="center", relwidth=0.8)
    tk.Label(frm_pregunta, text="Si ninguna opción te convence, escribe una palabra:", font=("Arial",14), bg="#000000", fg="#FFFFFF").pack(side="left", padx=10)
    entry_pregunta = tk.Entry(frm_pregunta, font=("Arial",14), bg="#FFFFFF", fg="#000000")
    entry_pregunta.pack(side="left", fill="x", expand=True, padx=10)
    btn_buscar = tk.Button(frm_pregunta, text="Enviar", bg="#FFFF00", fg="#000000",
                           font=("Arial",14,"bold"), relief="flat",
                           command=lambda: procesar_pregunta_inteligente(entry_pregunta))
    btn_buscar.pack(side="left", padx=10)
    entry_pregunta.bind("<Return>", lambda e: procesar_pregunta_inteligente(entry_pregunta))

    def procesar_pregunta_inteligente(entry):
        texto = entry.get().strip().lower()
        if not texto:
            return
        encontrado = False
        for accion, palabras in CONSULTAS.items():
            if any(p in texto for p in palabras):
                if accion == "pedidos":
                    actualizar_contenido(ventana_pedidos, "pedidos")
                elif accion == "locales":
                    actualizar_contenido(ventana_locales, "locales")
                elif accion == "reservas":
                    actualizar_contenido(ventana_reservas, "reservas")
                elif accion == "contactar":
                    actualizar_contenido(ventana_contactar, "contactar")
                elif accion in RESPUESTAS:
                    messagebox.showinfo(f"Información sobre {accion.upper()}", RESPUESTAS[accion])
                encontrado = True
                break
        if not encontrado:
            messagebox.showinfo("Ayuda", 
                "No encontramos tu consulta, pero puedes probar con:\n\n"
                "• 'pedido' → Ver menú\n"
                "• 'donde' → Nuestras sedes\n"
                "• 'reserva' → Reservar mesa\n"
                "• 'promo' → Ofertas del mes\n"
                "• 'alergia' → Info para alérgicos\n"
                "• 'perro' → Política de mascotas\n"
                "• 'horario' → Horarios de atención\n"
                "• 'yape' → Métodos de pago\n"
                "• 'delivery' → Entrega a domicilio\n"
                "• 'web' → Ir a nuestra página\n\n"
                "¡Escribe cualquier palabra relacionada!")
        entry.delete(0, tk.END)

# ==============================
# CONTACTO (SIN EMAIL - CON WEB)
# ==============================
def ventana_contactar():
    mostrar_logo_superior(frame_contenido)
    frame = tk.Frame(frame_contenido, bg="#000000")
    frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.8, relheight=0.7)
    tk.Label(frame, text="CONTÁCTANOS", font=("Arial", 28, "bold"), bg="#000000", fg="#FFFFFF").pack(pady=(20,30))
    
    canales = [
        ("whatsapp_icon.png", "+51 999-123-456", "https://wa.me/51973731730"),
        ("facebook_icon.png", "@siete_sopas", "https://www.facebook.com/SieteSopas?locale=es_LA"),
        ("instagram_icon.png", "@siete_sopas", "https://www.instagram.com/sietesopas/?hl=en"),
        ("logo.png", "Visita nuestra web", "https://diegocaspe.github.io/sietesopas/")
    ]
    
    for icon, texto, url in canales:
        sub = tk.Frame(frame, bg="#FFFFFF", bd=2, relief="solid", padx=20, pady=15)
        sub.pack(pady=12, fill="x", padx=50)
        try:
            img_path = os.path.join(IMG_DIR, icon)
            if os.path.exists(img_path):
                img = Image.open(img_path).resize((50,50), Image.LANCZOS)
                img_tk = ImageTk.PhotoImage(img)
                lbl_img = tk.Label(sub, image=img_tk, bg="#FFFFFF")
                lbl_img.image = img_tk
                lbl_img.pack(side="left", padx=15)
        except Exception as e:
            print(f"Error cargando imagen {icon}: {e}")
        
        tk.Label(sub, text=texto, font=("Arial", 18), bg="#FFFFFF", fg="#000000").pack(side="left", padx=10)
        tk.Button(sub, text="Abrir", bg="#FFFF00", fg="#000000", font=("Arial",12,"bold"),
                  command=lambda u=url: webbrowser.open_new_tab(u)).pack(side="right", padx=15)

# ==============================
# PEDIDOS
# ==============================
def ventana_pedidos():
    mostrar_logo_superior(frame_contenido)
    categorias = {
        "Sopas": [
            ("Sopa de Verduras", 12.00, "sopa_verduras.jpg"), ("Crema de Champiñones", 14.00, "crema_champinones.jpg"),
            ("Sopa Wantán", 18.00, "sopa_wantan.jpg"), ("Caldo de Gallina", 15.00, "caldo_gallina.jpg"),
            ("Sopa de Pollo", 13.00, "sopa_pollo.jpg"), ("Menestrón", 16.00, "menestron.jpg"),
            ("Parihuela", 28.00, "parihuela.jpg")
        ],
        "Bebidas": [
            ("Inka Kola 500ml", 5.00, "inka_kola.jpg"), ("Coca Cola 500ml", 5.00, "coca_cola.jpg"),
            ("Agua San Luis 625ml", 4.00, "agua_sanluis.jpg"), ("Chicha Morada 500ml", 6.00, "chicha_morada.jpg"),
            ("Maracuyá 500ml", 7.00, "maracuya.jpg"), ("Limonada Frozen", 8.00, "limonada.jpg"),
            ("Cerveza Cusqueña 330ml", 12.00, "cusqueña.jpg")
        ],
        "Entradas": [
            ("Tequeños x6", 15.00, "tequenos.jpg"), ("Papa a la Huancaína", 18.00, "papa_huancaina.jpg"),
            ("Causa Rellena", 20.00, "causa_rellena.jpg"), ("Anticuchos x3", 22.00, "anticuchos.jpg"),
            ("Tamal Criollo", 14.00, "tamal.jpg"), ("Choclo con Queso", 12.00, "choclo_queso.jpg"),
            ("Palta Rellena", 16.00, "palta_rellena.jpg")
        ],
        "Almuerzos": [
            ("Lomo Saltado", 32.00, "lomo_saltado.jpg"), ("Arroz con Pollo", 28.00, "arroz_pollo.jpg"),
            ("Aji de Gallina", 30.00, "aji_gallina.jpg"), ("Seco de Carne", 35.00, "seco_carne.jpg"),
            ("Tacu Tacu con Lomo", 38.00, "tacu_tacu.jpg"), ("Pescado a lo Macho", 40.00, "pescado_macho.jpg"),
            ("Ceviche Mixto", 45.00, "ceviche_mixto.jpg")
        ],
        "Postres": [
            ("Suspiro a la Limeña", 12.00, "suspiro.jpg"), ("Arroz con Leche", 10.00, "arroz_leche.jpg"),
            ("Mazamorra Morada", 9.00, "mazamorra.jpg"), ("Picarones x3", 14.00, "picarones.jpg"),
            ("Turrón de Doña Pepa", 11.00, "turron.jpg"), ("Helado de Lucuma", 13.00, "helado_lucuma.jpg")
        ]
    }
    carrito = []
    total_var = tk.DoubleVar(value=0.0)

    frame_carrito = tk.Frame(frame_contenido, bg="#000000", bd=3, relief="solid")
    frame_carrito.place(relx=0.75, rely=0.1, relwidth=0.25, relheight=0.8, anchor="n")
    tk.Label(frame_carrito, text="CARRITO", font=("Arial",18,"bold"), bg="#000000", fg="#FFFFFF").pack(pady=10)
    listbox = tk.Listbox(frame_carrito, font=("Arial",12), bg="#FFFFFF", fg="#000000", selectbackground="#FFFF00")
    listbox.pack(fill="both", expand=True, padx=10, pady=5)
    lbl_total = tk.Label(frame_carrito, text="", font=("Arial",16,"bold"), bg="#000000", fg="#FFFF00")
    lbl_total.pack(pady=5)

    def actualizar_total():
        lbl_total.config(text=f"TOTAL: S/ {total_var.get():.2f}")

    def agregar_al_carrito(nombre, precio):
        carrito.append((nombre, precio))
        listbox.insert(tk.END, f"{nombre} - S/ {precio:.2f}")
        total_var.set(total_var.get() + precio)
        actualizar_total()

    def eliminar_del_carrito():
        sel = listbox.curselection()
        if not sel: 
            messagebox.showwarning("Sin selección", "Selecciona un ítem para eliminar.")
            return
        idx = sel[0]
        precio = carrito[idx][1]
        del carrito[idx]
        listbox.delete(idx)
        total_var.set(total_var.get() - precio)
        actualizar_total()

    def generar_boleta_txt():
        if not carrito:
            messagebox.showwarning("Carrito vacío", "Agrega productos.")
            return
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"boleta_{timestamp}.txt"
        total = sum(p for _, p in carrito)
        boleta = "\n" + "="*60 + "\n"
        boleta += "        SIETE SOPAS - RESTAURANTE LIMA\n"
        boleta += "        RUC: 20123456789 | Boleta de Venta\n"
        boleta += "="*60 + "\n"
        boleta += f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n"
        boleta += "-"*60 + "\n"
        boleta += f"{'Producto':<35} {'Precio':>10}\n"
        boleta += "-"*60 + "\n"
        for n, p in carrito:
            boleta += f"{n:<35} S/ {p:>8.2f}\n"
        boleta += "-"*60 + "\n"
        boleta += f"{'TOTAL':<35} S/ {total:>8.2f}\n"
        boleta += "="*60 + "\n"
        boleta += "          ¡Gracias por su preferencia!\n"
        boleta += "   Visítenos en: www.sietesopas.pe\n"
        boleta += "="*60 + "\n"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(boleta)
        messagebox.showinfo("Boleta Generada", f"Guardada en:\n{os.path.abspath(filename)}")
        carrito.clear()
        listbox.delete(0, tk.END)
        total_var.set(0.0)
        actualizar_total()

    tk.Button(frame_carrito, text="Eliminar Seleccionado", bg="#FF0000", fg="#FFFFFF", font=("Arial",10,"bold"),
              command=eliminar_del_carrito).pack(pady=5, fill="x", padx=10)
    tk.Button(frame_carrito, text="Generar Boleta", bg="#00AA00", fg="#FFFFFF", font=("Arial",12,"bold"),
              command=generar_boleta_txt).pack(pady=10, fill="x", padx=10)
    actualizar_total()

    notebook = ttk.Notebook(frame_contenido)
    notebook.place(relx=0.38, rely=0.5, relwidth=0.5, relheight=0.8, anchor="center")
    for cat, items in categorias.items():
        tab = tk.Frame(notebook, bg="#000000")
        notebook.add(tab, text=cat)
        canvas = tk.Canvas(tab, bg="#000000", highlightthickness=0)
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg="#000000")
        inner.bind("<Configure>", lambda e, c=canvas: c.configure(scrollregion=c.bbox("all")))
        canvas.create_window((0,0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y")
        for idx, (nombre, precio, img_name) in enumerate(items):
            img_path = os.path.join(IMG_DIR, img_name)
            card = tk.Frame(inner, bg="#FFFFFF", bd=2, relief="solid", padx=15, pady=15)
            card.grid(row=idx//2, column=idx%2, padx=20, pady=20, sticky="nsew")
            inner.grid_rowconfigure(idx//2, weight=1)
            inner.grid_columnconfigure(idx%2, weight=1)
            if os.path.exists(img_path):
                try:
                    img = Image.open(img_path).resize((150, 120), Image.LANCZOS)
                    img_tk = ImageTk.PhotoImage(img)
                    lbl_img = tk.Label(card, image=img_tk, bg="#FFFFFF")
                    lbl_img.image = img_tk
                    lbl_img.grid(row=0, column=0, columnspan=2, pady=(0,10))
                except: pass
            else:
                tk.Label(card, text="[Imagen no encontrada]", bg="#FFFFFF", fg="#FF0000", font=("Arial",10)).grid(row=0, column=0, columnspan=2)
            tk.Label(card, text=nombre, font=("Arial",14,"bold"), bg="#FFFFFF", fg="#000000").grid(row=1, column=0, columnspan=2, sticky="w")
            tk.Button(card, text=f"S/ {precio:.2f}", bg="#FFFF00", fg="#000000", font=("Arial",12,"bold"),
                      command=lambda n=nombre, p=precio: agregar_al_carrito(n, p), width=15, height=2).grid(row=2, column=0, columnspan=2, pady=10)

# ==============================
# LOCALES (GIGANTE + SCROLLBAR + CENTRADO PERFECTO)
# ==============================
def ventana_locales():
    mostrar_logo_superior(frame_contenido)
    
    # Título
    tk.Label(frame_contenido, text="NUESTRAS SEDES", font=("Arial", 36, "bold"), fg="#FFFFFF", bg="#000000").place(relx=0.5, rely=0.18, anchor="center")
    
    # === CONTENEDOR CON SCROLL ===
    canvas = tk.Canvas(frame_contenido, bg="#000000", highlightthickness=0)
    scrollbar = ttk.Scrollbar(frame_contenido, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="#000000")

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    # Posicionar canvas y scrollbar
    canvas.place(relx=0.5, rely=0.58, anchor="center", relwidth=0.95, relheight=0.7)
    scrollbar.place(relx=0.975, rely=0.58, anchor="center", relheight=0.7)

    # === FRAME INTERNO CENTRADO (COMO EN LOGIN) ===
    inner_frame = tk.Frame(scrollable_frame, bg="#000000")
    inner_frame.pack(expand=True, fill="both")

    # === GRID 3x3 CON ESPACIO IGUAL ===
    for row in range(3):
        inner_frame.grid_rowconfigure(row, weight=1, minsize=380)  # TARJETAS GIGANTES
    for col in range(3):
        inner_frame.grid_columnconfigure(col, weight=1)

    locales = [
        {"nombre": "Siete Sopas Lince",         "direccion": "Av. Arequipa 2394, Lince", "img": "lince.jpg",         "url_maps": "https://www.google.com/maps?q=Av.+Arequipa+2394,+Lince,+Lima,+Per%C3%BA"},
        {"nombre": "Siete Sopas Plaza Norte",   "direccion": "Plaza Norte, Independencia", "img": "plazanorte.jpg",   "url_maps": "https://www.google.com/maps?q=Siete+Sopas,+Av.+Alfredo+M.+Olachea+2255,+Independencia,+Lima,+Per%C3%BA"},
        {"nombre": "Siete Sopas Miraflores",    "direccion": "Av. Ricardo Palma 205, Miraflores", "img": "miraflores.jpg",    "url_maps": "https://www.google.com/maps?q=Av.+Ricardo+Palma+205,+Miraflores,+Lima,+Per%C3%BA"},
        {"nombre": "Siete Sopas Mega Plaza",    "direccion": "Mega Plaza, Comas", "img": "megaplaza.jpg",     "url_maps": "https://www.google.com/maps?q=Siete+Sopas,+Av.+G%C3%A1lvez+Barrenechea+450,+Comas,+Lima,+Per%C3%BA"},
        {"nombre": "Siete Sopas Surquillo",     "direccion": "Av. Angamos Este 609, Surquillo", "img": "surquillo.jpg",     "url_maps": "https://www.google.com/maps?q=Av.+Angamos+Este+609,+Surquillo,+Lima,+Per%C3%BA"},
        {"nombre": "Siete Sopas SJL",           "direccion": "Av. Universitaria 6350, SJL", "img": "sjl.jpg",           "url_maps": "https://www.google.com/maps?q=Siete+Sopas,+Av.+Universitaria+6350,+San+Juan+de+Lurigancho,+Lima,+Per%C3%BA"},
        {"nombre": "Siete Sopas Surco",         "direccion": "Av. Primavera 2210, Surco", "img": "surco.jpg",         "url_maps": "https://www.google.com/maps?q=Siete+Sopas,+Av.+Primavera+2210,+Santiago+de+Surco,+Lima,+Per%C3%BA"},
        {"nombre": "Siete Sopas Santa Anita",   "direccion": "Mall Aventura Santa Anita, 3er piso", "img": "santaanita.jpg",   "url_maps": "https://www.google.com/maps?q=Siete+Sopas,+Mall+Aventura+Santa+Anita,+3er+piso,+Av.+Carretera+Central+655,+Ate,+Lima,+Per%C3%BA"},
        {"nombre": "Siete Sopas Gamarra",       "direccion": "Parque Cánepa, La Victoria", "img": "gamarra.jpg",       "url_maps": "https://www.google.com/maps?q=Siete+Sopas,+Av.+Hu%C3%A1nuco+y+Jr.+Humboldt,+La+Victoria,+Lima,+Per%C3%BA"}
    ]

    for i, local in enumerate(locales):
        row = i // 3
        col = i % 3
        
        # === TARJETA GIGANTE ===
        card = tk.Frame(inner_frame, bg="#FFFFFF", bd=5, relief="raised")  # ← EN inner_frame
        card.grid(row=row, column=col, padx=30, pady=30, sticky="nsew")
        card.configure(height=380, width=380)
        card.pack_propagate(False)
        
        inner = tk.Frame(card, bg="#FFFFFF")
        inner.pack(expand=True, fill="both", padx=20, pady=20)
        
        # === IMAGEN GIGANTE ===
        img_path = None
        for ext in [".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"]:
            path = os.path.join(IMG_DIR, local["img"].replace(".jpg", ext))
            if os.path.exists(path):
                img_path = path
                break
        
        if img_path:
            try:
                img = Image.open(img_path).resize((340, 190), Image.LANCZOS)
                img_tk = ImageTk.PhotoImage(img)
                lbl_img = tk.Label(inner, image=img_tk, bg="#FFFFFF")
                lbl_img.image = img_tk
                lbl_img.pack(pady=(0, 15))
            except:
                tk.Label(inner, text="[Error]", fg="red", bg="#FFFFFF").pack(pady=(0,15))
        else:
            tk.Label(inner, text="No imagen", fg="gray", bg="#FFFFFF").pack(pady=(0,15))
        
        # === NOMBRE GRANDE ===
        tk.Label(inner, text=local["nombre"], font=("Arial", 16, "bold"), bg="#FFFFFF", fg="#000000").pack(pady=(0, 10))
        
        # === DIRECCIÓN GRANDE ===
        tk.Label(
            inner,
            text=local["direccion"],
            font=("Arial", 12),
            bg="#FFFFFF",
            fg="#333333",
            wraplength=320,
            justify="center"
        ).pack(pady=(0, 20))
        
        # === BOTÓN GIGANTE ===
        btn = tk.Button(
            inner,
            text="VER EN MAPS",
            bg="#FFFF00",
            fg="#000000",
            font=("Arial", 14, "bold"),
            command=lambda url=local["url_maps"]: webbrowser.open(url),
            width=26,
            height=2,
            relief="flat",
            cursor="hand2",
            bd=0
        )
        btn.pack(pady=(10, 0))
        
        # Hover
        def enter(e): btn.config(bg="#FFD700")
        def leave(e): btn.config(bg="#FFFF00")
        btn.bind("<Enter>", enter)
        btn.bind("<Leave>", leave)

    # === SCROLL CON RUEDA ===
    def _on_mousewheel(event):
        canvas.yview_scroll(-1*(event.delta//120), "units")
    canvas.bind_all("<MouseWheel>", _on_mousewheel)  # Windows
    canvas.bind_all("<Button-4>", lambda e: canvas.yview_scroll(-1, "units"))  # Linux up
    canvas.bind_all("<Button-5>", lambda e: canvas.yview_scroll(1, "units"))   # Linux down




    
# RESERVAS CLIENTE
# ==============================
def ventana_reservas():
    mostrar_logo_superior(frame_contenido)
    
    tk.Label(frame_contenido, text="RESERVA TU MESA", font=("Arial", 36, "bold"), fg="#FFFFFF", bg="#000000").place(relx=0.5, rely=0.18, anchor="center")
    tk.Label(frame_contenido, text="Selecciona una mesa disponible (verde)", font=("Arial", 16, "italic"), fg="#CCCCCC", bg="#000000").place(relx=0.5, rely=0.25, anchor="center")
    
    main_frame = tk.Frame(frame_contenido, bg="#000000")
    main_frame.place(relx=0.5, rely=0.6, anchor="center", relwidth=0.95, relheight=0.55)
    
    for idx, mesa in enumerate(MESAS):
        row = idx // 5
        col = idx % 5
        
        status = mesa["status"]
        color_map = {"libre": "#00E676", "reservada": "#FF8F00", "ocupada": "#D50000"}
        bg_color = color_map[status]
        fg_color = "#FFFFFF" if status in ["reservada", "ocupada"] else "#000000"
        
        text = f"MESA {mesa['id']}\n"
        if status == "libre":
            text += "DISPONIBLE"
        elif status == "reservada":
            text += f"RESERVADA\n{mesa['hora']}\n{mesa['cliente']}"
        else:
            text += f"OCUPADA\n{mesa['hora']}\n{mesa['cliente'] or 'Cliente presencial'}"
        
        btn = tk.Button(
            main_frame,
            text=text,
            bg=bg_color,
            fg=fg_color,
            font=("Arial", 12, "bold"),
            width=18,
            height=7,
            relief="raised",
            bd=4,
            state="normal" if status == "libre" else "disabled",
            cursor="hand2" if status == "libre" else "",
            activebackground="#FFFF00" if status == "libre" else bg_color
        )
        btn.grid(row=row, column=col, padx=22, pady=25, sticky="nsew")
        main_frame.grid_rowconfigure(row, weight=1)
        main_frame.grid_columnconfigure(col, weight=1)
        
        if status == "libre":
            btn.config(command=lambda m=mesa: abrir_reserva(m))
    
    leyenda_frame = tk.Frame(frame_contenido, bg="#1A1A1A", bd=0)
    leyenda_frame.place(relx=0.5, rely=0.88, anchor="center", relwidth=0.85, height=50)
    
    colores = [
        ("#00E676", "LIBRE - Puedes reservar"),
        ("#FF8F00", "RESERVADA - Próxima llegada"),
        ("#D50000", "OCUPADA - En uso")
    ]
    
    for i, (color, texto) in enumerate(colores):
        tk.Label(leyenda_frame, text="●", fg=color, bg="#1A1A1A", font=("Arial", 18, "bold")).grid(row=0, column=i*2, padx=(35,8), pady=10)
        tk.Label(leyenda_frame, text=texto, fg="#FFFFFF", bg="#1A1A1A", font=("Arial", 12, "bold")).grid(row=0, column=i*2+1, padx=(0,40), pady=10, sticky="w")

    def refrescar_mesas():
        for widget in main_frame.winfo_children():
            widget.destroy()
        for idx, mesa in enumerate(MESAS):
            row = idx // 5
            col = idx % 5
            status = mesa["status"]
            color_map = {"libre": "#00E676", "reservada": "#FF8F00", "ocupada": "#D50000"}
            bg_color = color_map[status]
            fg_color = "#FFFFFF" if status in ["reservada", "ocupada"] else "#000000"
            text = f"MESA {mesa['id']}\n"
            if status == "libre":
                text += "DISPONIBLE"
            elif status == "reservada":
                text += f"RESERVADA\n{mesa['hora']}\n{mesa['cliente']}"
            else:
                text += f"OCUPADA\n{mesa['hora']}\n{mesa['cliente'] or 'Cliente presencial'}"
            btn = tk.Button(
                main_frame,
                text=text,
                bg=bg_color,
                fg=fg_color,
                font=("Arial", 12, "bold"),
                width=18,
                height=7,
                relief="raised",
                bd=4,
                state="normal" if status == "libre" else "disabled",
                cursor="hand2" if status == "libre" else "",
                activebackground="#FFFF00" if status == "libre" else bg_color
            )
            btn.grid(row=row, column=col, padx=22, pady=25, sticky="nsew")
            main_frame.grid_rowconfigure(row, weight=1)
            main_frame.grid_columnconfigure(col, weight=1)
            if status == "libre":
                btn.config(command=lambda m=mesa: abrir_reserva(m))
    
    def abrir_reserva(mesa):
        top = tk.Toplevel(ROOT)
        top.title(f"Reservar Mesa {mesa['id']}")
        top.geometry("500x500")
        top.configure(bg="#000000")
        top.resizable(False, False)
        
        try:
            logo_small = Image.open(os.path.join(IMG_DIR, "logo.png")).resize((90,90), Image.LANCZOS)
            logo_tk = ImageTk.PhotoImage(logo_small)
            lbl_logo = tk.Label(top, image=logo_tk, bg="#000000")
            lbl_logo.image = logo_tk
            lbl_logo.pack(pady=(20,10))
        except: pass
        
        tk.Label(top, text=f"RESERVA MESA {mesa['id']}", font=("Arial", 22, "bold"), bg="#000000", fg="#FFFFFF").pack(pady=(0,20))
        
        frm_cliente = tk.Frame(top, bg="#000000")
        frm_cliente.pack(pady=10, fill="x", padx=60)
        tk.Label(frm_cliente, text="Nombre completo:", font=("Arial", 13, "bold"), bg="#000000", fg="#FFFFFF").pack(anchor="w")
        entry_cliente = tk.Entry(frm_cliente, font=("Arial", 15), bg="#FFFFFF", fg="#000000", relief="solid", bd=2)
        entry_cliente.pack(fill="x", pady=(5,0))
        
        frm_hora = tk.Frame(top, bg="#000000")
        frm_hora.pack(pady=10, fill="x", padx=60)
        tk.Label(frm_hora, text="Hora (HH:MM):", font=("Arial", 13, "bold"), bg="#000000", fg="#FFFFFF").pack(anchor="w")
        entry_hora = tk.Entry(frm_hora, font=("Arial", 15), bg="#FFFFFF", fg="#000000", relief="solid", bd=2)
        entry_hora.pack(fill="x", pady=(5,0))
        
        def confirmar():
            cliente = entry_cliente.get().strip()
            hora = entry_hora.get().strip()
            if cliente and hora and len(hora) == 5 and hora[2] == ":":
                try:
                    h, m = map(int, hora.split(":"))
                    if 0 <= h <= 23 and 0 <= m <= 59:
                        mesa["status"] = "reservada"
                        mesa["hora"] = hora
                        mesa["cliente"] = cliente
                        messagebox.showinfo("¡RESERVA CONFIRMADA!", f"Mesa {mesa['id']} reservada para:\n{cliente}\na las {hora}")
                        top.destroy()
                        refrescar_mesas()
                        return
                except: pass
            messagebox.showwarning("Datos inválidos", "Completa correctamente:\n• Nombre\n• Hora (ej: 19:30)")
        
        tk.Button(top, text="CONFIRMAR RESERVA", bg="#FFFF00", fg="#000000", font=("Arial", 16, "bold"),
                  command=confirmar, width=28, height=2, relief="flat").pack(pady=30)
    
    refrescar_mesas()

# ==============================
# PANEL EMPLEADO
# ==============================
def ventana_empleado_reservas():
    mostrar_logo_superior(frame_contenido)
    tk.Label(frame_contenido, text="PANEL DE EMPLEADO - GESTIÓN DE MESAS", font=("Arial",24,"bold"), fg="#FFFFFF", bg="#000000").place(relx=0.5, rely=0.15, anchor="center")
    
    frame_tree = tk.Frame(frame_contenido, bg="#000000")
    frame_tree.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.9, relheight=0.6)
    
    columns = ("id", "estado", "cliente", "hora")
    tree = ttk.Treeview(frame_tree, columns=columns, show="headings", height=12)
    tree.heading("id", text="Mesa")
    tree.heading("estado", text="Estado")
    tree.heading("cliente", text="Cliente")
    tree.heading("hora", text="Hora")
    tree.column("id", width=80, anchor="center")
    tree.column("estado", width=120, anchor="center")
    tree.column("cliente", width=200, anchor="w")
    tree.column("hora", width=100, anchor="center")
    
    scrollbar = ttk.Scrollbar(frame_tree, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    tree.pack(side="left", fill="both", expand=True, padx=15, pady=15)
    scrollbar.pack(side="right", fill="y")
    
    def actualizar_tree():
        for item in tree.get_children():
            tree.delete(item)
        for mesa in MESAS:
            estado = mesa["status"].upper()
            cliente = mesa["cliente"] or "-"
            hora = mesa["hora"] or "-"
            tag = mesa["status"]
            tree.insert("", "end", values=(mesa["id"], estado, cliente, hora), tags=(tag,))
        tree.tag_configure("libre", background="#C8E6C9")
        tree.tag_configure("reservada", background="#FFCC80")
        tree.tag_configure("ocupada", background="#FF8A80")
    
    frame_botones = tk.Frame(frame_contenido, bg="#000000")
    frame_botones.place(relx=0.5, rely=0.82, anchor="center", relwidth=0.9)
    
    def marcar_ocupada():
        sel = tree.selection()
        if not sel:
            messagebox.showwarning("Sin selección", "Selecciona una mesa.")
            return
        item = tree.item(sel[0])
        mesa_id = int(item["values"][0])
        mesa = next(m for m in MESAS if m["id"] == mesa_id)
        if mesa["status"] == "ocupada":
            messagebox.showinfo("Ya ocupada", "Esta mesa ya está en uso.")
            return
        if mesa["status"] == "libre":
            mesa["status"] = "ocupada"
            mesa["cliente"] = "Cliente presencial"
            mesa["hora"] = datetime.now().strftime("%H:%M")
        else:
            mesa["status"] = "ocupada"
        actualizar_tree()
        messagebox.showinfo("Actualizado", f"Mesa {mesa_id} marcada como OCUPADA")
    
    def liberar_mesa():
        sel = tree.selection()
        if not sel:
            messagebox.showwarning("Sin selección", "Selecciona una mesa.")
            return
        item = tree.item(sel[0])
        mesa_id = int(item["values"][0])
        mesa = next(m for m in MESAS if m["id"] == mesa_id)
        if mesa["status"] == "libre":
            messagebox.showinfo("Ya libre", "La mesa ya está disponible.")
            return
        mesa["status"] = "libre"
        mesa["cliente"] = None
        mesa["hora"] = None
        actualizar_tree()
        messagebox.showinfo("Liberada", f"Mesa {mesa_id} liberada y disponible")
    
    tk.Button(frame_botones, text="Marcar como OCUPADA", bg="#FF4500", fg="#FFFFFF", font=("Arial",12,"bold"),
              command=marcar_ocupada, width=25).pack(side="left", padx=25, pady=10)
    tk.Button(frame_botones, text="Liberar Mesa", bg="#00AA00", fg="#FFFFFF", font=("Arial",12,"bold"),
              command=liberar_mesa, width=25).pack(side="left", padx=25, pady=10)
    tk.Button(frame_botones, text="Actualizar Vista", bg="#FFFF00", fg="#000000", font=("Arial",12,"bold"),
              command=actualizar_tree, width=25).pack(side="left", padx=25, pady=10)
    
    actualizar_tree()

# ==============================
# LOGIN EMPLEADO
# ==============================
def ventana_login_empleado():
    mostrar_logo_superior(frame_contenido)
    frm = tk.Frame(frame_contenido, bg="#FFFFFF", padx=70, pady=60, bd=4, relief="raised")
    frm.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.35, relheight=0.55)
    
    tk.Label(frm, text="LOGIN EMPLEADO", font=("Arial",24,"bold"), bg="#FFFFFF", fg="#000000").pack(pady=(0,30))
    
    tk.Label(frm, text="Usuario", font=("Arial",18), bg="#FFFFFF", fg="#000000").pack(anchor="w", padx=20)
    entry_usuario = tk.Entry(frm, font=("Arial",16), width=30, bg="#000000", fg="#FFFFFF", relief="solid", bd=1)
    entry_usuario.pack(pady=(5,15), padx=20, ipady=10, fill="x")
    
    tk.Label(frm, text="Contraseña", font=("Arial",18), bg="#FFFFFF", fg="#000000").pack(anchor="w", padx=20)
    entry_contrasena = tk.Entry(frm, show="*", font=("Arial",16), width=30, bg="#000000", fg="#FFFFFF", relief="solid", bd=1)
    entry_contrasena.pack(pady=(5,30), padx=20, ipady=10, fill="x")
    
    def intentar_login():
        if entry_usuario.get() == "empleado" and entry_contrasena.get() == "contrasena":
            actualizar_contenido(ventana_empleado_reservas, "empleado_reservas")
        else:
            messagebox.showerror("Error", "Credenciales incorrectas")
    
    tk.Button(frm, text="Ingresar", bg="#FFFF00", fg="#000000", font=("Arial",18,"bold"),
              command=intentar_login, width=20, height=2, relief="flat").pack(pady=10)

# ==============================
# INICIO
# ==============================
actualizar_contenido(ventana_principal_contenido)
ROOT.mainloop()