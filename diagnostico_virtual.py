import vgamepad as vg
import time

gamepad = vg.VX360Gamepad()

print("Controle virtual criado.")
print("Pressione ENTER para enviar A.")

input()

gamepad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
gamepad.update()

print("Comando A enviado.")
print("Aguardando 10 segundos...")

time.sleep(10)

gamepad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
gamepad.update()

print("Comando A liberado.")
gamepad.reset()
gamepad.update()