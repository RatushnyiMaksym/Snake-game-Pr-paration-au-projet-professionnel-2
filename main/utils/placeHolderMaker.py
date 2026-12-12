<<<<<<< HEAD
from functools import lru_cache
from pathlib import Path
import pygame

IMAGES_DIR = Path(__file__).resolve().parent.parent / "static" / "images"


def makePlaceholder(size):
  
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    pygame.draw.rect(surf, (217, 217, 217), surf.get_rect(), border_radius=20)
    pygame.draw.rect(surf, (120, 120, 120), surf.get_rect(), width=3, border_radius=20)
    return surf

def roundCorners(surface, radius):
   
    mask = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
    pygame.draw.rect(mask, (255, 255, 255, 255), mask.get_rect(), border_radius=radius)
    rounded = surface.copy()
    rounded.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
    return rounded
 
 
@lru_cache(maxsize=None)
def loadMapImage(number, size):
   
    try:
        image = pygame.image.load(IMAGES_DIR / f"map{number}.png").convert_alpha()
    except (FileNotFoundError, pygame.error):
        print(f"map{number}.png introuvable dans {IMAGES_DIR} : image provisoire utilisee")
        return makePlaceholder(size)
 
    w, h = image.get_size()
    scale = size / min(w, h)                                 
    scaled = pygame.transform.smoothscale(image, (round(w * scale), round(h * scale)))
    square = pygame.Surface((size, size), pygame.SRCALPHA)
    square.blit(scaled, ((size - scaled.get_width()) // 2, (size - scaled.get_height()) // 2))
    return roundCorners(square, 20)
=======

import pygame

def makePlaceholder(size):
    """Image provisoire (gris arrondi). A remplacer plus tard par set_image()."""
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    pygame.draw.rect(surf, (217, 217, 217), surf.get_rect(), border_radius=20)
    pygame.draw.rect(surf, (120, 120, 120), surf.get_rect(), width=3, border_radius=20)
    return surf
>>>>>>> 73e71e24a3a12b2150869a8a705282266c96bee8
