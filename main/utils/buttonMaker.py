import pygame
import pygame_gui

DEFAULT_BUTTON_SIZE = (247, 81)


def make_button(text, x, y, manager, panel=None, object_id=None, size=DEFAULT_BUTTON_SIZE):
    width, height = size
    anchors = {"centerx": "centerx", "top": "top"} if panel is not None else None

    return pygame_gui.elements.UIButton(
        relative_rect=pygame.Rect(x, y, width, height),
        text=text,
        manager=manager,
        container=panel,
        object_id=object_id,
        anchors=anchors,
    )