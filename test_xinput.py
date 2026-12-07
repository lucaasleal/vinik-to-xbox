
import ctypes
import time
import vgamepad as vg

class XINPUT_GAMEPAD(ctypes.Structure):
    _fields_ = [
        ("wButtons", ctypes.c_ushort),
        ("bLeftTrigger", ctypes.c_ubyte),
        ("bRightTrigger", ctypes.c_ubyte),
        ("sThumbLX", ctypes.c_short),
        ("sThumbLY", ctypes.c_short),
        ("sThumbRX", ctypes.c_short),
        ("sThumbRY", ctypes.c_short),
    ]

class XINPUT_STATE(ctypes.Structure):
    _fields_ = [
        ("dwPacketNumber", ctypes.c_ulong),
        ("Gamepad", XINPUT_GAMEPAD),
    ]

xinput = ctypes.WinDLL("xinput1_4")
get_state = xinput.XInputGetState
get_state.argtypes = [ctypes.c_ulong, ctypes.POINTER(XINPUT_STATE)]
get_state.restype = ctypes.c_ulong

gamepad = vg.VX360Gamepad()

gamepad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
gamepad.left_joystick_float(1.0, 0.0)
gamepad.update()

print("A pressionado e analógico à direita.")
print("Consultando XInput durante 10 segundos...\n")

try:
    for _ in range(10):
        for slot in range(4):
            state = XINPUT_STATE()
            result = get_state(slot, ctypes.byref(state))

            if result == 0:
                print(
                    f"Slot {slot}: "
                    f"Buttons={hex(state.Gamepad.wButtons)}, "
                    f"LX={state.Gamepad.sThumbLX}"
                )
            else:
                print(f"Slot {slot}: desconectado ({result})")

        print("-" * 35)
        time.sleep(1)

finally:
    gamepad.reset()
    gamepad.update()
