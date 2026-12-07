
import pygame

from controller.button_mapping import (
    BUTTON_MAPPING,
    AXIS_MAPPING,
    DPAD_HAT,
)


class InputReader:

    def __init__(self, controller_id=0):
        pygame.init()
        pygame.joystick.init()

        if pygame.joystick.get_count() <= controller_id:
            raise RuntimeError("Controle nao encontrado!")

        self.joystick = pygame.joystick.Joystick(controller_id)
        self.joystick.init()

        print(f"Controle conectado: {self.joystick.get_name()}")

    def read(self):
        # Atualiza os eventos do joystick
        pygame.event.pump()

        # Leitura dos botoes
        buttons = {
            name: bool(self.joystick.get_button(index))
            for name, index in BUTTON_MAPPING.items()
        }

        # Leitura dos eixos
        axes = {
            name: self.joystick.get_axis(index)
            for name, index in AXIS_MAPPING.items()
        }

        # Padroniza o sentido vertical:
        # positivo = para cima
        axes["LEFT_Y"] *= -1
        axes["RIGHT_Y"] *= -1

        # Leitura do direcional digital
        hat_x, hat_y = self.joystick.get_hat(DPAD_HAT)

        dpad = {
            "UP": hat_y == 1,
            "DOWN": hat_y == -1,
            "LEFT": hat_x == -1,
            "RIGHT": hat_x == 1,
        }

        return {
            "buttons": buttons,
            "axes": axes,
            "dpad": dpad,
        }

    def close(self):
        self.joystick.quit()
        pygame.quit()
