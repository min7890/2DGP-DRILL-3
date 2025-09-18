from pico2d import *
import math

open_canvas()

boy = load_image('character.png')


def move_top():
    print('Moving top')
    for y in range(550, 150, -5):
        draw_boy(800, y)


def move_right():
    print('Moving right')
    for x in range(0, 800, 5):
        draw_boy(x, 550)


def move_bottom():
    print('Moving bottom')
    for y in range(150, 550, 5):
        draw_boy(0, y)


def move_left():
    print('Moving left')
    for x in range(800, 0, -5):
        draw_boy(x, 150)


def move_rectangle():
    print("Move Rectangle")
    move_right()
    move_top()
    move_left()
    move_bottom()


def move_circle():
    print("Move Circle")
    r = 200
    for deg in range(0, 360):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.01)


# 사각 운동 후 원운동 실행
move_rectangle()
move_circle()

close_canvas()
