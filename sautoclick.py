import platform
import sys

current_os = platform.system()
print(f"Tvůj OS je: {current_os}")

mouse = None

if current_os == "Linux":
    try:
        from .LinuxModul import mouse
    except ImportError:
        print("[Chyba] Nepodařilo se importovat LinuxModul. Zkontroluj závislosti.")
        sys.exit(1)

elif current_os == "Windows":
    print("[sautoclick] Windows podpora zatím není plně naimplementována.")
    pass

else:
    print(f"[Chyba] Nepodporovaný OS: {current_os}")
    sys.exit(1)


