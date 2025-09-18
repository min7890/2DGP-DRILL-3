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


def move_left_diagonal():
    print('Moving left diagonal')
    # 오른쪽 하단에서 삼각형 꼭짓점으로 대각선 이동
    for i in range(0, 300, 5):
        x = 700 - i
        y = 100 + i
        draw_boy(x, y)


def move_right_diagonal():
    print('Moving right diagonal')
    # 삼각형 꼭짓점에서 왼쪽 하단으로 대각선 이동
    for i in range(0, 300, 5):
        x = 400 - i
        y = 400 - i
        draw_boy(x, y)


def move_triangle_bottom():
    print('Moving triangle bottom')
    # 삼각형 밑변: 왼쪽 하단에서 오른쪽 하단으로
    for x in range(100, 700, 5):
        draw_boy(x, 100)


def move_triangle():
    print("Move Triangle")
    move_triangle_bottom()  # 밑변: 왼쪽에서 오른쪽으로
    move_left_diagonal()  # 왼쪽 변: 오른쪽 아래에서 왼쪽 위로
    move_right_diagonal()  # 오른쪽 변: 왼쪽 위에서 오른쪽 아래로


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.01)


# 사각 운동 → 삼각운동 → 원운동을 무한 반복
while True:
    move_rectangle()
    move_triangle()
    move_circle()

close_canvas()
