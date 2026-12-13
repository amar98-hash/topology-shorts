"""Shared layout and colors for every episode."""
from manim import *

config.frame_height = 16
config.frame_width = 9

# Clean light theme for vertical educational Shorts
BG = "#FFFFFF"
INK = "#111111"
MUTED = "#666666"
BLUE = "#1F4E79"
TEAL = "#0F766E"
GOLD = "#A16207"
SAFE_X = -0.45
SAFE_WIDTH = 6.4


def fit(mob, width=SAFE_WIDTH):
    if mob.width > width:
        mob.scale_to_fit_width(width)
    return mob


def label(text, size=40, color=INK):
    return fit(Text(text, font_size=size, color=color))


def at(mob, y):
    return mob.move_to([SAFE_X, y, 0])


class ShortScene(Scene):
    def header(self, episode="01", topic="TOPOLOGY"):
        brand = at(label(f"{topic}  /  {episode}", 28, TEAL), 6.1)
        line = Line([SAFE_X-3.2,5.75,0], [SAFE_X+3.2,5.75,0], color=MUTED, stroke_width=1)
        self.add(brand, line)

    def safe_guides(self):
        """Call only for layout debugging; remove for final renders."""
        guide = Rectangle(width=SAFE_WIDTH, height=11.5, color=GOLD, stroke_width=1).move_to([SAFE_X, 0.35, 0])
        self.add(guide)
