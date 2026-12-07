
import time
import vgamepad as vg

from controller.input_reader import InputReader

# Mapeamento dos botões físicos para o Xbox virtual
BUTTON_MAP = {
    "A": vg.XUSB_BUTTON.XUSB_GAMEPAD_A,
    "B": vg.XUSB_BUTTON.XUSB_GAMEPAD_B,
    "X": vg.XUSB_BUTTON.XUSB_GAMEPAD_X,
    "Y": vg.XUSB_BUTTON.XUSB_GAMEPAD_Y,
    "LB": vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER,
    "RB": vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER,
    "BACK": vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK,
    "START": vg.XUSB_BUTTON.XUSB_GAMEPAD_START,
    "L3": vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB,
    "R3": vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB,
}

DPAD_MAP = {
    "UP": vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP,
    "DOWN": vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN,
    "LEFT": vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT,
    "RIGHT": vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT,
}


def main():
    reader = InputReader()
    gamepad = vg.VX360Gamepad()

    print("VINIK conectado!")
    print("Xbox virtual conectado!")
    print("Pressione Ctrl+C para encerrar.")

    try:
        while True:
            state = reader.read()

            # Botões
            for name, button in BUTTON_MAP.items():
                if state["buttons"].get(name, False):
                    gamepad.press_button(button=button)
                else:
                    gamepad.release_button(button=button)

            # Direcional
            for name, button in DPAD_MAP.items():
                if state["dpad"][name]:
                    gamepad.press_button(button=button)
                else:
                    gamepad.release_button(button=button)

            # Analógicos
            axes = state["axes"]

            gamepad.left_joystick_float(
                x_value_float=axes["LEFT_X"],
                y_value_float=axes["LEFT_Y"]
            )

            gamepad.right_joystick_float(
                x_value_float=axes["RIGHT_X"],
                y_value_float=axes["RIGHT_Y"]
            )

            # L2 e R2: botões digitais convertidos em gatilhos
            gamepad.left_trigger(
                value=255 if state["buttons"]["LT"] else 0
            )

            gamepad.right_trigger(
                value=255 if state["buttons"]["RT"] else 0
            )

            gamepad.update()
            time.sleep(0.005)

    except KeyboardInterrupt:
        print("\nEncerrando...")

    finally:
        gamepad.reset()
        gamepad.update()
        reader.close()


if __name__ == "__main__":
    main()
