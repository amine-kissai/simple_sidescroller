import pygame
from settings import GROUND_Y
from utils import slice_sheet

class Player:
    def __init__(self, image_path, walk_path, guard_path, height, speed=5):
        # --- Idle sprite setup ---
        # load and scale idle image
        self.raw_idle = pygame.image.load(image_path).convert_alpha()
        ow, oh = self.raw_idle.get_size()
        self._aspect_ratio = ow / oh
        self.height = height
        self.width = int(self._aspect_ratio * height)
        self.image = pygame.transform.scale(
            self.raw_idle,
            (self.width, self.height)
        )

        # --- Walking animation setup ---
        sheet = pygame.image.load(walk_path).convert_alpha()
        sheet_w, sheet_h = sheet.get_size()
        cols = 3
        rows = 2
        frame_w = sheet_w // cols
        frame_h = sheet_h // rows
        raw_frames = slice_sheet(sheet, frame_w, frame_h, cols, rows)
        scale = height / frame_h
        self.walk_frames = [
            pygame.transform.scale(
                frame,
                (int(frame_w * scale), height)
            )
            for frame in raw_frames
        ]

        # --- Guard sprite setup ---
        self.raw_guard = pygame.image.load(guard_path).convert_alpha()
        print(f"Guard image loaded: {guard_path}")  # Debug print
        gw, gh = self.raw_guard.get_size()
        guard_scale = height / gh
        self.guard_image = pygame.transform.scale(
            self.raw_guard,
            (int(gw * guard_scale), height)
        )

        # Animation state
        self.current_frame = 0
        self.state = 'idle'  # can be 'idle', 'walk', or 'guard'

        # Position & movement
        self.x = 0
        self.y = 0
        self.speed = speed
        self.facing = 1

        # Physics
        self.vel_x = 0  # Add this line
        self.vel_y = 0
        self.gravity = 0.5
        self.jump_strength = 10
        self.on_ground = True

    def get_image(self):
        # choose frame based on state
        if self.state == 'walk':
            img = self.walk_frames[int(self.current_frame)]
        elif self.state == 'guard':
            img = self.guard_image
        else:
            img = self.image

        # flip if facing left
        if self.facing < 0:
            return pygame.transform.flip(img, True, False)
        return img

    def move(self, dx, dy=0):
        self.x += dx
        self.y += dy
        self.vel_x = dx
        if dx > 0:
            self.facing = 1
        elif dx < 0:
            self.facing = -1
        # Only change state if not guarding
        if self.state != 'guard':
            if dx != 0:
                self.state = 'walk'
            else:
                self.state = 'idle'

    def set_speed(self, new_speed):
        self.speed = max(0, min(new_speed, 20))

    def jump(self):
        if self.on_ground:
            self.vel_y = -self.jump_strength
            self.on_ground = False
            self.state = 'idle'

    def guard(self):
        # Can only guard when on ground
        if self.on_ground:
            self.state = 'guard'

    def update(self):
        # Advance animation if walking
        if self.state == 'walk':
            self.current_frame = (self.current_frame + 0.2) % len(self.walk_frames)
        else:
            self.current_frame = 0

        # Apply gravity
        self.vel_y += self.gravity
        self.y += self.vel_y

        # Floor collision
        if self.y + self.height >= GROUND_Y:
            self.y = GROUND_Y - self.height
            self.vel_y = 0
            self.on_ground = True
            # Only change state if not guarding and moving
            if self.state != 'guard':
                if abs(self.vel_x) > 0:
                    self.state = 'walk'
                else:
                    self.state = 'idle'
