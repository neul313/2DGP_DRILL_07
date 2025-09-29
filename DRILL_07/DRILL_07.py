from pkgutil import get_loader

from pico2d import *
import random


# Game object class here
class Grass:
    def __init__(self):
        #생성자 함수 초기화 수행
        self.image = load_image('grass.png')
    def draw(self):
        self.image.draw(400,30)
    def update(self):
        pass

class Boy:
    def __init__(self):
        self.image = load_image('run_animation.png')
        self.x = random.randint(100,700)
        self.frame = random.randint(0,7)
    def draw(self):
        self.image.clip_draw(self.frame * 100,0,100,100,self.x,90)
    def update(self):
        self.x += 5
        self.frame = (self.frame + 1) % 8

class Zombie:
    def __init__(self):
        self.image = load_image('zombie_run_animation.png')
        self.x, self.y = 100,170
        self.frame = 0
    def update(self):
        self.frame = (self.frame + 1) % 10
        self.x += 5
    def draw(self):
        frame_width = self.image.w // 10
        frame_height = self.image.h
        self.image.clip_draw(self.frame * frame_width,0,frame_width,frame_height,
                             self.x,self.y, frame_width // 2 , frame_height // 2)


class Ball:
    def __init__(self):
        self.size = random.randint(0,1)

        if self.size == 0:
            self.image = load_image('ball21x21.png')
        elif self.size == 1:
            self.image = load_image('ball41x41.png')

        self.x, self.y = random.randint(20,780), 599
        self.down = random.randint(5,20)

    def update(self):
        self.y -= self.down
        if self.y < 50:
            self.y = 50

    def draw(self):
        self.image.draw(self.x, self.y)

def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False

def reset_world():
    global running
    global world # world list - 모든 객체들을 갖고 있는 리스트


    world = []
    running = True
    #땅을 만들고 월드에 추가
    grass = Grass()
    world.append(grass)
    #소년 11명을 만들고 월드에 추가
    team = [Boy() for _ in range(11)]
    world +=team

    BALL = [Ball() for _ in range(20)]
    world += BALL

    zombie = Zombie()
    world.append(zombie)
    pass

#게임 로직
def update_world():
    for game_object in world:
        game_object.update()
    pass


def render_world():
    #월드에 객체들을 그린다.
    clear_canvas()
    for game_object in world:
        game_object.draw()
    update_canvas()


open_canvas()
reset_world()

while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)

close_canvas()
