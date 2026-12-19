from pygame import *
from random import randint

mixer.init()
mixer.music.load('back.mp3')
mixer.music.play()
fire_sound = mixer.Sound('dead.mp3')
bg_sound = mixer.Sound('back.mp3')

font.init()
font1 = font.SysFont ('Arial', 80)
lose = font1.render('YOU LOSE', True, (255, 0, 0))
win = font1.render('YOU WIN', True, (0, 255, 0))
font2 = font.SysFont('Arial', 26)

img_back = "backgammon.png" 
img_hero = "cube.png"
img_enemy = "saw.png"
img_bullet = "accurate.png"
img_asteroid = "block.png"

score = 0

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(
            image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet(img_bullet, self.rect.centerx - 30, self.rect.top - 10, 50, 40, -15)
        bullets.add(bullet)

lost = 0 

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost = lost + 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()
        

win_width = 700
win_height = 500
display.set_caption('shooter')
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load(img_back), (win_width, win_height))

ship = Player(img_hero, 5, win_height - 100, 90, 100, 10)

monsters = sprite.Group()
monster1 = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 80, randint(1,5))
monster2 = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 80, randint(1,5))
monster3 = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 80, randint(1,5))
monster4 = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 80, randint(1,5))
monster5 = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 80, randint(1,5))
monsters.add(monster1, monster2, monster3, monster4, monster5)

asteroids = sprite.Group()
asteroid1 = Enemy(img_asteroid, randint(80, win_width - 80), -40, 120, 120, randint(1,3))
asteroid2 = Enemy(img_asteroid, randint(80, win_width - 80), -40, 120, 120, randint(1,3))
asteroid3 = Enemy(img_asteroid, randint(80, win_width - 80), -40, 120, 120, randint(1,3))
asteroids.add(asteroid1, asteroid2, asteroid3)

bullets = sprite.Group()

finish = False
run = True

while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                fire_sound.play()
                ship.fire()

    if not finish:
        window.blit(background,(0,0))

        text_lose = font2.render("missed: " + str(lost), 1, (255,255,255))
        text_score = font2.render("score: " + str(score), 1, (255,255,255))
        window.blit(text_lose, (10, 50))
        window.blit(text_score, (10, 20))

        ship.update()
        bullets.update()
        monsters.update()
        monsters.draw(window)
        asteroids.update()
        asteroids.draw(window)
        bullets.draw(window)
        ship.reset()        

        collides = sprite.groupcollide(monsters, bullets, True, True)
        collidesa = sprite.groupcollide(asteroids, bullets, True, True)
        for c in collides:
            score = score + 1
            monster = Enemy(img_enemy, randint(80, win_width -80), -40, 80, 80, randint(1, 5))
            monsters.add(monster)

        for c in collidesa:
            score = score + 1
            asteroid = Enemy(img_asteroid, randint(80, win_width -80), -40, 120, 120, randint(1, 5))
            asteroids.add(asteroid)

        if sprite.spritecollide(ship, monsters, False) or sprite.spritecollide(ship, asteroids, False) or lost > 2:
            finish = True
            window.blit(lose, (200,200))

        if score == 50:
            finish = True
            window.blit(win, (200,200))

        display.update()

    else:
        finish = False
        score = 0
        lost = 0
        for b in bullets:
            b.kill()
        for m in monsters:
            m.kill()
        for a in asteroids:
            a.kill()

        time.delay(3000)
        for i in range(1, 6):
            monster = Enemy(img_enemy, randint(80, win_width -80), -40, 80, 80, randint(1, 5))
            monsters.add(monster)
        for i in range(1, 3):
            asteroid = Enemy(img_asteroid, randint(80, win_width -80), -40, 120, 120, randint(1, 5))
            asteroids.add(asteroid)
    time.delay(50)
    