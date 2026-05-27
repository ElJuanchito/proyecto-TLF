import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from scanner import buscar_patrones
from patterns import (
    validar_email, validar_telefono, validar_fecha, validar_url,
    validar_placa, validar_documento, validar_usuario, validar_password
)
from automata import validar_email_automata


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Búsqueda y validación de patrones')
        self.geometry('1050x700')
        self.minsize(900, 600)
        self.configurar_estilo()
        self.crear_interfaz()

    def configurar_estilo(self):
        estilo = ttk.Style()
        estilo.theme_use('clam')

        COLOR_FONDO = '#f5f6fa'
        COLOR_PRIMARIO = '#2c3e7a'
        COLOR_ACENTO = '#3498db'
        COLOR_EXITO = '#27ae60'
        COLOR_ERROR = '#e74c3c'
        COLOR_BLANCO = '#ffffff'
        COLOR_BORDE = '#dcdde1'
        COLOR_TEXTO = '#2d3436'

        estilo.configure('.', font=('Segoe UI', 10), background=COLOR_FONDO, foreground=COLOR_TEXTO)
        estilo.configure('TFrame', background=COLOR_FONDO)
        estilo.configure('TLabel', background=COLOR_FONDO, foreground=COLOR_TEXTO)
        estilo.configure('TLabelframe', background=COLOR_FONDO, foreground=COLOR_PRIMARIO,
                         font=('Segoe UI', 10, 'bold'), relief='solid', borderwidth=1)
        estilo.configure('TLabelframe.Label', background=COLOR_FONDO, foreground=COLOR_PRIMARIO,
                         font=('Segoe UI', 10, 'bold'))
        estilo.configure('TNotebook', background=COLOR_FONDO, tabmargins=[2, 5, 2, 0])
        estilo.configure('TNotebook.Tab', background=COLOR_BORDE, foreground=COLOR_TEXTO,
                         font=('Segoe UI', 10), padding=[14, 6])
        estilo.map('TNotebook.Tab', background=[('selected', COLOR_PRIMARIO)],
                   foreground=[('selected', COLOR_BLANCO)])
        estilo.configure('TButton', background=COLOR_ACENTO, foreground=COLOR_BLANCO,
                         font=('Segoe UI', 10), borderwidth=0, focuscolor='none', padding=[12, 6])
        estilo.map('TButton', background=[('active', '#2980b9'), ('pressed', '#1f618d')])
        estilo.configure('Success.TButton', background=COLOR_EXITO, foreground=COLOR_BLANCO)
        estilo.map('Success.TButton', background=[('active', '#1e8449')])

        estilo.configure('Treeview', background=COLOR_BLANCO, foreground=COLOR_TEXTO,
                         rowheight=32, fieldbackground=COLOR_BLANCO, borderwidth=0,
                         font=('Consolas', 10))
        estilo.configure('Treeview.Heading', background=COLOR_PRIMARIO, foreground=COLOR_BLANCO,
                         font=('Segoe UI', 10, 'bold'), relief='flat', borderwidth=0)
        estilo.map('Treeview.Heading', background=[('active', '#34495e')])
        estilo.map('Treeview', background=[('selected', '#d5e8f8')],
                   foreground=[('selected', COLOR_TEXTO)])

        estilo.configure('Status.TLabel', font=('Segoe UI', 10, 'bold'), padding=[4, 2], background=COLOR_FONDO, foreground='#636e72')
        estilo.configure('Valid.TLabel', font=('Segoe UI', 10, 'bold'), padding=[4, 2], background=COLOR_FONDO, foreground=COLOR_EXITO)
        estilo.configure('Invalid.TLabel', font=('Segoe UI', 10, 'bold'), padding=[4, 2], background=COLOR_FONDO, foreground=COLOR_ERROR)
        estilo.configure('Heading.TLabel', font=('Segoe UI', 12, 'bold'), foreground=COLOR_PRIMARIO)

    def crear_interfaz(self):
        notebook = ttk.Notebook(self)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)

        self.tab_busqueda = ttk.Frame(notebook)
        self.tab_formulario = ttk.Frame(notebook)
        self.tab_automata = ttk.Frame(notebook)

        notebook.add(self.tab_busqueda, text='Búsqueda en textos')
        notebook.add(self.tab_formulario, text='Formulario validado')
        notebook.add(self.tab_automata, text='Autómata de correo')

        self.crear_tab_busqueda()
        self.crear_tab_formulario()
        self.crear_tab_automata()

    def crear_tab_busqueda(self):
        frame_texto = ttk.LabelFrame(self.tab_busqueda, text='Texto o archivo a analizar')
        frame_texto.pack(fill='both', expand=True, padx=10, pady=8)

        self.texto = tk.Text(frame_texto, height=12, wrap='word',
                              font=('Consolas', 11), relief='flat', borderwidth=2,
                              insertbackground='#2c3e7a', padx=6, pady=6)
        self.texto.pack(fill='both', expand=True, padx=8, pady=8)
        self.texto.insert('1.0', 'Ejemplo: contacto@colegio.edu.co, +57 310 555 8899, 25/05/2026, https://gi.edu.co, ABC123, 1098765432')

        botones = ttk.Frame(self.tab_busqueda)
        botones.pack(fill='x', padx=10)
        ttk.Button(botones, text='Cargar archivo .txt', command=self.cargar_txt).pack(side='left', padx=4)
        ttk.Button(botones, text='Analizar texto', command=self.analizar_texto, style='Success.TButton').pack(side='left', padx=4)
        ttk.Button(botones, text='Limpiar', command=self.limpiar_busqueda).pack(side='left', padx=4)

        frame_resultados = ttk.LabelFrame(self.tab_busqueda, text='Coincidencias encontradas')
        frame_resultados.pack(fill='both', expand=True, padx=10, pady=8)

        columnas = ('patron', 'valor', 'posicion', 'estado')
        self.tabla = ttk.Treeview(frame_resultados, columns=columnas, show='headings',
                                   selectmode='browse')
        for col, titulo, ancho in [
            ('patron', 'Patrón', 180), ('valor', 'Valor detectado', 350),
            ('posicion', 'Posición', 80), ('estado', 'Estado', 100)
        ]:
            self.tabla.heading(col, text=titulo)
            self.tabla.column(col, width=ancho, anchor='center')
        self.tabla.pack(fill='both', expand=True, padx=8, pady=8)

    def crear_tab_formulario(self):
        contenedor = ttk.LabelFrame(self.tab_formulario, text='Validación de entradas')
        contenedor.pack(fill='both', expand=True, padx=10, pady=10)

        self.campos = {}
        datos = [
            ('Correo electrónico', validar_email, 'usuario@dominio.com'),
            ('Teléfono', validar_telefono, '+57 310 555 8899'),
            ('Fecha', validar_fecha, '25/05/2026'),
            ('URL', validar_url, 'https://gi.edu.co'),
            ('Placa', validar_placa, 'ABC123'),
            ('Documento', validar_documento, '1098765432'),
            ('Usuario', validar_usuario, 'usuario_2026'),
            ('Contraseña segura', validar_password, 'Clave2026!'),
        ]

        self._crear_formulario(contenedor, datos)

    def _crear_formulario(self, contenedor, datos):
        for fila, (nombre, validador, ejemplo) in enumerate(datos):
            ttk.Label(contenedor, text=nombre, width=26, anchor='w').grid(row=fila, column=0, sticky='w', padx=(12, 4), pady=7)
            entrada = ttk.Entry(contenedor, width=45, font=('Consolas', 11))
            entrada.grid(row=fila, column=1, sticky='ew', padx=4, pady=7)
            entrada.insert(0, ejemplo)
            estado = ttk.Label(contenedor, text='⏳ Pendiente', style='Status.TLabel', width=16, anchor='center')
            estado.grid(row=fila, column=2, sticky='w', padx=4, pady=7)
            entrada.bind('<KeyRelease>', lambda e, n=nombre: self.validar_campo(n))
            self.campos[nombre] = (entrada, estado, validador)

        contenedor.columnconfigure(1, weight=1)
        ttk.Button(contenedor, text='Validar formulario', command=self.validar_formulario,
                   style='Success.TButton').grid(row=len(datos), column=1, sticky='e', padx=4, pady=(6, 12))

    def crear_tab_automata(self):
        frame = ttk.LabelFrame(self.tab_automata, text='Validación de correo mediante autómata')
        frame.pack(fill='both', expand=True, padx=10, pady=10)

        ttk.Label(frame, text='Correo a validar:', style='Heading.TLabel').pack(anchor='w', padx=8, pady=(8, 2))
        self.correo_automata = ttk.Entry(frame, width=60, font=('Consolas', 12))
        self.correo_automata.pack(fill='x', padx=8, pady=(2, 8))
        self.correo_automata.insert(0, 'estudiante@colegio.edu.co')
        ttk.Button(frame, text='Ejecutar autómata', command=self.ejecutar_automata,
                   style='Success.TButton').pack(anchor='w', padx=8, pady=(0, 8))
        self.salida_automata = tk.Text(frame, height=20, wrap='word',
                                       font=('Consolas', 11), relief='flat', borderwidth=2,
                                       padx=8, pady=8)
        self.salida_automata.pack(fill='both', expand=True, padx=8, pady=8)

    def cargar_txt(self):
        ruta = filedialog.askopenfilename(filetypes=[('Archivos de texto', '*.txt'), ('Todos', '*.*')])
        if not ruta:
            return
        try:
            with open(ruta, 'r', encoding='utf-8') as archivo:
                contenido = archivo.read()
            self.texto.delete('1.0', 'end')
            self.texto.insert('1.0', contenido)
        except Exception as e:
            messagebox.showerror('Error', f'No se pudo cargar el archivo:\n{e}')

    def analizar_texto(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        texto = self.texto.get('1.0', 'end')
        resultados = buscar_patrones(texto)
        for r in resultados:
            self.tabla.insert('', 'end', values=(r['patron'], r['valor'], r['posicion'], r['estado']))
        if not resultados:
            messagebox.showinfo('Resultado', 'No se encontraron patrones válidos.')

    def limpiar_busqueda(self):
        self.texto.delete('1.0', 'end')
        for item in self.tabla.get_children():
            self.tabla.delete(item)

    def validar_campo(self, nombre):
        entrada, estado, validador = self.campos[nombre]
        valor = entrada.get()
        if validador(valor):
            estado.config(text='✓ Válido', style='Valid.TLabel')
        else:
            estado.config(text='✗ Inválido', style='Invalid.TLabel')

    def validar_formulario(self):
        errores = []
        for nombre in self.campos:
            self.validar_campo(nombre)
            entrada, _, validador = self.campos[nombre]
            if not validador(entrada.get()):
                errores.append(nombre)
        if errores:
            messagebox.showwarning('Formulario incompleto', 'Revise estos campos:\n- ' + '\n- '.join(errores))
        else:
            messagebox.showinfo('Formulario aceptado', 'Todos los campos cumplen las reglas sintácticas.')

    def ejecutar_automata(self):
        correo = self.correo_automata.get()
        aceptado, traza = validar_email_automata(correo)
        self.salida_automata.delete('1.0', 'end')
        self.salida_automata.tag_config('resultado_valido', foreground='#27ae60', font=('Segoe UI', 12, 'bold'))
        self.salida_automata.tag_config('resultado_invalido', foreground='#e74c3c', font=('Segoe UI', 12, 'bold'))
        self.salida_automata.tag_config('encabezado', foreground='#2c3e7a', font=('Segoe UI', 11, 'bold'))
        self.salida_automata.tag_config('traza', foreground='#2d3436', font=('Consolas', 11))
        resultado = '✓ ACEPTADO' if aceptado else '✗ RECHAZADO'
        tag = 'resultado_valido' if aceptado else 'resultado_invalido'
        self.salida_automata.insert('end', resultado + '\n\n', tag)
        self.salida_automata.insert('end', 'Traza del autómata:\n', 'encabezado')
        for linea in traza:
            self.salida_automata.insert('end', linea + '\n', 'traza')


if __name__ == '__main__':
    app = App()
    app.mainloop()
