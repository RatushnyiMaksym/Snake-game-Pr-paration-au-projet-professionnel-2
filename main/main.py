import sys
from pathlib import Path
import pygame

MAIN_DIR = Path(__file__).resolve().parent
if str(MAIN_DIR) not in sys.path:
    sys.path.insert(0, str(MAIN_DIR))

from ui.windows import Windows


def main():
    pygame.init()
    Windows().run()


if __name__ == "__main__":
    main()