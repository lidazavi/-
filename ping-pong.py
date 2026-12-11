from pygame import *
class GameSprite(sprite.Sprite):
    def __init__(self, image_player, player_x, player_y, w, h,  player_speed):
        super().__init__()
        self.image = transform.scale(image.load(image_player), (w, h))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def __init__(self, image_player, player_x, player_y, w, h,  player_speed, key_up, key_down):
        super().__init__(image_player, player_x, player_y, w, h,  player_speed)
        self.key_up = key_up
        self.key_down = key_down
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[self.key_up] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys_pressed[self.key_down] and self.rect.y < 435:
            self.rect.y += self.speed

player_1 = Player('racket.png', 30, 200, 50, 150, 4, K_w, K_s)
player_2 = Player('racket.png', 620, 20, 50, 150, 4, K_UP, K_DOWN)

speed_x = 3
speed_y = 3

ball = GameSprite('tenis_ball.png', 350, 450, 50, 50, 5)

window = display.set_mode((700, 500))
display.set_caption('Пин-понг')
window.fill((149,227,130))

clock = time.Clock()
game = True

finish = False
font.init()
font1 = font.Font(None, 35)
lose1 = font1.render('PLAYER 1 LOSE', True, (180, 0, 0))
lose2 = font1.render('PLAYER 2 LOSE', True, (180, 0, 0))


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    if finish == False:
        window.fill((149,227,130))
        ball.rect.x += speed_x
        ball.rect.y += speed_y

        if ball.rect.y > 500 -50 or ball.rect.y <0:
            speed_y *= -1

        if sprite.collide_rect(player_1, ball) or sprite.collide_rect(player_2, ball):
            speed_x *= -1
        
        if ball.rect.x <0:
            finish = True
            window.blit(lose1, (250, 250))
        if ball.rect.x >650:
            finish = True
            window.blit(lose2, (250, 250))
        player_1.update()
        player_1.reset()
        player_2.update()
        player_2.reset()
        ball.reset()
    display.update()
    clock.tick(60)