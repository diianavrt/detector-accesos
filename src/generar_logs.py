import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

USUARIOS = ["ana", "luis", "marta", "admin"]
inicio = datetime(2026, 1, 5, 8, 0)
eventos = []

# Actividad normal
for _ in range(200):
    fecha = inicio + timedelta(minutes=random.randint(0, 600))
    usuario = random.choice(USUARIOS)
    ip = f"192.168.1.{random.randint(10, 30)}"
    exito = int(random.random() > 0.1)
    eventos.append((fecha, usuario, ip, exito))

# Ataque simulado: 15 fallos seguidos y un acceso exitoso
ataque = inicio + timedelta(hours=3)
for i in range(16):
    fecha = ataque + timedelta(seconds=20 * i)
    eventos.append((fecha, "admin", "203.0.113.50", int(i == 15)))

# Acceso fuera de horario
eventos.append((datetime(2026, 1, 5, 2, 30), "marta", "192.168.1.15", 1))

salida = Path(__file__).parent.parent / "data" / "accesos.csv"
salida.parent.mkdir(exist_ok=True)
with salida.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["fecha", "usuario", "ip", "exito"])
    writer.writerows(sorted(eventos))

print(f"{len(eventos)} eventos guardados en {salida}")