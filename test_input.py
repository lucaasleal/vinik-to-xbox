
import time

from controller.input_reader import InputReader

controller = InputReader()

previous_state = None

print("\nTeste iniciado!")
print("Movimente os analógicos e pressione os botoes.")
print("CTRL+C para sair.\n")

try:
    while True:
        state = controller.read()

        # Exibe apenas quando alguma coisa mudar
        if state != previous_state:
            print("\n---------------------------")
            print("BOTOES:")
            print(state["buttons"])

            print("\nANALOGICOS:")
            print({
                key: round(value, 2)
                for key, value in state["axes"].items()
            })

            print("\nD-PAD:")
            print(state["dpad"])

            previous_state = state

        time.sleep(0.02)

except KeyboardInterrupt:
    print("\nTeste encerrado.")

finally:
    controller.close()
