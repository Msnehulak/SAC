import platform
import sys
from time import sleep

_current_os = platform.system()
_controller = None

if _current_os == "Linux":
    try:
        from .LinuxModule import _controller
    except ImportError:
        print("[Chyba] Nepodařilo se importovat LinuxModul. Zkontroluj závislosti.")
        sys.exit(1)

elif _current_os == "Windows":
    print("[sautoclick] Windows podpora zatím není plně naimplementována.")
    pass

else:
    print(f"[Error] Unsupported OS: {_current_os}")
    sys.exit(1)

class Keyboard:
    def __init__(self) -> None:
        pass


class Mouse:
    def __init__(self) -> None:
        pass



keyboard = Keyboard()
mouse = Mouse()




