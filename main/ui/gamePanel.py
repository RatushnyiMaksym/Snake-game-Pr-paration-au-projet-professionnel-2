import pygame
import pygame_gui
from utils.buttonMaker import make_button
from game import Game


class GamePanel:
    def __init__(self, manager, win, map_id=1, difficulty=1, pseudo=""):
        self.manager = manager
        self.win = win
        self.pseudo = pseudo

        self.timer_running = True
        self.elapsed_time = 0
        self.start_time = pygame.time.get_ticks()
        self.TIMER_EVENT = pygame.event.custom_type()
        pygame.time.set_timer(self.TIMER_EVENT, 100)

        w, h = self.win.screen.get_size()

        self.panelScore = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(20, -50, 260, 200),
            manager=self.manager,
            object_id="#scorePanel",
            anchors={"left": "left", "centery": "centery"},
        )
        self.scoreLabel = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(0, 0, 220, 50),
            text="Score : 0",
            manager=self.manager,
            container=self.panelScore,
            anchors={"centerx": "centerx", "top": "top"},
        )
        self.timeLabel = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(0, 30, 220, 50),
            text="Time : 00:00",
            manager=self.manager,
            container=self.panelScore,
            anchors={"centerx": "centerx", "top_target": self.scoreLabel},
        )

        self.panel = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(20, -50, w - 300 - 20, 820),
            manager=self.manager,
            object_id="#GamePanel",
            anchors={"left": "left", "left_target": self.panelScore, "centery": "centery"},
        )
        wP = self.panel.get_abs_rect().width

        self.panelTitle = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(0, 0, wP, 160),
            manager=self.manager,
            container=self.panel,
            object_id="#panelTitle",
            anchors={"centerx": "centerx", "top": "top"},
        )
        self.titleLabel = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(0, 0, wP, 160),
            text="Good luck !",
            manager=self.manager,
            container=self.panelTitle,
            object_id="#title",
            anchors={"center": "center"},
        )

        self.panelMap = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(0, 170, 500, 500),
            manager=self.manager,
            container=self.panel,
            object_id="#panelMap",
            anchors={"centerx": "centerx", "top": "top"},
        )
        self.panelButton = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(0, 690, wP, 130),
            manager=self.manager,
            container=self.panel,
            object_id="#panelButton",
            anchors={"centerx": "centerx", "top": "top"},
        )
        self.back_button = make_button(
            "←", 0, 0, self.manager, panel=self.panelButton, object_id="#backButton"
        )

        self.game = Game(difficulty=difficulty, map_id=map_id)
        map_rect = self.panelMap.get_abs_rect()
        self.cell_size = max(
            1,
            min(
                map_rect.width // self.game.map.get_width(),
                map_rect.height // self.game.map.get_height(),
            ),
        )
        self._apply_cell_size()

    def show(self):
        self.panelScore.show()
        self.panel.show()

    def kill(self):
        pygame.time.set_timer(self.TIMER_EVENT, 0)
        self.panelScore.kill()
        self.panel.kill()

    def _apply_cell_size(self):
        self.game.map.cell_size = self.cell_size
        self.game.snake.cell_size = self.cell_size
        self.game.fruit.cell_size = self.cell_size

    def update_timer(self):
        if self.timer_running:
            self.elapsed_time = (pygame.time.get_ticks() - self.start_time) // 1000

        minutes = self.elapsed_time // 60
        secondes = self.elapsed_time % 60
        self.timeLabel.set_text(f"Time : {minutes:02}:{secondes:02}")

    def stop_timer(self):
        self.elapsed_time = (pygame.time.get_ticks() - self.start_time) // 1000
        self.timer_running = False

    def update(self, delta_ms):
        prev_score = self.game.get_score()
        self.game.update(delta_ms)

        if self.game.get_score() != prev_score:
<<<<<<< HEAD
            self.win.sound.play("eat") 
=======
>>>>>>> 73e71e24a3a12b2150869a8a705282266c96bee8
            self.scoreLabel.set_text(f"Score : {self.game.get_score()}")

        if self.game.is_game_over() and self.timer_running:
            self.stop_timer()
<<<<<<< HEAD
            self.win.sound.play("death") 
            self.titleLabel.change_object_id("#gameOverLabel")
            self.titleLabel.set_text(f"Game over {self.pseudo} ! Press R to restart")
=======
            self.titleLabel.change_object_id("#gameOverLabel")
            self.titleLabel.set_text("Game over! Press R to restart")
>>>>>>> 73e71e24a3a12b2150869a8a705282266c96bee8

        self.update_timer()

    def handleEvent(self, event):
        if event.type == self.TIMER_EVENT:
            self.update_timer()

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and self.game.is_game_over():
                self.game.reset()
                self._apply_cell_size()
                self.scoreLabel.set_text("Score : 0")
                self.titleLabel.change_object_id("#title")
                self.titleLabel.set_text("Good luck !")
                self.start_time = pygame.time.get_ticks()
                self.elapsed_time = 0
                self.timer_running = True
                return

            result = self.game.handle_event(event)
            if result == "menu":
                pygame.time.set_timer(self.TIMER_EVENT, 0)
                self.win.navigationPanel("level")

        elif event.type == pygame_gui.UI_BUTTON_PRESSED:
            ui_el = getattr(event, "ui_element", None)
            if ui_el is not None and ui_el == self.back_button:
                print("Back to level panel")
                pygame.time.set_timer(self.TIMER_EVENT, 0)
                self.win.navigationPanel("level")

    def draw_game(self, screen):
        map_rect = self.panelMap.get_abs_rect()
        board_w = self.game.map.get_width() * self.cell_size
        board_h = self.game.map.get_height() * self.cell_size

        target_rect = pygame.Rect(
            map_rect.x + (map_rect.width - board_w) // 2,
            map_rect.y + (map_rect.height - board_h) // 2,
            board_w,
            board_h,
        ).clip(screen.get_rect())

        if target_rect.width > 0 and target_rect.height > 0:
            board_surface = screen.subsurface(target_rect)
            self.game.draw(board_surface)