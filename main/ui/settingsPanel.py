import pygame
import pygame_gui
from utils.buttonMaker import make_button

<<<<<<< HEAD
DEFAULTS = {"music": 70, "effects": 70, "muted": False}

=======
>>>>>>> 73e71e24a3a12b2150869a8a705282266c96bee8
class SettingsPanel:
    def __init__(self,manager,win):
        self.manager=manager
        self.win=win

<<<<<<< HEAD

        for key, value in DEFAULTS.items():
            self.win.settings.setdefault(key, value)
        s = self.win.settings

        w, h = self.win.screen.get_size()
        self.panel = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(0, -50, w, 820),
=======
        wi, h = self.win.screen.get_size()
        self.panel = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(0, -50, wi, 820),
>>>>>>> 73e71e24a3a12b2150869a8a705282266c96bee8
            manager=self.manager,
            object_id="#settingPanel",
            anchors={"centerx": "centerx", "centery": "centery"}

        )
<<<<<<< HEAD
        wP = self.panel.get_abs_rect().width
        self.panelTitle = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(0, 0, wP, 160),
=======
        w = self.panel.get_abs_rect().width
        self.panelTitle = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(0, 0, w, 160),
>>>>>>> 73e71e24a3a12b2150869a8a705282266c96bee8
            manager=self.manager,
            container=self.panel,
            object_id="#panelTitle",
            anchors={"centerx": "centerx", "top": "top"}
        )

        self.titleLabel = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(0, 0, 700, 160),
            text="Settings",
            manager=self.manager,
            container=self.panelTitle,
            object_id="#title",
            anchors={"center": "center"},
        )
        self.panelButton = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(0, 590, self.panel.get_abs_rect().width, 130),
            manager=self.manager,
            container=self.panel,
            object_id="#panelButton",
            anchors={"centerx": "centerx", "top": "top"},
        )
        self.back_button = make_button("←", 0, 0, self.manager, panel=self.panelButton, object_id="#backButton")

<<<<<<< HEAD
        self.panelSettings = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(0, 170, wP, 400),
            manager=self.manager,
            container=self.panel,
            object_id="#panelSettings",
            anchors={"centerx": "centerx", "top": "top"},
        )
        self.musicSlider, self.musicValue = self.addSlider("Music", 40, s["music"])
        self.effectsSlider, self.effectsValue = self.addSlider("Effects", 130, s["effects"])
        self.muteButton = make_button(self.muteText(), 0, 240, self.manager,
                                      panel=self.panelSettings)
        self.updateEnabled()



    def addSlider(self, text, y, value):
        anchors = {"centerx": "centerx", "top": "top"}
        pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(-250, y, 200, 50), text=text,
            manager=self.manager, container=self.panelSettings, anchors=anchors)
        slider = pygame_gui.elements.UIHorizontalSlider(
            relative_rect=pygame.Rect(0, y + 5, 340, 40), start_value=value, value_range=(0, 100),
            manager=self.manager, container=self.panelSettings, anchors=anchors)
        valueLabel = pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(250, y, 100, 50), text=f"{value} %",
            manager=self.manager, container=self.panelSettings, anchors=anchors)
        return slider, valueLabel
        
    def muteText(self):
        return "Sound: OFF" if self.win.settings["muted"] else "Sound: ON"
 
    def updateEnabled(self):
        for slider in (self.musicSlider, self.effectsSlider):
            if self.win.settings["muted"]:
                slider.disable()
            else:
                slider.enable()
 
    def applyVolume(self):
        s = self.win.settings
        self.win.sound.applyVolumes()
        if pygame.mixer.get_init():
            pygame.mixer.music.set_volume(0 if s["muted"] else s["music"] / 100)

=======
>>>>>>> 73e71e24a3a12b2150869a8a705282266c96bee8
    def show(self):
        self.panel.show()

    def kill(self):
        self.panel.kill()

    def handleEvent(self, event):
<<<<<<< HEAD
        s = self.win.settings
        if event.type == pygame_gui.UI_HORIZONTAL_SLIDER_MOVED:
            if event.ui_element == self.musicSlider:
                s["music"] = int(event.value)
                self.musicValue.set_text(f"{s['music']} %")
                self.applyVolume()
            elif event.ui_element == self.effectsSlider:
                s["effects"] = int(event.value)
                self.effectsValue.set_text(f"{s['effects']} %")
                self.applyVolume()
        elif event.type == pygame_gui.UI_BUTTON_PRESSED:
            match event.ui_element:
                case self.back_button:
                    self.win.navigationPanel("home")
                case self.muteButton:
                    s["muted"] = not s["muted"]
                    self.muteButton.set_text(self.muteText())
                    self.updateEnabled()
                    self.applyVolume()
 
=======
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.back_button:
                self.win.navigationPanel("home")
>>>>>>> 73e71e24a3a12b2150869a8a705282266c96bee8
