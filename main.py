from pygame import *
from random import randint

font.init()
font1 = font.SysFont('Arial', 40)
win_text = font1.render('PLAYER №1 LOSE', True, (84, 150, 90))
lose_text = font1.render('PLAYER №2 LOSE', True, (84, 150, 90))
font2 = font.SysFont('Arial', 40)

img_player1 = "tennis.jpg"
img_player2 = "tennis.jpg"
img_ball = "ball.jpg"

score = 0
goal = 10
lost = 0
max_lost = 3

win_width = 600
win_height = 500
display.set_caption("PING PONG")
window = display.set_mode((win_width, win_height))

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height - 80:
            self.rect.y += self.speed

    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed

player1 = Player(img_player1, 30, 200, 50, 150, 25)
player2 = Player(img_player2, 520, 200, 50, 150, 25)
ball = GameSprite(img_ball, 200, 200, 50, 50, 10)

finish = False
game = True
speed_x = 3
speed_y = 3
colors = (161, 197, 212)
fps = 60
clock = time.Clock()

while game != False:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
        window.fill(colors)
        player1.reset()
        player2.reset()
        ball.reset()
        player1.update_l()
        player2.update_r()
        ball.rect.x += speed_x
        ball.rect.y += speed_y

        if sprite.collide_rect(player1, ball) or sprite.collide_rect(player2, ball):
            speed_x *= -1
            speed_y += 1

        if ball.rect.y < 0 or ball.rect.y > win_height -50:
            speed_y *= -1

        if ball.rect.x < 0:
            finish = True
            window.blit(lose_text, (200, 200))

        if ball.rect.x > 700:
            finish = True
            window.blit(win_text, (200, 200))

    display.update()
    clock.tick(fps)