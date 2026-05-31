
import time

# colores ANSI
BLANCO = "\033[37m"
ROJO = "\033[91m"
VERDE = "\033[32m"
AMARILLO = "\033[93m"
AZUL = "\033[34m"
MAGENTA = "\033[95m"
CYAN = "\033[36m"

# funcion
def escribir_texto(texto, tiempo_total_por_texto, color, salto_de_linea, tiempo_de_espera_final):
    tiempo_de_espera_por_letra = tiempo_total_por_texto / len(texto)

    print(color, end= "")

    for letra in texto:
        time.sleep(tiempo_de_espera_por_letra)
        print(letra, end = "", flush= True)

    if salto_de_linea:
        print()
    if tiempo_de_espera_final:
        time.sleep(tiempo_de_espera_final)

    # (texto, timepo_total_por texto, color, salto_de_linea, tiempo_de_espera_final)
    # el tiempo es en segundos

letra = [
    ("I wanna da- ", 0.9, AMARILLO, True, None),
    ("I wanna dance in the lights...", 2.2, AMARILLO, True, None),
    ("I wanna ro- 🎶", 0.98, AMARILLO, True, None),
    ("I wanna rock your body ", 2.2, AMARILLO, True, None),
    ("I wanna go 🚀", 1, AMARILLO, True, None),
    ("I wanna go for a ride...", 2.45, AMARILLO, True, None),
    ("Hop in the music and ", 1.77, AMARILLO, True, None),
    ("rock your body ", 1.61, AMARILLO, True, None),
    ("Rock that body ", 1, AMARILLO, True, None),
    ("come on, come on", 1, AMARILLO, True, None),
    ("rock that body", 1, AMARILLO, True, None),
    ("(rock your body)", 1, BLANCO, True, None),
    ("Rock that body ", 1, AMARILLO, True, None),
    ("come on, come on", 0.7, AMARILLO, True, None),
    ("rock ", 0.3, MAGENTA, False, None),
    ("that ", 0.5, ROJO, False, None),
    ("boby ", 0.7, MAGENTA, False, None)

]
for texto, tiempo_total_por_texto, color, salto_de_linea, tiempo_de_espera_final in letra:
    escribir_texto(texto, tiempo_total_por_texto, color, salto_de_linea, tiempo_de_espera_final)