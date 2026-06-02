import time
import sys
from evdev import UInput, ecodes as e, AbsInfo
import subprocess

def get_screen_size():
    try:
        output = subprocess.check_output("xrandr | grep '*'", shell=True).decode()
        resolution = output.split()[0].split('x')
        print(f"Screen Size: {resolution[0]}x{resolution[1]}")
        return int(resolution[0]), int(resolution[1])
    except Exception:
        return 1920, 1080

monitor_width, monitor_height = get_screen_size()

class Keyboard:
    def __init__(self, ui):
        self._ui = ui

        self._key_map = {
            'a': e.KEY_A, 'b': e.KEY_B, 'c': e.KEY_C, 'd': e.KEY_D, 'e': e.KEY_E,
            'f': e.KEY_F, 'g': e.KEY_G, 'h': e.KEY_H, 'i': e.KEY_I, 'j': e.KEY_J,
            'k': e.KEY_K, 'l': e.KEY_L, 'm': e.KEY_M, 'n': e.KEY_N, 'o': e.KEY_O,
            'p': e.KEY_P, 'q': e.KEY_Q, 'r': e.KEY_R, 's': e.KEY_S, 't': e.KEY_T,
            'u': e.KEY_U, 'v': e.KEY_V, 'w': e.KEY_W, 'x': e.KEY_X, 'y': e.KEY_Y, 'z': e.KEY_Z,
            '1': e.KEY_1, '2': e.KEY_2, '3': e.KEY_3, '4': e.KEY_4, '5': e.KEY_5,
            '6': e.KEY_6, '7': e.KEY_7, '8': e.KEY_8, '9': e.KEY_9, '0': e.KEY_0,
            ' ': e.KEY_SPACE, '\n': e.KEY_ENTER, '\t': e.KEY_TAB,
            'enter': e.KEY_ENTER, 'backspace': e.KEY_BACKSPACE, 'space': e.KEY_SPACE,
            'shift': e.KEY_LEFTSHIFT, 'ctrl': e.KEY_LEFTCTRL, 'alt': e.KEY_LEFTALT,
            'esc': e.KEY_ESC, 'tab': e.KEY_TAB
        }

    def _get_key_code(self, key: str):
        """Pomocná metoda, která převede string na číselný kód z evdev"""
        cleaned_key = key.strip().lower()
        
        key_code = self._key_map.get(cleaned_key)
        
        if key_code is None:
            print(f"[Warning] Neznámá klávesa: {key}")
        else:
            return key_code

    def press(self, key: str):
        """Press key on keyboard"""
        key_code = self._get_key_code(key)
        
        self._ui.write(e.EV_KEY, key_code, 1)
        self._ui.syn()

    def release(self, key: str):
        """Release key on keyboard"""
        key_code = self._get_key_code(key)
        
        self._ui.write(e.EV_KEY, key_code, 0)
        self._ui.syn()

class RelativniPohyb:
    def __init__(self, ui):
        self._ui = ui

    def __call__(self, x, y):
        """Move mouse relative by X, Y amount of PX"""
        if x != 0: self._ui.write(e.EV_REL, e.REL_X, x)
        if y != 0: self._ui.write(e.EV_REL, e.REL_Y, y)
        if x or y: self._ui.syn()

    def left(self, pixels):
        """Move mouse relativeli left"""
        self.__call__(-pixels, 0)

    def right(self, pixels):
        """Move mouse relativeli right"""
        self.__call__(pixels, 0)

    def up(self, pixels):
        """Move mouse relativeli up"""
        self.__call__(0, -pixels)

    def down(self, pixels):
        """Move mouse relativeli down"""
        self.__call__(0, pixels)


class AbsolutniPohyb: 
    def __init__(self, ui):
        self._ui = ui

    def __call__(self, x, y):
        """Move mouse to absolute X, Y positon"""
        if 0 <= x <= monitor_width and 0 <= y <= monitor_height:
            self._ui.write(e.EV_ABS, e.ABS_X, x)
            self._ui.write(e.EV_ABS, e.ABS_Y, y)
            self._ui.syn()
        else:
            print(f"[Warning] position [{x}, {y}] is out of monitor!")


class ButtonController:
    def __init__(self, ui):
        self._ui = ui
        self._btn = {
            "left": e.BTN_LEFT,
            "right": e.BTN_RIGHT
        }
         
    def press(self, button: str):
        """Press mouse button on mouse\n'left'   left button\n'right'  right button"""
        button = button.strip().lower()
        if button in self._btn:
            self._ui.write(e.EV_KEY, self._btn[button], 1)
            self._ui.syn()
        else:
            print(f"[Warning] Unknown button: {button}")

    def release(self, button: str):
        """Release mouse button on mouse\n'left'   left button\n'right'  right button"""
        button = button.strip().lower()
        if button in self._btn:
            self._ui.write(e.EV_KEY, self._btn[button], 0)
            self._ui.syn()
        else:
            print(f"[Warning] Unknown button: {button}")

    def click(self, button: str, duration: float = 0.05):
        """Mouse click"""
        self.press(button)
        time.sleep(duration)
        self.release(button)


class Controller:
    def __init__(self):
        osa_x_info = AbsInfo(value=0, min=0, max=monitor_width, fuzz=0, flat=0, resolution=0)
        osa_y_info = AbsInfo(value=0, min=0, max=monitor_height, fuzz=0, flat=0, resolution=0)

        all_keys = [k for k in range(e.KEY_RESERVED, e.KEY_MAX)]

        capabilities = {
            e.EV_REL: [e.REL_X, e.REL_Y],
            e.EV_KEY: [e.BTN_LEFT, e.BTN_RIGHT] + all_keys,
            e.EV_ABS: [(e.ABS_X, osa_x_info), (e.ABS_Y, osa_y_info)]
        }

        try:
            self._ui = UInput(capabilities, name='My-Mouse', vendor=0x1111, product=0x2222)
            time.sleep(0.1)
        except PermissionError:
            print("\n[Error] You don't have /dev/uinput permission! Run with sudo.\n")
            sys.exit(1)

        self.rel = RelativniPohyb(self._ui)
        self.abs = AbsolutniPohyb(self._ui)
        self.btn = ButtonController(self._ui)
        self.key = Keyboard(self._ui)

_controller = Controller()


