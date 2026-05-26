"""
Ejemplo de autómata finito determinista para validar correos sencillos.
Estados:
q0 inicio, q1 usuario, q2 arroba, q3 dominio, q4 punto, q5 extensión final.
"""
from patterns import es_alnum


def tipo_caracter(c: str) -> str:
    if es_alnum(c) or c in '._%+-':
        return 'u'
    if c == '@':
        return '@'
    if c == '.':
        return '.'
    if c == '-':
        return '-'
    return 'otro'


def validar_email_automata(cadena: str):
    estado = 'q0'
    traza = []
    extension = 0

    for c in cadena.strip():
        anterior = estado
        if estado == 'q0':
            estado = 'q1' if tipo_caracter(c) == 'u' and c != '.' else 'error'
        elif estado == 'q1':
            if c == '@':
                estado = 'q2'
            elif tipo_caracter(c) == 'u':
                estado = 'q1'
            else:
                estado = 'error'
        elif estado == 'q2':
            estado = 'q3' if es_alnum(c) else 'error'
        elif estado == 'q3':
            if c == '.':
                estado = 'q4'
                extension = 0
            elif es_alnum(c) or c == '-':
                estado = 'q3'
            else:
                estado = 'error'
        elif estado == 'q4':
            if es_alnum(c):
                estado = 'q5'
                extension = 1
            else:
                estado = 'error'
        elif estado == 'q5':
            if es_alnum(c):
                extension += 1
                estado = 'q5'
            elif c == '.':
                estado = 'q4'
                extension = 0
            else:
                estado = 'error'
        traza.append(f'{anterior} --{c}--> {estado}')
        if estado == 'error':
            break

    aceptado = estado == 'q5' and extension >= 2
    return aceptado, traza
