import time
import sys
from evdev import UInput, ecodes as e, AbsInfo

SIRKA_MONITORU = 1920
VYSKA_MONITORU = 1080

class RelativniPohyb:
    def __init__(self, ui):
        self._ui = ui

    def __call__(self, x, y):
        """Umožňuje volat objekt jako funkci: rel(x, y)"""
        if x != 0: self._ui.write(e.EV_REL, e.REL_X, x)
        if y != 0: self._ui.write(e.EV_REL, e.REL_Y, y)
        self._ui.syn()

    def left(self, pixels):
        """Umožňuje volat: rel.left(px)"""
        self.__call__(-pixels, 0)

    def right(self, pixels):
        """Umožňuje volat: rel.right(px)"""
        self.__call__(pixels, 0)

    def up(self, pixels):
        """Umožňuje volat: rel.up(px)"""
        self.__call__(0, -pixels)

    def down(self, pixels):
        """Umožňuje volat: rel.down(px)"""
        self.__call__(0, pixels)


class AbsolutniPohyb:
    def __init__(self, ui):
        self._ui = ui

    def __call__(self, x, y):
        """Umožňuje volat objekt jako funkci: abs(x, y)"""
        if 0 <= x <= SIRKA_MONITORU and 0 <= y <= VYSKA_MONITORU:
            self._ui.write(e.EV_ABS, e.ABS_X, x)
            self._ui.write(e.EV_ABS, e.ABS_Y, y)
            self._ui.syn()
        else:
            print(f"[Varování] Souřadnice [{x}, {y}] jsou mimo monitor!")


# --- HLAVNÍ TŘÍDA PRO MYŠ ---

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
            self._ui = UInput(capabilities, name='Moje-Knihovni-Mys', vendor=0x1111, product=0x2222)
            time.sleep(1.0)
        except PermissionError:
            print("\n[Chyba] Nemáš práva k /dev/uinput! Spusť skript jako sudo.\n")
            sys.exit(1)

        # Tady propojíme ty pomocné třídy do instancí uvnitř myši!
        self.rel = RelativniPohyb(self._ui)
        self.abs = AbsolutniPohyb(self._ui)

    def click(self):
        """Kliknutí myši"""
        self._ui.write(e.EV_KEY, e.BTN_LEFT, 1)
        self._ui.syn()
        time.sleep(0.05)
        self._ui.write(e.EV_KEY, e.BTN_LEFT, 0)
        self._ui.syn()

mouse = Mouse()
