import time
import vgamepad as vg

gamepad = vg.VX360Gamepad()

print("Controle virtual criado.")

# Pressiona A e move o analógico esquerdo para a direita
gamepad.press_button(
    button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A
)

gamepad.left_joystick_float(
    x_value_float=1.0,
    y_value_float=0.0
)

gamepad.update()

print("A pressionado e analógico movido.")
print("Mantenha este programa aberto!")

try:
    for i in range(30):
        print(f"Teste ativo: {30 - i}s")
        time.sleep(1)

finally:
    gamepad.reset()
    gamepad.update()
    print("Controle resetado.")