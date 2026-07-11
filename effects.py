from pygame import draw
from settings import BLACK

def draw_key_effect(win, rect, is_pressed=False):
    if not is_pressed:
        base_color = (220, 220, 220)
    else:
        base_color = (170, 220, 255)
    border_color = BLACK

    draw.rect(win, base_color, rect, border_radius=8)
    draw.rect(win, border_color, rect, border_radius=8)