from pygame import*
from settings import KEYS
from settings import WINDOW_WIDTH, WINDOW_HEIGHT, WHITE
from keys import create_key_rects, draw_keys
import sounds

init()

sounds.init_audio_system(num_keys=len(KEYS))

win = display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

pressed = set()
key_rects = create_key_rects(7)

running = True
while running:
    for e in event.get():
        if e.type == QUIT:
            running = False

        if e.type == KEYDOWN:
            k = key.name(e.key)

            if k in KEYS:
                index = list(KEYS.keys()).index(k)
                pressed.add(index)
                sounds.play_by_index(index)

        if e.type == KEYUP:
            k = key.name(e.key)
            if k in KEYS:
                index = list(KEYS.keys()).index(k)
                pressed.discard(index)

        if e.type == MOUSEBUTTONDOWN:
            for i, r in enumerate(key_rects):
                if r.collidepoint(e.pos):
                    pressed.add(i)
                    sounds.play_by_index(i)

        if e.type == MOUSEBUTTONUP:
            for i, r in enumerate(key_rects):
                if i in pressed:
                    pressed.discard(i)

    win.fill(WHITE)
    draw_keys(win, key_rects, pressed)
    display.update()
quit()