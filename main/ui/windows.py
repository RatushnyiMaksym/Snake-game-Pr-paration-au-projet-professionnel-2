from pathlib import Path
import pygame
import pygame_gui
from ui.panelFactory import PanelFactory
from utils.soundManager import SoundManager

BASE_DIR = Path(__file__).resolve().parent.parent  # .../main
STATIC_DIR = BASE_DIR / "static"

theme_path = STATIC_DIR / "Theme.json"
apple_path = STATIC_DIR / "images" / "svg" / "apple.svg"


class Windows:

    def __init__(self):
        self.windowSize = (1000, 900)
        self.manager = pygame_gui.UIManager(self.windowSize, str(theme_path))
        self.bgColor = (148, 193, 209)
        self.grassHeight = 110
        self.screen = pygame.display.set_mode(self.windowSize, pygame.RESIZABLE)
        pygame.display.set_caption("Snake Game")

        self.settings = {"music": 70, "effects": 70, "muted": False}
        self.sound = SoundManager(self.settings)
        self.sound.playMusic()  
        
        self.currentPanel = PanelFactory(self.manager, self).createPanel("home")
        self.clock = pygame.time.Clock()
        self.running = False


        self.grass = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(0, -self.grassHeight, self.windowSize[0], self.grassHeight),
            manager=self.manager,
            object_id="#grass",
            anchors={"left": "left", "right": "right", "bottom": "bottom"},
        )
        APPLE_SIZE = 52

        apple_surface = pygame.image.load_sized_svg(str(apple_path), (APPLE_SIZE, APPLE_SIZE))
        self.apple = pygame_gui.elements.UIImage(
            relative_rect=pygame.Rect(-APPLE_SIZE - 60, -self.grassHeight - APPLE_SIZE + 3, APPLE_SIZE, APPLE_SIZE),
            image_surface=apple_surface,
            manager=self.manager,
            anchors={"right": "right", "bottom": "bottom"},
        )

    def run(self):
        self.running = True
        while self.running:
            dt = self.clock.tick(60) / 1000

            for ev in pygame.event.get():
                if ev.type == pygame.QUIT:
                    self.running = False
                elif ev.type == pygame.VIDEORESIZE:
                    self.manager.set_window_resolution(ev.size)
                elif ev.type == pygame.KEYDOWN and ev.key == pygame.K_F1:
                    self.manager.set_visual_debug_mode(
                        not self.manager.visual_debug_active
                    )



                self.manager.process_events(ev)
                if ev.type == pygame_gui.UI_BUTTON_PRESSED:
                    self.sound.play("click") 
                    ui_el = getattr(ev, "ui_element", None)
                    if ui_el is not None:
                        print("GUI button pressed:", getattr(ui_el, "most_specific_combined_id", ui_el))
                if self.currentPanel is not None:
                    self.currentPanel.handleEvent(ev)

            self.manager.update(dt)
            if hasattr(self.currentPanel, "update"):
                self.currentPanel.update(dt * 1000)

            self.screen.fill(self.bgColor)
            if hasattr(self.currentPanel, "draw_game"):
                self.currentPanel.draw_game(self.screen)
            self.manager.draw_ui(self.screen)
            pygame.display.update()

        pygame.quit()

    def navigationPanel(self, panel_type="home", **kwargs):
        if self.currentPanel is not None:
            self.currentPanel.kill()
        self.currentPanel = PanelFactory(self.manager, self).createPanel(
            panel_type, **kwargs
        )