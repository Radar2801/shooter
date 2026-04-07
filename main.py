import pygame
from random import randint


class Sprite:
    def __init__(self, center, image):
        self.image = image
        self.rect = self.image.get_frect()
        self.rect.center = center

    def render(self):
        surface.blit(self.image, self.rect)


class Player(Sprite):
    def __init__(self, center, image, speed, health):
        super().__init__(center, image)
        self.speed = speed
        self.health = health
        self.max_health = health

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right>700:
            self.rect.right = 700
    


class Bullet(Sprite):
    def __init__(self, center, image, speed, damage):
        super().__init__(center, image)
        self.speed = speed
        self.damage = damage

    def update(self):
        self.rect.y -= self.speed


class Enemy(Sprite):
    def __init__(self, center, image, speed, health):
        super().__init__(center, image)
        self.speed = speed
        self.health = health

    def update(self):
        self.rect.y += self.speed


pygame.init()

window = pygame.Window("Стрелялка", (700, 500))
surface = window.get_surface()
clock = pygame.Clock()
font = pygame.sysfont.SysFont("Arial",32)

pygame.mixer.music.load("space.ogg")
pygame.mixer.music.set_volume(0.1)
pygame.mixer.music.play(-1)

fire_sound = pygame.Sound("fire.ogg")
fire_sound.set_volume(0.2)


background_image = pygame.image.load("images/galaxy.jpg").convert_alpha()
background_image = pygame.transform.scale(background_image, [700, 500])

bullet_image = pygame.image.load("images/bullet.png").convert_alpha()
bullet_image = pygame.transform.scale(bullet_image, [10, 20])

enemy_image = pygame.image.load("images/ufo.png").convert_alpha()
enemy_image = pygame.transform.scale(enemy_image, [100, 80])

player_image = pygame.image.load("images/rocket.png").convert_alpha()
player_image = pygame.transform.scale(player_image, [80, 100])
player = Player((350, 450), player_image, 7, 10)

enemies = []
bullets = []
running = True

for y in range(-100, -600, -100):
    x = randint(100, 600)
    enemy = Enemy([x, y], enemy_image, randint(100, 400) / 100, 1)
    enemies.append(enemy)

while running:
    for event in pygame.event.get():
        if event.type == pygame.WINDOWCLOSE:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullet = Bullet(player.rect.center, bullet_image, 10, 1)
                bullets.append(bullet)
                fire_sound.play()
            if event.key == pygame.K_r and player.health <= 0:
                bullets.claer()
                enemies.clear()
                for y in range(-100, -600, -100):
                    x = randint(100, 600)
                    enemy = Enemy([x, y], enemy_image, randint(100, 400) / 100, 1)
                    enemies.append(enemy)
                player.health = player.max_health
                player.rect.center = [350,450]

    if player.health > 0:
        player.update()
        for bullet in bullets:
            bullet.update()
            if bullet.rect.bottom <= 0:
                bullets.remove(bullet)
        for enemy in enemies:
            enemy.update()
            if enemy.rect.top >= 500 or enemy.rect.colliderect(player.rect):
                if enemy.rect.colliderect(player.rect):
                    player.health -= 1
                enemies.remove(enemy)
                x = randint(100, 600)
                enemy = Enemy([x, -100], enemy_image, randint(100, 400) / 100, 1)
                enemies.append(enemy)

        for bullet in bullets:
            for enemy in enemies:
                if bullet.rect.colliderect(enemy.rect):
                    bullets.remove(bullet)
                    enemy.health -= bullet.damage
                    if enemy.health <= 0:
                        enemies.remove(enemy)
                        x = randint(100, 600)
                        enemy = Enemy([x, -100], enemy_image, randint(100, 400) / 100, 1)
                        enemies.append(enemy)
                    break

    surface.fill("purple")
    surface.blit(background_image, (0, 0))
    for bullet in bullets:
        bullet.render()
    for enemy in enemies:
        enemy.render()
    player.render()

    w, h = 200, 20
    rect = pygame.Rect([10, 10], [w, h])
    pygame.draw.rect(surface, [155, 0, 0], rect)

    w = player.health / player.max_health * w
    rect = pygame.Rect([10, 10], [w, h])
    pygame.draw.rect(surface, [255, 50, 50], rect)
    #                          r    g   b
    if player.health <= 0:
        text = "Вы проиграли!\nНажмите r для перезапуска."
        img = font.render(text,True,"black")

        rect = pygame.Rect([0,0],[img.width + 20,img.height + 20])
        rect.center = [350,250]
        pygame.draw.rect(surface,"white",rect)

        rect = img.get_rect()
        rect.center = [350,250]
        surface.blit(img,rect)

    window.flip()

    clock.tick(60)