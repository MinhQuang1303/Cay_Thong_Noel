import cv2
import mediapipe as mp
import pygame
import math
import random


pygame.init()
SW, SH = 1280, 720
screen = pygame.display.set_mode((SW, SH))
pygame.display.set_caption("Magic Christmas Tree")
clock = pygame.time.Clock()


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7)


def draw_procedural_heart(surface, center_x, center_y, size_scale):
  
    points = []
    for t in range(0, 628, 5): 
        angle = t / 100.0
   
        x = 16 * (math.sin(angle) ** 3)
        y = -(13 * math.cos(angle) - 5 * math.cos(2 * angle) - 2 * math.cos(3 * angle) - math.cos(4 * angle))
   
        px = center_x + x * size_scale
        py = center_y + y * size_scale
        points.append((px, py))
    
    if len(points) > 2:
        pygame.draw.polygon(surface, (255, 20, 60), points)
        pygame.draw.lines(surface, (255, 100, 150), True, points, 3) 

class Particle:
    def __init__(self, offset, color=None, is_star=False):
        self.ox, self.oy = offset
        self.x, self.y = random.randint(0, SW), random.randint(0, SH)
        self.z = random.uniform(0.7, 1.3) 
        self.is_star = is_star
        
        if is_star:
            self.base_color = (255, 255, 50) 
            self.size = random.randint(10, 15)
        else:

            self.base_color = color if color else random.choice([(255, 215, 0), (255, 50, 50), (50, 200, 50), (255, 255, 255)])
            self.size = int(random.randint(3, 6) * self.z)

        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(5, 15) * self.z
        self.vx, self.vy = math.cos(angle) * speed, math.sin(angle) * speed

    def update(self, tx, ty, mode):
        if mode == "gather":

            target_x = tx + self.ox * self.z
            target_y = ty + self.oy * self.z
   
            self.x += (target_x - self.x) * (0.1 * self.z)
            self.y += (target_y - self.y) * (0.1 * self.z)
        else:
     
            self.x += self.vx
            self.y += self.vy
            if self.x < 0 or self.x > SW: self.vx *= -1
            if self.y < 0 or self.y > SH: self.vy *= -1

    def draw(self, surf):
        if self.is_star:
            glow_radius = self.size * 4
            surf_glow = pygame.Surface((glow_radius*2, glow_radius*2), pygame.SRCALPHA)
            pygame.draw.circle(surf_glow, (*self.base_color, 100), (glow_radius, glow_radius), glow_radius)
            surf.blit(surf_glow, (self.x - glow_radius, self.y - glow_radius))
            pygame.draw.circle(surf, (255, 255, 255), (int(self.x), int(self.y)), self.size // 2)
        else:
            pygame.draw.circle(surf, self.base_color, (int(self.x), int(self.y)), self.size)

particles = []
TREE_HEIGHT = 450
TREE_WIDTH = 350
for _ in range(1200):
    r = random.random()  
    oy = -TREE_HEIGHT * r 
    width_at_height = TREE_WIDTH * (1 - r) 
    ox = (random.random() - 0.5) * width_at_height
    
    particles.append(Particle((ox, oy)))


for _ in range(5):
 
    particles.append(Particle((0, -TREE_HEIGHT - 20), is_star=True))

cap = cv2.VideoCapture(0)
tree_pos = [SW//2, SH-100]
font_ui = pygame.font.SysFont("Arial", 18, bold=True)

while True:
    screen.fill((10, 15, 30)) 
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); cap.release(); exit()

    ret, frame = cap.read()
    if not ret: break
    frame = cv2.flip(frame, 1)
    
    results = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    mode = "gather"
    heart_active = False

    if results.multi_hand_landmarks:
        lm1 = results.multi_hand_landmarks[0].landmark
        
        
        target_x = int(lm1[0].x * SW)
        target_y = int(lm1[0].y * SH)
        tree_pos[0] += (target_x - tree_pos[0]) * 0.15
        tree_pos[1] += (target_y - tree_pos[1]) * 0.15

        for hl in results.multi_hand_landmarks:
          
            fingers_open = 0
            for t in [8, 12, 16, 20]:
                if hl.landmark[t].y < hl.landmark[t-2].y:
                    fingers_open += 1
            if fingers_open >= 4:
                mode = "explode"
        
    
        if len(results.multi_hand_landmarks) == 2:
            lm2 = results.multi_hand_landmarks[1].landmark
            
            dist = math.hypot(lm1[8].x - lm2[8].x, lm1[8].y - lm2[8].y)
            if dist < 0.06: 
                heart_active = True

  
    for p in particles:
        p.update(tree_pos[0], tree_pos[1], mode)
        p.draw(screen)

    
    if heart_active:
        draw_procedural_heart(screen, SW//2, SH//2, 15) 

    
    cam_small = cv2.resize(frame, (240, 180))
    cam_surf = pygame.surfarray.make_surface(cv2.cvtColor(cam_small, cv2.COLOR_BGR2RGB).swapaxes(0, 1))
    screen.blit(cam_surf, (20, 20))
    pygame.draw.rect(screen, (255, 215, 0), (18, 18, 244, 184), 2)

   
    guides = [
        "✊ Nam tay: Hien cay thong", 
        "✋ Xoe tay: No tung", 
        "🫶 Cham 2 ngon tro: Trai tym"
      
    ]
    for i, g in enumerate(guides):
        label = font_ui.render(g, True, (200, 200, 200))
        screen.blit(label, (SW//2 - 100, SH - 120 + i*25))

    pygame.display.flip()
    clock.tick(60)