from pygame import *
from random import randint
from time import time as timer
image_bg = "People_4.jpg"
image_hero = "People_2.jpg"
image_enemy = "People_3.jpg"
image_bullet = "Peoples.jpg" #Jangan dihiraukan nama filenya:]
image_asteroid = "People5.jpg"

score = 0
miss = 0
life = 5

width = 700
height = 500
display.set_caption("Tembak-tembakan")
window = display.set_mode((width, height))
background = transform.scale(image.load(image_bg),(width, height))

mixer.init()
mixer.music.load("space.ogg")
mixer.music.set_volume(0.075)
mixer.music.play()

font.init()
font1 = font.Font(None, 35)
font2 = font.Font(None, 80)
win = font2.render("YOU WIN", True, (0, 255, 0))
lose = font2.render("YOU LOSE", True, (255, 0, 0))

tembak = mixer.Sound("fire.ogg")
tembak.set_volume(0.075)

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, x, y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_RIGHT] and self.rect.x < 615:
            self.rect.x += self.speed
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
    def fire(self):
        bullet = Bullet(image_bullet, player.rect.centerx, player.rect.top, 20, 40, 40)
        si_botak.add(bullet)

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global miss
        if self.rect.y > height:
            self.rect.x = randint(10, 620)
            self.rect.y = 0
            miss = miss + 1

class Asteroid(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global miss
        if self.rect.y > height:
            self.rect.x = randint(10, 620)
            self.rect.y = 0

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

player = Player(image_hero, 325, 400, 80, 80, 11)

monsters = sprite.Group()
for i in range(5):
    botox = Enemy(image_enemy, randint(10, 620), -40, randint(25, 100), randint(25, 100), randint(5, 7))
    monsters.add(botox)

asteroids = sprite.Group()
for i in range(3):
    young_lion = Asteroid(image_asteroid, randint(10, 620), -40, 40, 40, randint(2, 4))
    asteroids.add(young_lion)

si_botak = sprite.Group()
finish = False
run = True
num_fire = 0
Reload_time = False
life_color = (0, 255, 0)
while run:
   
    for e in event.get():
        
        if e.type == QUIT:
            run = False
        
        elif e.type == KEYDOWN:
          
            if e.key == K_SPACE:
               
                if num_fire < 20 and Reload_time == False:
                    num_fire += 1
                    player.fire()
                    tembak.play()

                if num_fire >= 20 and Reload_time == False:
                    last_time = timer()
                    Reload_time = True

    if not finish:
        window.blit(background, (0,0))
       
        text_score = font1.render("score: " + str(score), 1, (255, 255, 255))
        window.blit(text_score, (10, 10))
        
        text_missed = font1.render("missed: " + str(miss), 1, (255, 255, 255))
        window.blit(text_missed, (10, 40))
        
        player.update()
        player.reset()

        monsters.update()
        monsters.draw(window)
       
        asteroids.update()
        asteroids.draw(window)
        
        si_botak.update()
        si_botak.draw(window)
        
        if Reload_time == True:
            now_time = timer()
            
            if int(now_time) - int(last_time) <= 3:
                text_reloud = font1.render("Relouding....", 1, (210, 255, 255))
                window.blit(text_reloud, (300, 440))
           
            else:
                num_fire = 0
                Reload_time = False
        
        interaction = sprite.groupcollide(si_botak, monsters, True, True)
        
        for c in interaction:
            score = score+1
            botox = Enemy(image_enemy, randint(80, width - 80), randint(-50, 0), 80, 40, randint(1, 5))
            monsters.add(botox)

        if miss >= 5 or sprite.spritecollide(player, monsters, False) or sprite.spritecollide(player, asteroids, False):
            finish = True
            window.blit(lose, (200, 250))
        
        if sprite.spritecollide(player, monsters, True):
            life -= 1
            botox = Enemy(image_enemy, randint(80, width - 80), randint(-50, 0), 80, 40, randint(1, 5))
            monsters.add(botox)

        if sprite.spritecollide(player, asteroids, True):
            life -= 1
            young_lion = Asteroid(image_asteroid, randint(80, width - 80), randint(-50, 0), 80, 40, randint(1, 5))
            asteroids.add(young_lion)

        text_life = font1.render(str(life), True, (life_color))
        window.blit(text_life, (350, 20))

        if life == 4:
            life_color = (138, 255, 0)
        elif life == 3:
            life_color = (255, 255, 0)
        elif life == 2:
            life_color = (255, 190, 0)
        elif life == 1:
            life_color = (255, 50, 0)
        elif life == 0:
            life_color = (255, 0, 0)

        if score >= 50:
            finish = True
            window.blit(win, (200, 250))
        display.update()

    else:
        finish = False
        miss = 0
        score = 0

        for b in si_botak:
            b.kill()

        for m in monsters:
            m.kill()

        time.delay(3000)

        for i in range(1, 6):
            botox = Enemy(image_enemy, randint(10, 620), 0, randint(25, 100), randint(25, 100), randint(5, 7))
            monsters.add(botox)
    time.delay(50)
