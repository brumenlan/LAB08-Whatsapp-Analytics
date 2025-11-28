from collections import namedtuple, Counter, defaultdict
from datetime import date

# Nombres de los días de la semana
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

Mensaje = namedtuple('Mensaje', ['fecha', 'hora', 'usuario', 'texto'])

def calcula_rango_fechas(mensajes: list[Mensaje])-> tuple[date, date] | None:
    """
    Devuelve el rango de fechas de los mensajes recibidos.

    Parametros:
    mensajes (list[Mensaje]): Lista de mensajes (ordenados cronológicamente).

    Devuelve:
    tuple[date, date] | None: Tupla con la fecha del primer y último mensaje, o None si la lista está vacía.
    """
    if mensajes == list():
        return None
    primer_mensaje = mensajes[0]
    ultimo_mensaje = mensajes[-1]
    return (primer_mensaje.fecha, ultimo_mensaje.fecha)

def filtra_mensajes_por_fechas(mensajes: list[Mensaje], fecha_inicio: date|None=None, fecha_fin: date|None=None) -> list[Mensaje]:
    """
    Filtra los mensajes comprendidos entre dos fechas (inclusive). Si
    alguna de las fechas es None, no se aplica ese límite.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    fecha_inicio (date|None): Fecha de inicio (inclusive) o None.
    fecha_fin (date|None): Fecha de fin (inclusive) o None.

    Devuelve:
    list[Mensaje]: Lista de mensajes filtrados.
    """
    res = list()
    if fecha_inicio == None and fecha_fin == None:
        for m in mensajes:
            res.append(m)
    elif fecha_inicio == None:
        for m in mensajes:
            if m.fecha <= fecha_fin:
                res.append(m)
    elif fecha_fin == None:
        for m in mensajes:
            if fecha_inicio <= m.fecha:
                res.append(m)
    else:
        for m in mensajes:
            if fecha_inicio <= m.fecha <= fecha_fin:
                res.append(m)
    return res

def cuenta_mensajes_por_usuario(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por usuario.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por usuario.
    """
    # res = defaultdict(int)
    # for m in mensajes:
    #     res[m.usuario] += 1
    # return res
    usuarios = [m.usuario for m in mensajes]
    return Counter(usuarios)

def cuenta_mensajes_por_hora(mensajes: list[Mensaje]) -> dict[int, int]:
    """
    Devuelve un diccionario con el número de mensajes por hora del día (0-23).

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[int, int]: Diccionario con el conteo de mensajes por hora.
    """    
    return Counter(m.hora.hour for m in mensajes)
    
def cuenta_mensajes_por_dia_semana(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por día de la semana.
    Las claves deben ser los nombres de los días: Lunes, Martes...

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por día de la semana.
    """
    diccionario_num = Counter(m.fecha.weekday() for m in mensajes)
    return {dia: diccionario_num.get(i, 0) for i, dia in enumerate(DIAS_SEMANA)}

def calcula_longitud_media_por_usuario(mensajes: list[Mensaje]) -> dict[str, float]:
    """
    Devuelve un diccionario con la longitud media de los mensajes por usuario.

    Parámetros: 
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, float]: Diccionario con la longitud media de los mensajes por usuario.
    """
    aux = defaultdict(list)
    for m in mensajes:
        aux[m.usuario].append(len(m.texto))

    res = dict()
    for c, v in aux.items():
        res[c] = sum(v)/len(v)
    return res

def detecta_dia_mas_activo(mensajes: list[Mensaje]) -> tuple[date, int]|None:
    """Devuelve una tupla (fecha, numero_mensajes) del día con más actividad.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    tuple[date, int]|None: Tupla con la fecha y el número de mensajes, o None si no hay mensajes.
    """
    # TODO: Ejercicio 5
    pass

def analiza_palabras_caracteristicas(mensajes: list[Mensaje], usuario: str, n: int = 100) -> list[tuple[str, int]]:
    """
    Devuelve un diccionario con las n palabras más características de un usuario y sus recuentos. 
    Los recuentos se calculan sumando las apariciones de las palabras en mensajes del usuario y restando las 
    apariciones de esas palabras en mensajes de otros usuarios.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    usuario (str): Nombre del usuario a analizar.
    n (int): Número de palabras más frecuentes a devolver.

    Devuelve:
    list[tuple[str, int]]: Lista con las n palabras más frecuentes y su conteo.
    """
    # TODO: Ejercicio 6
    pass
