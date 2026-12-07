
import pygame
import time

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("Nenhum controle encontrado!")
    raise SystemExit

joy = pygame.joystick.Joystick(0)
joy.init()

print(f"Controle: {joy.get_name()}")
print(f"Total de botoes: {joy.get_numbuttons()}")

def aguardar_liberacao():
    while True:
        pygame.event.pump()
        if not any(joy.get_button(i) for i in range(joy.get_numbuttons())):
            break
        time.sleep(0.01)

def capturar_botao(nome):
    input(f"\nPressione ENTER e depois aperte {nome}...")

    aguardar_liberacao()

    while True:
        pygame.event.pump()

        for i in range(joy.get_numbuttons()):
            if joy.get_button(i):
                print(f"{nome} = BOTAO {i}")
                aguardar_liberacao()
                return i

        time.sleep(0.01)

mapeamento = {}

botoes = [
    "Triangulo",
    "Circulo",
    "Cruz",
    "Quadrado",
    "L1",
    "R1",
    "L2",
    "R2",
    "Analog",
    "Start",
]

for nome in botoes:
    mapeamento[nome] = capturar_botao(nome)

print("\n===== MAPEAMENTO FINAL =====")

for nome, indice in mapeamento.items():
    print(f"{nome}: {indice}")

pygame.quit()
