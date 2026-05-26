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
        self.crear_interfaz()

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

        self.texto = tk.Text(frame_texto, height=12, wrap='word')
        self.texto.pack(fill='both', expand=True, padx=8, pady=8)
        self.texto.insert('1.0', 'Ejemplo: contacto@colegio.edu.co, +57 310 555 8899, 25/05/2026, https://gi.edu.co, ABC123, 1098765432')

        botones = ttk.Frame(self.tab_busqueda)
        botones.pack(fill='x', padx=10)
        ttk.Button(botones, text='Cargar archivo .txt', command=self.cargar_txt).pack(side='left', padx=5)
        ttk.Button(botones, text='Analizar texto', command=self.analizar_texto).pack(side='left', padx=5)
        ttk.Button(botones, text='Limpiar', command=self.limpiar_busqueda).pack(side='left', padx=5)

        frame_resultados = ttk.LabelFrame(self.tab_busqueda, text='Coincidencias encontradas')
        frame_resultados.pack(fill='both', expand=True, padx=10, pady=8)

        columnas = ('patron', 'valor', 'posicion', 'estado')
        self.tabla = ttk.Treeview(frame_resultados, columns=columnas, show='headings')
        for col, titulo, ancho in [
            ('patron', 'Patrón', 180), ('valor', 'Valor detectado', 350),
            ('posicion', 'Posición', 80), ('estado', 'Estado', 100)
        ]:
            self.tabla.heading(col, text=titulo)
            self.tabla.column(col, width=ancho)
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

        for fila, (nombre, validador, ejemplo) in enumerate(datos):
            ttk.Label(contenedor, text=nombre).grid(row=fila, column=0, sticky='w', padx=8, pady=6)
            entrada = ttk.Entry(contenedor, width=45)
            entrada.grid(row=fila, column=1, sticky='ew', padx=8, pady=6)
            entrada.insert(0, ejemplo)
            estado = ttk.Label(contenedor, text='Pendiente')
            estado.grid(row=fila, column=2, sticky='w', padx=8, pady=6)
            entrada.bind('<KeyRelease>', lambda e, n=nombre: self.validar_campo(n))
            self.campos[nombre] = (entrada, estado, validador)

        contenedor.columnconfigure(1, weight=1)
        ttk.Button(contenedor, text='Validar formulario', command=self.validar_formulario).grid(row=len(datos), column=1, sticky='e', padx=8, pady=12)

    def crear_tab_automata(self):
        frame = ttk.LabelFrame(self.tab_automata, text='Validación de correo mediante autómata')
        frame.pack(fill='both', expand=True, padx=10, pady=10)

        ttk.Label(frame, text='Correo a validar:').pack(anchor='w', padx=8, pady=5)
        self.correo_automata = ttk.Entry(frame, width=60)
        self.correo_automata.pack(fill='x', padx=8, pady=5)
        self.correo_automata.insert(0, 'estudiante@colegio.edu.co')
        ttk.Button(frame, text='Ejecutar autómata', command=self.ejecutar_automata).pack(anchor='w', padx=8, pady=5)
        self.salida_automata = tk.Text(frame, height=20, wrap='word')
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
            estado.config(text='✓ Válido', foreground='green')
        else:
            estado.config(text='✗ Inválido', foreground='red')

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
        self.salida_automata.insert('end', 'Resultado: ' + ('ACEPTADO' if aceptado else 'RECHAZADO') + '\n\n')
        self.salida_automata.insert('end', 'Traza del autómata:\n')
        self.salida_automata.insert('end', '\n'.join(traza))


if __name__ == '__main__':
    app = App()
    app.mainloop()
