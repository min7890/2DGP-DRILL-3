from pico2d import *

open_canvas()

boy = load_image('character.png')


def move_top():
    print('Moving top')
    for x in range(0, 785, 5):
        draw_boy(x, 550)
    pass


def move_right():
    print('Moving right')
    for y in range(550, 35, -5):
        draw_boy(785, y)
    pass


def move_bottom():
    print('Moving bottom')
    for x in range(785, 0, -5):
        draw_boy(x, 35)
    pass


def move_left():
    print('Moving left')
    for y in range(35, 550, 5):
        draw_boy(5, y)
    pass


def move_rectangle():
    print("Move Rectangle")
    move_top()
    move_right()
    move_bottom()
    move_left()
    pass


def move_circle():
    print("Move Circle")
    r = 200
    for deg in range(0, 360):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)

    pass


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.1)


def move_left_diagonal():
    print("Move Left Diagonal")
    y = 35
    for x in range(5, 400, 5):
        y += 5
        draw_boy(x, y)
    pass


def move_right_diagonal():
    print("Move Right Diagonal")
    y = 435
    for x in range(400, 785, 5):
        y -= 5
        draw_boy(x, y)
    pass


def move_triangle():
    print("Move Triangle")
    # move_bottom()
    # move_left_diagonal()
    move_right_diagonal()

    pass


while True:
    # move_circle()
    # move_rectangle()
    move_triangle()
    # break
    pass

close_canvas()
