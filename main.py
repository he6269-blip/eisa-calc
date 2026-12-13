from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

Window.clearcolor = (0.025, 0.025, 0.07, 1)


class Calc(App):
    def build(self):
        self.exp = ""
        self.done = False

        root = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(12)
        )

        root.add_widget(Label(
            text="[color=ad70ff]▣ EISA CALC[/color]",
            markup=True,
            font_size="27sp",
            size_hint_y=0.15
        ))

        self.screen = Label(
            text="0",
            font_size="42sp",
            halign="right",
            valign="middle",
            color=(1, 1, 1, 1),
            size_hint_y=0.30
        )
        self.screen.bind(
            size=lambda w, s: setattr(w, "text_size", s)
        )
        root.add_widget(self.screen)

        grid = GridLayout(cols=4, spacing=dp(9))

        keys = [
            "AC", "⌫", "%", "÷",
            "7", "8", "9", "×",
            "4", "5", "6", "−",
            "1", "2", "3", "+",
            "±", "0", "·", "＝"
        ]

        purple = (0.42, 0.12, 0.88, 1)
        dark = (0.10, 0.12, 0.21, 1)
        special = (0.20, 0.12, 0.34, 1)

        for key in keys:
            if key in ("÷", "×", "−", "+", "＝"):
                color = purple
            elif key in ("AC", "⌫", "%", "±"):
                color = special
            else:
                color = dark

            btn = Button(
                text=key,
                font_size="24sp",
                bold=True,
                background_normal="",
                background_color=color,
                color=(1, 1, 1, 1)
            )
            btn.bind(on_press=self.press)
            grid.add_widget(btn)

        root.add_widget(grid)

        root.add_widget(Label(
            text="[color=9966ff]MADE BY EISA[/color]",
            markup=True,
            font_size="13sp",
            size_hint_y=0.07
        ))

        return root

    def calculate(self):
        allowed = set("0123456789.+-*/ ")
        if not self.exp or any(c not in allowed for c in self.exp):
            raise ValueError

        result = eval(self.exp, {"builtins": {}})
        if not isinstance(result, (int, float)):
            raise ValueError
        if result != result or abs(result) == float("inf"):
            raise ValueError

        return result

    def press(self, btn):
        key = btn.text

        if key == "AC":
            self.exp = ""
            self.done = False

        elif key == "⌫":
            self.exp = self.exp[:-1]
            self.done = False

        elif key == "＝":
            try:
                self.exp = str(round(self.calculate(), 10))
                self.done = True
            except Exception:
                self.screen.text = "خطا"
                self.exp = ""
                self.done = False
                return

        elif key == "%":
            try:
                self.exp = str(self.calculate() / 100)
                self.done = True
            except Exception:
                return

        elif key == "±":
            if self.exp:
                try:
                    self.exp = str(-self.calculate())
                    self.done = True
                except Exception:
                    if self.exp.startswith("-"):
                        self.exp = self.exp[1:]
                    else:
                        self.exp = "-" + self.exp
            else:
                self.exp = "-"

        else:
            key = {
                "×": "*",
                "÷": "/",
                "−": "-",
                "·": "."
            }.get(key, key)

            if self.done and key in "0123456789.":
                self.exp = ""

            self.done = False
            self.exp += key

        self.screen.text = self.exp or "0"


Calc().run()
