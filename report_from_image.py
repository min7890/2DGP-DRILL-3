from pico2d import *
import math

open_canvas()

# 리소스 로드
boy = load_image('character.png')
grass = load_image('grass.png')

def draw_background():
    """배경 그리기"""
    grass.draw(400, 30)

def draw_boy(x, y):
    """캐릭터 그리기"""
    clear_canvas()
    draw_background()
    boy.draw(x, y)
    update_canvas()
    delay(0.01)

def move_rectangle():
    """사각형 운동"""
    print("사각형 운동 시작")

    # 오른쪽으로 이동 (하단)
    for x in range(50, 750, 5):
        draw_boy(x, 90)

    # 위로 이동 (우측)
    for y in range(90, 510, 5):
        draw_boy(750, y)

    # 왼쪽으로 이동 (상단)
    for x in range(750, 50, -5):
        draw_boy(x, 510)

    # 아래로 이동 (좌측)
    for y in range(510, 90, -5):
        draw_boy(50, y)

def move_circle():
    """원 운동"""
    print("원 운동 시작")

    # 원의 중심과 반지름
    center_x, center_y = 400, 300
    radius = 200

    # 360도 회전
    for degree in range(0, 360, 3):
        radian = math.radians(degree)
        x = center_x + radius * math.cos(radian)
        y = center_y + radius * math.sin(radian)
        draw_boy(x, y)

def main():
    """메인 실행 함수 - 사각형과 원운동을 번갈아 무한 반복"""
    try:
        while True:
            move_rectangle()
            move_circle()
    except KeyboardInterrupt:
        print("프로그램을 종료합니다.")

if __name__ == "__main__":
    main()
    close_canvas()
