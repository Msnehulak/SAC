import time
import sys
from evdev import UInput, ecodes as e, AbsInfo

SIRKA_MONITORU = 1920
VYSKA_MONITORU = 1080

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
        """Move mouse to X, Y positon"""
        if 0 <= x <= SIRKA_MONITORU and 0 <= y <= VYSKA_MONITORU:
            self._ui.write(e.EV_ABS, e.ABS_X, x)
            self._ui.write(e.EV_ABS, e.ABS_Y, y)
            self._ui.syn()
        else:
            print(f"[Warning] position [{x}, {y}] is out of monitor!")


class ButtonController:
    def __init__(self, ui):
        self._ui = ui

    def press(self, button: str):
        """Press mouse button on mouse\n'left'   left button\n'right'  right button"""
        button = button.strip().lower()
        if button == "left": self._ui.write(e.EV_KEY, e.BTN_LEFT, 1)
        if button == "right": self._ui.write(e.EV_KEY, e.BTN_RIGHT, 1)
        if button in ["left", "right"]: self._ui.syn()

    def release(self, button: str):
        """Release mouse button on mouse\n'left'   left button\n'right'  right button"""
        button = button.strip().lower()
        if button == "left": self._ui.write(e.EV_KEY, e.BTN_LEFT, 0)
        if button == "right": self._ui.write(e.EV_KEY, e.BTN_RIGHT, 0)
        if button in ["left", "right"]: self._ui.syn()

    def click(self, button: str, duration: float = 0.05):
        """Mouse click"""
        self.press(button)
        time.sleep(duration)
        self.release(button)


class Mouse:
    def __init__(self):
        # Inicializace uinput
        osa_x_info = AbsInfo(value=0, min=0, max=SIRKA_MONITORU, fuzz=0, flat=0, resolution=0)
        osa_y_info = AbsInfo(value=0, min=0, max=VYSKA_MONITORU, fuzz=0, flat=0, resolution=0)

        capabilities = {
            e.EV_REL: [e.REL_X, e.REL_Y],
            e.EV_KEY: [e.BTN_LEFT, e.BTN_RIGHT],
            e.EV_ABS: [(e.ABS_X, osa_x_info), (e.ABS_Y, osa_y_info)]
        }

        try:
            self._ui = UInput(capabilities, name='My-Mouse', vendor=0x1111, product=0x2222)
            time.sleep(1.0)
        except PermissionError:
            print("\n[Error] You don't have /dev/uinput permission! Run with sudo.\n")
            sys.exit(1)

        self.rel = RelativniPohyb(self._ui)
        self.abs = AbsolutniPohyb(self._ui)
        self.btn = ButtonController(self._ui)

mouse = Mouse()



