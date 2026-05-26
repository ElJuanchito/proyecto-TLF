"""
Motor simple de búsqueda de patrones sin usar re.
Explora el texto token por token y valida con reglas manuales.
"""
from patterns import (
    validar_email, validar_telefono, validar_fecha, validar_url,
    validar_placa, validar_documento
)

SEPARADORES = set(' \n\t,;:()[]{}<>"\'')


def tokenizar(texto: str):
    tokens = []
    actual = ''
    inicio = 0
    for i, c in enumerate(texto):
        if c in SEPARADORES:
            if actual:
                tokens.append((actual, inicio, i))
                actual = ''
        else:
            if not actual:
                inicio = i
            actual += c
    if actual:
        tokens.append((actual, inicio, len(texto)))
    return tokens


def limpiar_token(token: str) -> str:
    return token.strip('.,;:!?()[]{}<>"\'')


def buscar_patrones(texto: str):
    resultados = []
    vistos = set()
    validadores = [
        ('Correo electrónico', validar_email),
        ('Teléfono', validar_telefono),
        ('Fecha', validar_fecha),
        ('URL', validar_url),
        ('Placa de vehículo', validar_placa),
        ('Documento/Código', validar_documento),
    ]

    for token, inicio, fin in tokenizar(texto):
        limpio = limpiar_token(token)
        if not limpio:
            continue
        for nombre, validador in validadores:
            if validador(limpio):
                clave = (nombre, limpio, inicio)
                if clave not in vistos:
                    vistos.add(clave)
                    resultados.append({
                        'patron': nombre,
                        'valor': limpio,
                        'posicion': inicio,
                        'estado': 'Aceptado'
                    })
    return resultados
