"""
Definición de reglas del proyecto.
No se usa la librería re. Cada patrón se valida mediante funciones propias.
"""

MESES_31 = {1, 3, 5, 7, 8, 10, 12}
MESES_30 = {4, 6, 9, 11}


def es_digito(c: str) -> bool:
    return '0' <= c <= '9'


def es_letra(c: str) -> bool:
    return ('a' <= c.lower() <= 'z') or c in 'áéíóúñüÁÉÍÓÚÑÜ'


def es_alnum(c: str) -> bool:
    return es_letra(c) or es_digito(c)


def es_bisiesto(anio: int) -> bool:
    return anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0)


def fecha_valida(dia: int, mes: int, anio: int) -> bool:
    if anio < 1900 or anio > 2100 or mes < 1 or mes > 12 or dia < 1:
        return False
    if mes in MESES_31:
        return dia <= 31
    if mes in MESES_30:
        return dia <= 30
    return dia <= (29 if es_bisiesto(anio) else 28)


def validar_email(valor: str) -> bool:
    valor = valor.strip()
    if valor.count('@') != 1:
        return False
    usuario, dominio = valor.split('@')
    if not usuario or not dominio or '.' not in dominio:
        return False
    permitidos_usuario = set('._%+-')
    for c in usuario:
        if not (es_alnum(c) or c in permitidos_usuario):
            return False
    partes = dominio.split('.')
    if len(partes[-1]) < 2:
        return False
    for parte in partes:
        if not parte:
            return False
        for c in parte:
            if not (es_alnum(c) or c == '-'):
                return False
    return True


def validar_telefono(valor: str) -> bool:
    limpio = ''.join(c for c in valor if c not in ' ()-')
    if limpio.startswith('+'):
        limpio = limpio[1:]
    return limpio.isdigit() and 7 <= len(limpio) <= 13


def validar_fecha(valor: str) -> bool:
    valor = valor.strip()
    separador = '/' if '/' in valor else '-' if '-' in valor else None
    if separador is None:
        return False
    partes = valor.split(separador)
    if len(partes) != 3 or not all(p.isdigit() for p in partes):
        return False
    if len(partes[0]) == 4:  # yyyy-mm-dd
        anio, mes, dia = map(int, partes)
    else:  # dd/mm/yyyy o dd-mm-yyyy
        dia, mes, anio = map(int, partes)
    return fecha_valida(dia, mes, anio)


def validar_url(valor: str) -> bool:
    valor = valor.strip().lower()
    if not (valor.startswith('http://') or valor.startswith('https://')):
        return False
    cuerpo = valor.split('://', 1)[1]
    return '.' in cuerpo and ' ' not in cuerpo and len(cuerpo.split('.')[-1]) >= 2


def validar_placa(valor: str) -> bool:
    v = valor.strip().upper().replace('-', '')
    if len(v) == 6:  # ABC123
        return all(es_letra(c) for c in v[:3]) and all(es_digito(c) for c in v[3:])
    if len(v) == 5:  # ABC12, común en motos en algunos contextos
        return all(es_letra(c) for c in v[:3]) and all(es_digito(c) for c in v[3:])
    return False


def validar_documento(valor: str) -> bool:
    v = valor.strip().replace('.', '').replace('-', '')
    return v.isdigit() and 6 <= len(v) <= 12


def validar_usuario(valor: str) -> bool:
    v = valor.strip()
    if not 4 <= len(v) <= 20:
        return False
    if not (es_letra(v[0]) or v[0] == '_'):
        return False
    return all(es_alnum(c) or c == '_' for c in v)


def validar_password(valor: str) -> bool:
    if len(valor) < 8:
        return False
    tiene_mayus = any('A' <= c <= 'Z' for c in valor)
    tiene_minus = any('a' <= c <= 'z' for c in valor)
    tiene_numero = any(es_digito(c) for c in valor)
    tiene_simbolo = any(c in '!@#$%&*._+-' for c in valor)
    return tiene_mayus and tiene_minus and tiene_numero and tiene_simbolo
