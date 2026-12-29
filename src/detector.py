import csv
import sqlite3
import sys
from collections import defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path

DATA = Path(__file__).parent.parent / "data"
LIMITE = 5
VENTANA = timedelta(minutes=10)


def cargar(con):
    con.execute("DROP TABLE IF EXISTS accesos")
    con.execute("CREATE TABLE accesos (fecha TEXT, usuario TEXT, ip TEXT, exito INTEGER)")
    with open(sys.argv[1] if len(sys.argv) > 1 else DATA / "accesos.csv", newline="") as f:
        con.executemany(
            "INSERT INTO accesos VALUES (:fecha, :usuario, :ip, :exito)",
            csv.DictReader(f),
        )


def detectar(con):
    fallos = defaultdict(deque)  # fallos recientes de cada IP
    avisadas = set()
    consulta = "SELECT fecha, usuario, ip, exito FROM accesos ORDER BY fecha"

    for fecha, usuario, ip, exito in con.execute(consulta):
        momento = datetime.fromisoformat(fecha)
        recientes = fallos[ip]
        while recientes and momento - recientes[0] > VENTANA:
            recientes.popleft()

        if exito:
            if len(recientes) >= LIMITE:
                print(f"[CRITICO] {fecha}: {ip} entro como '{usuario}' tras {len(recientes)} fallos")
            recientes.clear()
            avisadas.discard(ip)
            if not 7 <= momento.hour < 19:
                print(f"[AVISO] {fecha}: acceso de '{usuario}' fuera de horario desde {ip}")
        else:
            recientes.append(momento)
            if len(recientes) >= LIMITE and ip not in avisadas:
                print(f"[ALERTA] {fecha}: posible fuerza bruta desde {ip}")
                avisadas.add(ip)


con = sqlite3.connect(DATA / "accesos.db")
with con:
    cargar(con)
detectar(con)
con.close() 