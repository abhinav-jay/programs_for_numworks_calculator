from kandinsky import *
from ion import *
from time import sleep
from random import randint
from math import fabs

start_input = input("Evitez les carres rouges !\nOK pour sauter, EXE pour commencer.")

WIDTH = 320
HEIGHT = 222
GROUND_Y = 200
player_x = 40
player_y = GROUND_Y - 20
player_vy = 0
on_ground = True
score = 0
highscore = 0
gravity = 6
jump_power = -20
scroll_speed = 10

base_level = [
    [200, 190, 20, 10, (255, 0, 0), "spike"],
    [380, 190, 20, 10, (255, 0, 0), "spike"],
    [560, 190, 60, 5, (0, 255, 255), "platform"],
    [740, 190, 20, 10, (255, 0, 0), "spike"],
    [900, 180, 60, 5, (0, 255, 255), "platform"],
    [1000, 160, 60, 5, (0, 255, 255), "platform"],
    [1100, 140, 60, 5, (0, 255, 255), "platform"],
    [1200, 120, 60, 5, (0, 255, 255), "platform"],
    [1300, 100, 20, 10, (255, 0, 0), "platform"],
    [1650, 180, 60, 5, (0, 255, 255), "platform"],
    [1750, 150, 60, 5, (0, 255, 255), "platform"],
    [1850, 120, 60, 5, (0, 255, 255), "platform"],
    [1950, 130, 20, 10, (0, 255, 255), "platform"],
    [2050, 140, 60, 5, (0, 255, 255), "platform"],
    [2150, 160, 60, 5, (0, 255, 255), "platform"],
    [2250, 180, 60, 5, (0, 255, 255), "platform"],
    [2350, 190, 20, 10, (255, 0, 0), "spike"],
    [2450, 190, 15, 10, (255, 0, 0), "spike"],
    [2470, 190, 15, 10, (255, 0, 0), "spike"],
]
level = [obj[:] for obj in base_level]


def clear():
    for y in range(HEIGHT):
        c = int(y / 2)
        fill_rect(0, y, WIDTH, 1, (c * 0, c * 1, c * 2))


def draw_ground():
    fill_rect(0, GROUND_Y, WIDTH, 3, (0, 255, 100))
    fill_rect(0, GROUND_Y + 3, WIDTH, HEIGHT - GROUND_Y, (10, 10, 10))


def draw_rect(x, y, w, h, color):
    for i in range(w):
        set_pixel(x + i, y, color)
        set_pixel(x + i, y + h - 1, color)
    for j in range(h):
        set_pixel(x, y + j, color)
        set_pixel(x + w - 1, y + j, color)


def draw_player(x, y):
    for i in range(5):
        draw_rect(x + 2 * i, y + 2 * i, 20 - 4 * i, 20 - 4 * i, (0, 255, 255))


def draw_platform(x, y, w, h):
    fill_rect(x, y, w, h, (0, 0, 0))
    draw_rect(x, y, w, h, (0, 255, 255))


def draw_spike(x, y, w, h):
    for j in range(
        -5, h
    ):  # for each in height + 5 because it makes it look better and technically it doesn't become harder
        # calc horizontal range per row
        start = int((w / 2) * (1 - j / (h + 5)))  # same logic here
        end = int(w - start)
        # draw that range
        for i in range(start, end):
            set_pixel(x + i, y + j, (255, 0, 0))


def draw_obj(obj):
    if obj[5] == "platform":
        draw_platform(obj[0], obj[1], obj[2], obj[3])
    elif obj[5] == "spike":
        draw_spike(obj[0], obj[1], obj[2], obj[3])


def reset_level():
    global level, player_y, player_vy, on_ground, score
    level = [obj[:] for obj in base_level]
    player_y = GROUND_Y - 20
    player_vy = 0
    on_ground = True
    score = 0


def lose(reason=""):
    global highscore, score
    draw_string("score: " + str(score), 110, 100, (0, 255, 255), (0, 0, 0))
    if score >= highscore:
        draw_string("new highscore!", 80, 80, (255, 0, 255), (0, 0, 0))
        highscore = score
    if reason:
        draw_string(reason, 90, 120, (255, 0, 255), (0, 0, 0))
    sleep(1.2)
    reset_level()


while True:
    clear()
    draw_ground()
    draw_string("score: " + str(score), 10, 10, (0, 255, 255), (0, 0, 0))
    draw_string("highscore: " + str(highscore), 10, 25, (0, 255, 255), (0, 0, 0))
    if keydown(KEY_OK) or keydown(KEY_UP) or keydown(KEY_EXE):
        if on_ground:
            player_vy = jump_power
            on_ground = False
    if keydown(KEY_ZERO):
        break
    player_y += player_vy
    player_vy += gravity
    if player_vy > 8:
        player_vy = 8
    on_ground = False
    for obj in level:
        obj[0] -= scroll_speed
        if obj[0] + obj[2] < 0:
            obj[0] += 2600
        draw_obj(obj)
        px1, py1, px2, py2 = player_x, player_y, player_x + 20, player_y + 20
        ox1, oy1, ox2, oy2 = obj[0], obj[1], obj[0] + obj[2], obj[1] + obj[3]
        overlap = not (px2 < ox1 or px1 > ox2 or py2 < oy1 or py1 > oy2)
        if not overlap:
            continue
        if obj[5] == "platform":
            if player_vy >= 0 and py2 - player_vy <= oy1:
                player_y = oy1 - 20
                player_vy = 0
                on_ground = True
            elif player_vy < 0 and py1 - player_vy >= oy2:
                player_y = oy2
                player_vy = 0
            elif px2 - scroll_speed <= ox1 or px1 >= ox2 - scroll_speed:
                lose("Hit side!")
                break
        elif obj[5] == "spike":
            lose("Hit spike!")
            break
    if player_y >= GROUND_Y - 20:
        player_y = GROUND_Y - 20
        player_vy = 0
        on_ground = True
    if player_y > HEIGHT:
        lose("Fallen!")
        continue
    if score > 3000:
        draw_string("You have reached 3000!", 40, 100, (0, 255, 255), (0, 0, 0))
        sleep(3)
    draw_player(player_x, player_y)
    score += 1
    sleep(0.05)
