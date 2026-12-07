
# ATARI PONG - PARTE 1
import pygame

pygame.init() #inicia moulos

# VARIABLES
ancho = 800
alto = 600
pantalla = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Atari Pong")

blanco = (255, 255, 255)
negro = (0, 0, 0)

paleta1_y = 250
paleta2_y = 250
altura_paleta = 100
velocidad_paleta = 8

pelota_x = 400
pelota_y = 300
velocidad_x = 6
velocidad_y = 6
radio = 10

#Crear el reloj y la variable del juego
reloj = pygame.time.Clock()
jugando = True

# BUCLE PRINCIPAL
while jugando:
    # Detectar eventos
    # Obtiene los eventos que han ocurrido en Pygame.
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jugando = False

    # Leer teclado
    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_w]:
        paleta1_y -= velocidad_paleta
    if teclas[pygame.K_s]:
        paleta1_y += velocidad_paleta

    if teclas[pygame.K_UP]:
        paleta2_y -= velocidad_paleta
    if teclas[pygame.K_DOWN]:
        paleta2_y += velocidad_paleta

    # Limitar paletas
    paleta1_y = max(0, min(paleta1_y, alto - altura_paleta))
    paleta2_y = max(0, min(paleta2_y, alto - altura_paleta))

    # Mover pelota
    #Si la pelota está en X = 400 y su velocidad es 6:
    # 400 + 6 = 406

    pelota_x += velocidad_x
    pelota_y += velocidad_y

    # Dibujar pantalla
    pantalla.fill(negro)

    pygame.draw.rect(pantalla, blanco, (30, paleta1_y, 10, altura_paleta))
    pygame.draw.rect(pantalla, blanco, (760, paleta2_y, 10, altura_paleta))
    pygame.draw.circle(pantalla, blanco, (pelota_x, pelota_y), radio)

    pygame.display.flip() #actualiza la pantalla
    #Actualiza la ventana y muestra todo lo que acabamos de dibujar. Sin esta instrucción, los cambios que hacemos en pantalla no se mostrarían correctamente.
    reloj.tick(60)

pygame.quit()

