import pygame
import math

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Menu")
fps = 60
timer = pygame.time.Clock()

IDLE = "idle"
HOLDING = "holding"
PULLING = "pulling"
LAUNCHED = "launched"

state = IDLE

class Ball:
    def __init__(self, x, y):
        self.start_x = x
        self.start_y = y
        self.x = float(x)
        self.y = float(y)
        self.radius = 20
        self.velocity_x = 0
        self.velocity_y = 0
        self.gravity = 0.4
        self.omega = 0
        self.magnus_c = 0.12
        self.spin_decay = 0.99

    def update(self):
        if state == LAUNCHED:
            magnus_x = self.magnus_c * self.omega * self.velocity_y
            magnus_y = self.magnus_c * self.omega * self.velocity_x
            self.velocity_x += magnus_x
            self.velocity_y += magnus_y + self.gravity
            self.x += self.velocity_x
            self.y += self.velocity_y
            self.omega *= self.spin_decay


    def reset(self):
        self.x = float(self.start_x)
        self.y = float(self.start_y)
        self.velocity_x = 0
        self.velocity_y = 0
        self.omega = 0

    def draw(self, surface):
        pygame.draw.circle(surface, "red", (int(self.x), int(self.y)), self.radius)

    def contains_point(self, mx, my):
        return math.hypot(mx - self.x, my - self.y) <= self.radius




MAX_PULL = 50
POWER = 0.2

def calculate_velocity(ball_x, ball_y, mouse_x, mouse_y):
    dx = mouse_x - ball_x
    dy = mouse_y - ball_y
    distance = math.hypot(dx, dy)
    distance = min(distance, MAX_PULL)
    if distance > 0:
        velocity_x = -(dx / distance) * distance * POWER
        velocity_y = -(dy / distance) * distance * POWER
    else:
        velocity_x, velocity_y = 0.0, 0.0
    return velocity_x, velocity_y


def calculate_spin(click_y, ball_center_y, ball_radius, velocity_x, velocity_y):
    offset = (click_y - ball_center_y) / ball_radius
    offset = max(-1.0, min(1.0, offset))
    speed = math.hypot(velocity_x, velocity_y)
    max_omega = 0.4
    omega = offset * max_omega * (speed / 20)
    omega = max(-max_omega, min(max_omega, omega))

    return omega



ball = Ball(100, 300)
click_pos = None
drag_pos = None

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos
            if state == IDLE and ball.contains_point(mx, my):
                state = HOLDING
                click_pos = (mx, my)

        if event.type == pygame.MOUSEMOTION:
            if state == HOLDING:
                mx, my = event.pos
                dx = mx - ball.x
                dy = my - ball.y
                if math.hypot(dx, dy) > 5:
                    state = PULLING
            if state == PULLING:
                drag_pos = event.pos

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if state == PULLING and drag_pos is not None:
                velocity_x, velocity_y = calculate_velocity(ball.x, ball.y, drag_pos[0], drag_pos[1])
                ball.velocity_x = velocity_x
                ball.velocity_y = velocity_y
                ball.omega = calculate_spin(click_pos[1], ball.y, ball.radius, velocity_x, velocity_y)
                state = LAUNCHED
            elif state == HOLDING:
                state = IDLE
    ball.update()

    if state == LAUNCHED:
        if ball.x < -50 or ball.x > WIDTH + 50 or ball.y > HEIGHT + 50:
            ball.reset()
            state = IDLE

    screen.fill("white")
    ball.draw(screen)
    pygame.display.flip()
    timer.tick(fps)

pygame.quit()