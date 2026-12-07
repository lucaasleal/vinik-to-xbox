
import pygame
import time

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("Nenhum controle encontrado!")
    input()
    raise SystemExit

print("Controles encontrados:")

for i in range(pygame.joystick.get_count()):
    joy = pygame.joystick.Joystick(i)
    joy.init()

    print(f"\n[{i}] {joy.get_name()}")
    print("Botões:", joy.get_numbuttons())
    print("Eixos:", joy.get_numaxes())
    print("Hats:", joy.get_numhats())

# Vamos utilizar o primeiro controle
joy = pygame.joystick.Joystick(0)

botoes_anteriores = [0] * joy.get_numbuttons()
eixos_anteriores = [0.0] * joy.get_numaxes()

print("\nTeste iniciado! Pressione os botões e movimente os analógicos.")
print("CTRL+C para sair.\n")

try:
    while True:
        pygame.event.pump()

        for i in range(joy.get_numbuttons()):
            estado = joy.get_button(i)

            if estado != botoes_anteriores[i]:
                print(f"BOTAO {i}: {'PRESSIONADO' if estado else 'SOLTO'}")
                botoes_anteriores[i] = estado

        for i in range(joy.get_numaxes()):
            valor = joy.get_axis(i)

            if abs(valor - eixos_anteriores[i]) > 0.08:
                print(f"EIXO {i}: {valor:+.3f}")
                eixos_anteriores[i] = valor

        for i in range(joy.get_numhats()):
            valor = joy.get_hat(i)

            if valor != (0, 0):
                print(f"HAT {i}: {valor}")

        time.sleep(0.01)

except KeyboardInterrupt:
    print("\nTeste encerrado.")

pygame.quit()
