# Proyecto: Búsqueda y validación de patrones en textos y sistemas interactivos

Aplicación desarrollada en Python con interfaz gráfica Tkinter.

## Características

- Búsqueda de patrones en textos escritos o archivos `.txt`.
- Validación de correos, teléfonos, fechas, URL, placas y documentos.
- Formulario interactivo con validación en tiempo real.
- Autómata finito determinista para validar correos electrónicos simples.
- No usa la librería `re` de Python.

## Ejecutar

```bash
python main.py
```

## Archivos

- `main.py`: interfaz gráfica.
- `patterns.py`: reglas de validación manual.
- `scanner.py`: búsqueda de patrones en texto.
- `automata.py`: autómata para correo electrónico.
- `casos_prueba.csv`: tabla de pruebas exitosas y fallidas.

## Requisito

Python 3.10 o superior. Tkinter normalmente viene incluido con Python.
