\# Detector de accesos sospechosos



Analiza bitácoras de inicio de sesión (con datos simulados) usando Python y SQLite.



\## Qué detecta

\- Fuerza bruta: 5 o más fallos desde una IP en 10 minutos.

\- Acceso exitoso después de una ráfaga de fallos.

\- Accesos exitosos fuera de horario (antes de las 7:00 o desde las 19:00).



\## Cómo ejecutarlo

```

python src/generar\_logs.py

python src/detector.py

```



\## Limitaciones

Las reglas son fijas y no analiza bitácoras en tiempo real.

