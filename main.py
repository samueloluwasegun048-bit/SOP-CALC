import ast
import math
import operator
import statistics
import re

from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView

Window.clearcolor = (0.025, 0.035, 0.07, 1)


class SOPCalc(App):

    def build(self):
        self.expression = ""
        self.last_answer = 0
        self.memory = 0
        self.angle_mode = "DEG"

        root = BoxLayout(
            orientation="vertical",
            padding=8,
            spacing=6
        )

        title = Label(
            text="SOP_CALC SCIENTIFIC",
            font_size=24,
            bold=True,
            color=(0.2, 0.7, 1, 1),
            size_hint_y=None,
            height=45
        )

        self.mode_label = Label(
            text="MODE: DEG | MEMORY: 0",
            font_size=14,
            size_hint_y=None,
            height=25
        )

        self.display = TextInput(
            hint_text="Enter calculation",
            multiline=False,
            font_size=23,
            halign="right",
            size_hint_y=None,
            height=58
        )

        self.result = Label(
            text="Ready",
            font_size=19,
            color=(0.2, 1, 0.6, 1),
            size_hint_y=None,
            height=38
        )

        scroll = ScrollView()

        grid = GridLayout(
            cols=5,
            spacing=5,
            padding=3,
            size_hint_y=None
        )

        grid.bind(minimum_height=grid.setter("height"))

        keys = [
            ["AC", "DEL", "(", ")", "MODE"],
            ["7", "8", "9", "÷", "√"],
            ["4", "5", "6", "×", "x²"],
            ["1", "2", "3", "-", "x³"],
            ["0", ".", "Ans", "+", "^"],
            ["sin(", "cos(", "tan(", "asin(", "acos("],
            ["atan(", "sinh(", "cosh(", "tanh(", "π"],
            ["log(", "ln(", "10^(", "exp(", "e"],
            ["∛", "!", "%", "1/x", "abs("],
            ["nCr(", "nPr(", "mean(", "median(", "mode("],
            ["variance(", "stdev(", "sum(", "max(", "min("],
            ["M+", "M-", "MR", "MC", "M"],
            ["BIN", "OCT", "DEC", "HEX", "="]
        ]

        for row in keys:
            for key in row:

                color = (
                    (0.05, 0.55, 0.35, 1)
                    if key == "=" else
                    (0.55, 0.25, 0.08, 1)
                    if key in ["AC", "DEL"] else
                    (0.08, 0.14, 0.27, 1)
                )

                btn = Button(
                    text=key,
                    font_size=14,
                    bold=True,
                    size_hint_y=None,
                    height=57,
                    background_normal="",
                    background_color=color
                )

                btn.bind(
                    on_press=lambda instance, value=key:
                    self.press(value)
                )

                grid.add_widget(btn)

        scroll.add_widget(grid)

        root.add_widget(title)
        root.add_widget(self.mode_label)
        root.add_widget(self.display)
        root.add_widget(self.result)
        root.add_widget(scroll)

        return root

    def update_display(self):
        self.display.text = self.expression
        self.mode_label.text = (
            f"MODE: {self.angle_mode} | MEMORY: {self.memory}"
        )

    def angle(self, x):
        if self.angle_mode == "DEG":
            return math.radians(x)
        return x

    def inverse_angle(self, x):
        if self.angle_mode == "DEG":
            return math.degrees(x)
        return x

    def factorial(self, x):
        if x < 0 or int(x) != x:
            raise ValueError("Factorial needs a whole number")
        return math.factorial(int(x))

    def functions(self):
        return {
            "sin": lambda x: math.sin(self.angle(x)),
            "cos": lambda x: math.cos(self.angle(x)),
