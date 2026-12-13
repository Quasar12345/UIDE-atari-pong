
# alt +60 < alt +62 >
# ATARI PONG 
# Jugador 1: W (subir) y S (bajar)
# Jugador 2: Flecha arriba y Flecha abajo 

import pygame

pygame.init()

# ---------- VARIABLES ----------
ancho = 800
alto = 600
pantalla = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Atari Pong")
reloj = pygame.time.Clock()
fuente = pygame.font.Font(None, 74)
blanco = (255, 255, 255)
negro = (0, 0, 0)

paleta1_y = 250          # posición vertical de la paleta izquierda
paleta2_y = 250          # posición vertical de la paleta derecha
altura_paleta = 100
velocidad_paleta = 8

pelota_x = 400           # posición de la pelota
pelota_y = 300
radio = 10
velocidad_x = 6          # cuánto se mueve la pelota por vuelta
velocidad_y = 6

puntos1 = 0
puntos2 = 0
max_puntos = 5
jugando = True

# ---------- BUCLE PRINCIPAL (while) ----------
# Cada vuelta del while es un fotograma del juego
while jugando:

    # for: revisa los eventos; si cierran la ventana, el juego termina
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jugando = False

    # --- 1. Leer el teclado y mover las paletas ---
    teclas = pygame.key.get_pressed() #Esta instrucción detecta qué teclas están presionadas en ese momento.

    if teclas[pygame.K_w]:
        paleta1_y = paleta1_y - velocidad_paleta     # subir
    if teclas[pygame.K_s]:
        paleta1_y = paleta1_y + velocidad_paleta     # bajar
    if teclas[pygame.K_UP]:
        paleta2_y = paleta2_y - velocidad_paleta
    if teclas[pygame.K_DOWN]:
        paleta2_y = paleta2_y + velocidad_paleta

    # --- 2. Las paletas no pueden salir de la pantalla ---
    if paleta1_y < 0:
        paleta1_y = 0
    if paleta1_y > alto - altura_paleta:
        paleta1_y = alto - altura_paleta
    if paleta2_y < 0:
        paleta2_y = 0
    if paleta2_y > alto - altura_paleta:
        paleta2_y = alto - altura_paleta

    # --- 3. Mover la pelota ---
    pelota_x = pelota_x + velocidad_x
    pelota_y = pelota_y + velocidad_y

    # --- 4. Rebote arriba y abajo ---
    if pelota_y <= radio and velocidad_y < 0:
        velocidad_y = -velocidad_y
    if pelota_y >= alto - radio and velocidad_y > 0:
        velocidad_y = -velocidad_y

    # --- 5. Rebote en las paletas ---
    # Paleta izquierda (ocupa de x=30 a x=40)
    if pelota_x - radio <= 40 and velocidad_x < 0:
        if pelota_y >= paleta1_y and pelota_y <= paleta1_y + altura_paleta:
            velocidad_x = -velocidad_x
    # Paleta derecha (empieza en x=760)
    if pelota_x + radio >= 760 and velocidad_x > 0:
        if pelota_y >= paleta2_y and pelota_y <= paleta2_y + altura_paleta:
            velocidad_x = -velocidad_x

    # --- 6. Puntos: si la pelota sale, el otro jugador anota ---
    if pelota_x < 0:                 # salió por la izquierda
        puntos2 = puntos2 + 1
        pelota_x = 400               # vuelve al centro
        pelota_y = 300
        velocidad_x = 6
    if pelota_x > ancho:             # salió por la derecha
        puntos1 = puntos1 + 1
        pelota_x = 400
        pelota_y = 300
        velocidad_x = -6

    # --- 7. ¿Alguien ganó? ---
    if puntos1 == max_puntos or puntos2 == max_puntos:
        jugando = False

    # --- 8. Dibujar todo ---
    pantalla.fill(negro)

    # for: dibuja la línea central, un trazo cada 30 píxeles
    for y in range(0, alto, 30):
        pygame.draw.rect(pantalla, blanco, (398, y, 4, 15))

    pygame.draw.rect(pantalla, blanco, (30, paleta1_y, 10, altura_paleta))
    pygame.draw.rect(pantalla, blanco, (760, paleta2_y, 10, altura_paleta))
    pygame.draw.circle(pantalla, blanco, (pelota_x, pelota_y), radio)

    texto1 = fuente.render(str(puntos1), True, blanco)
    texto2 = fuente.render(str(puntos2), True, blanco)
    pantalla.blit(texto1, (330, 20))
    pantalla.blit(texto2, (440, 20))

    pygame.display.flip()    # muestra lo dibujado
    reloj.tick(60)           # 60 fotogramas por segundo

# ---------- FIN DEL JUEGO ----------
if puntos1 == max_puntos:
    mensaje = "GANA EL JUGADOR 1"
elif puntos2 == max_puntos:
    mensaje = "GANA EL JUGADOR 2"
else:
    mensaje = ""             # cerraron la ventana antes de terminar

if mensaje != "":
    pantalla.fill(negro)
    texto = fuente.render(mensaje, True, blanco)
    pantalla.blit(texto, (190, 270))
    pygame.display.flip()
    pygame.time.wait(3000)

pygame.quit()




