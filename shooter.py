from random import randint

from pygame import *
width = 700
height = 500
window = display.set_mode((width, height))
display.set_caption("maze")
background = transform.scale(image.load("space.jpg"),(width, height))
mixer.init()
mixer.music.load("cosmosm.mp3")
mixer.music.play()
clock = time.Clock()
FPS = 40

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, x, y, speed, w=65, h=65):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (w,h))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < width - 100:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet("bullet.png", self.rect.centerx, self.rect.top, 10, w=30,h=40)
        bullets.add(bullet)

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()


missed = 0
score = 0
class Enemy(GameSprite):
    def update(self):
        global missed
        self.rect.y += self.speed
        if self.rect.y > height:
            self.rect.x = randint(100, width-100)
            self.rect.y = 0
            missed += 1


font.init()
font1 = font.SysFont("Arial", 50)
bullets = sprite.Group()
player = Player("racket.png", 300,400,10)
monsters = sprite.Group()
asteroids = sprite.Group()


def start_game():
    global player, monsters, bullets, missed, score, finish, result_text
    global  num_fire, reload, reload_start_time
    missed = 0
    score = 0
    finish = False
    result_text = font1.render("", True, (255, 255, 255))

    player.rect.x = 300
    player.rect.y = 430
    num_fire = 0
    reload = False
    reload_start_time = 0

    asteroids.empty()
    bullets.empty()
    monsters.empty()
    for i in range(2):
        asteroid= Enemy("asteroid.png", randint(0, width - 65), randint(-150, -40), 2)
        asteroids.add(asteroid)


    for i in range(5):
        enemy = Enemy("tefshi.png", randint(0, width - 65), randint(-150, -40), 2)
        monsters.add(enemy)

start_game()
game = True
finish = False
while game:
    window.blit(background,(0,0))
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE and not finish and not reload:
                mixer.music.load("shot.mp3")
                mixer.music.play()
                player.fire()
                num_fire += 1
                if num_fire >=10:
                    reload = True
                    reload_start_time = time.get_ticks()

            if e.key == K_r:
                start_game()

    if not finish:
        player.update()
        monsters.update()
        bullets.update()
        asteroids.update()
        if reload:
            now_time = time.get_ticks()
            if now_time - reload_start_time >= 1000:
                reload = False
                num_fire = 0
        text_score = font1.render("Destroyed:" + str(score), True, (255, 255, 255))
        text_missed = font1.render("Missed:" + str(missed), True, (255, 255, 255))
        window.blit(text_missed,(10,10))
        window.blit(text_score,(10,40))
        if sprite.spritecollide(player, monsters, True) or sprite.spritecollide(player, asteroids, True):
            finish = True
            result_text = font1.render("You Lose", True, (255,0,0))
        hits = sprite.groupcollide(bullets, monsters, True, True)
        for i in hits:
            score +=1
            enemy = Enemy("tefshi.png", randint(0, width - 100), randint(-150,-40),2)
            monsters.add(enemy)

        if score >=20:
            finish = True
            result_text = font1.render("YOU WIN", True, (255,255,255))
        if missed > 25:
            finish = True
            result_text = font1.render("YOU LOSE", True, (255, 255, 255))
        player.reset()
        monsters.draw(window)
        bullets.draw(window)
        asteroids.draw(window)


    if finish:
        window.blit(result_text, (width / 2-80, height / 2))
        restart_text = font1.render("Press R to restart", True, (255, 255, 255))
        window.blit(restart_text, (width // 2 - 150, height // 2 + 40))
    if reload:
        text_reload = font1.render("Reloading...", True, (255,0,0))
        window.blit(text_reload,(280,450))
    clock.tick(FPS)
    display.update()
