import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math
import random

# Init pygame + OpenGL
pygame.init()
display = (900, 600)
pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
pygame.display.set_caption("3D Love – OpenGL")

gluPerspective(45, display[0] / display[1], 0.1, 1000.0)
glTranslatef(0.0, 0.0, -40)

glEnable(GL_POINT_SMOOTH)
glEnable(GL_BLEND)
glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

# Generate stars
stars = [(random.uniform(-50,50), random.uniform(-50,50), random.uniform(-80,0)) for _ in range(600)]

def draw_stars():
    glPointSize(2)
    glBegin(GL_POINTS)
    glColor4f(1,1,1,0.6)
    for x,y,z in stars:
        glVertex3f(x,y,z)
    glEnd()

def draw_heart(scale):
    glPointSize(3)
    glBegin(GL_POINTS)
    glColor3f(1,0.2,0.5)

    for t in range(0,360,2):
        a = math.radians(t)
        x = scale * 16 * math.sin(a)**3
        y = scale * (
            13*math.cos(a)
            - 5*math.cos(2*a)
            - 2*math.cos(3*a)
            - math.cos(4*a)
        )
        glVertex3f(x, y, 0)

    glEnd()

clock = pygame.time.Clock()
beat = 0
angle = 0
running = True

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    # Camera rotation
    glPushMatrix()
    angle += 0.3
    glRotatef(angle, 0, 1, 0)

    draw_stars()

    # Heart beat
    beat += 0.08
    scale = 0.8 + 0.15 * math.sin(beat)
    draw_heart(scale * 0.6)

    glPopMatrix()
    pygame.display.flip()

pygame.quit()
