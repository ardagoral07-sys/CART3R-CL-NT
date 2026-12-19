
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle

Window.clearcolor = (0.025, 0.035, 0.06, 1)


class CART3RApp(App):

    def show_message(self, title, message):
        box = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=15
        )

        box.add_widget(Label(text=message))

        close = Button(
            text="KAPAT",
            size_hint_y=None,
            height=45
        )

        popup = Popup(
            title=title,
            content=box,
            size_hint=(0.85, 0.4)
        )

        close.bind(on_release=popup.dismiss)
        box.add_widget(close)
        popup.open()

    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=12
        )

        header = Label(
            text="[b]CART3R SECURITY[/b]",
            markup=True,
            font_size="27sp",
            color=(0.1, 0.9, 0.65, 1),
            size_hint_y=None,
            height=65
        )

        root.add_widget(header)

        root.add_widget(Label(
            text="ANDROID SECURITY TOOLKIT",
            font_size="13sp",
            color=(0.6, 0.7, 0.8, 1),
            size_hint_y=None,
            height=30
        ))

        root.add_widget(Label(
            text="SISTEM PANELI",
            font_size="19sp",
            color=(0.1, 0.9, 0.65, 1),
            size_hint_y=None,
            height=45
        ))

        buttons = [
            ("SISTEM BILGILERI",
             "Cihaz bilgileri paneli hazirlaniyor."),

            ("AG ANALIZI",
             "Yalnizca izinli aglarda analiz yapilabilir."),

            ("GUVENLIK KONTROLU",
             "Guvenlik kontrol modulu hazirlaniyor."),

            ("DOSYA ANALIZI",
             "Dosya analiz modulu hazirlaniyor."),

            ("AYARLAR",
             "CART3R SECURITY v1.0")
        ]

        for name, message in buttons:
            btn = Button(
                text=name,
                size_hint_y=None,
                height=58,
                background_normal="",
                background_color=(0.04, 0.35, 0.29, 1),
                color=(1, 1, 1, 1),
                font_size="16sp"
            )

            btn.bind(
                on_release=lambda instance, t=name, m=message:
                self.show_message(t, m)
            )

            root.add_widget(btn)

        root.add_widget(Label(
            text="AUTHORIZED USE ONLY",
            color=(1, 0.3, 0.3, 1),
            size_hint_y=None,
            height=45
        ))

        root.add_widget(Label(
            text="CART3R SECURITY | 2026",
            color=(0.5, 0.6, 0.7, 1),
            size_hint_y=None,
            height=30
        ))

        return root


if __name__ == "__main__":
    CART3RApp().run()
