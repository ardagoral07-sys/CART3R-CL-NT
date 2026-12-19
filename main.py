
from kivy.app import App
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivy.metrics import dp
from kivy.storage.jsonstore import JsonStore
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.switch import Switch
from kivy.uix.popup import Popup
from kivy.clock import Clock
import webbrowser
import random

Window.clearcolor = get_color_from_hex("#080808")

store = JsonStore("cart3r_settings.json")

RED = (0.95, 0.04, 0.12, 1)
DARK = (0.12, 0.02, 0.04, 1)


class Cart3r(App):

    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(12)
        )

        root.add_widget(Label(
            text="[b]CART3R CLIENT[/b]",
            markup=True,
            font_size="28sp",
            color=RED,
            size_hint_y=None,
            height=dp(65)
        ))

        root.add_widget(Label(
            text="MOBILE RED EDITION | V1.0",
            color=(0.7, 0.7, 0.7, 1),
            size_hint_y=None,
            height=dp(30)
        ))

        self.status = Label(
            text="SYSTEM ONLINE",
            color=(0.2, 1, 0.4, 1),
            size_hint_y=None,
            height=dp(35)
        )
        root.add_widget(self.status)

        self.add_button(
            root, "OPEN BLOXD.IO",
            self.open_game
        )

        self.add_toggle(root, "Crosshair Preview")
        self.add_toggle(root, "HUD Preview")

        self.add_button(
            root, "OFFLINE AIM TRAINER",
            self.aim_trainer
        )

        self.add_button(
            root, "RESET SETTINGS",
            self.reset
        )

        root.add_widget(Label(
            text="CART3R.JAILBREAK",
            color=RED,
            size_hint_y=None,
            height=dp(35)
        ))

        return root

    def add_button(self, root, name, callback):
        btn = Button(
            text=name,
            background_normal="",
            background_color=RED,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(55)
        )
        btn.bind(on_press=callback)
        root.add_widget(btn)

    def add_toggle(self, root, name):
        row = BoxLayout(
            size_hint_y=None,
            height=dp(55)
        )

        row.add_widget(Label(
            text=name,
            color=(1, 1, 1, 1)
        ))

        active = (
            store.get(name)["active"]
            if store.exists(name) else False
        )

        toggle = Switch(active=active)

        def changed(instance, value):
            store.put(name, active=value)
            self.status.text = (
                name + (" ON" if value else " OFF")
            )

        toggle.bind(active=changed)
        row.add_widget(toggle)
        root.add_widget(row)

    def open_game(self, instance):
        webbrowser.open("https://bloxd.io")
        self.status.text = "GAME OPEN REQUESTED"

    def aim_trainer(self, instance):
        score = [0]

        box = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(12)
        )

        info = Label(
            text="OFFLINE AIM TRAINER\nPress the target!",
            color=(1, 1, 1, 1)
        )

        target = Button(
            text="TAP!",
            background_normal="",
            background_color=RED
        )

        def hit(btn):
            score[0] += 1
            info.text = f"SCORE: {score[0]}"
            btn.text = random.choice(
                ["TAP!", "HIT!", "GO!"]
            )

        target.bind(on_press=hit)

        close = Button(
            text="CLOSE",
            size_hint_y=None,
            height=dp(45)
        )

        box.add_widget(info)
        box.add_widget(target)
        box.add_widget(close)

        popup = Popup(
            title="CART3R AIM TRAINER",
            content=box,
            size_hint=(0.9, 0.65)
        )

        close.bind(on_press=popup.dismiss)
        popup.open()

    def reset(self, instance):
        for key in list(store.keys()):
            store.delete(key)

        self.status.text = "SETTINGS RESET"
        self.root.clear_widgets()
        self.root.add_widget(self.build())


if __name__ == "__main__":
    Cart3r().run()
