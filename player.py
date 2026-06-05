import pygame

from animations import load_asset, load_gif_frames
from collision import CollisionManager


class Player:
    """Player sprite with animation and physics."""
    MOVE_SPEED = 5
    GRAVITY = 1
    JUMP_STRENGTH = -18
    ANIMATION_DELAY = 100
    GROUND_OFFSET = 80

    def __init__(self, x, y, screen_width=0, screen_height=0, scale=1, background_mask=None):
        self.right_frames = load_gif_frames(load_asset(["assets", "images", "75941 (1) (1).gif"]))
        self.left_frames = load_gif_frames(load_asset(["assets", "images", "75941 (1) (7).gif"]))
        
        # Scale frames based on scale factor
        self.right_frames = [pygame.transform.scale(f, (int(f.get_width() * scale), int(f.get_height() * scale))) for f in self.right_frames]
        self.left_frames = [pygame.transform.scale(f, (int(f.get_width() * scale), int(f.get_height() * scale))) for f in self.left_frames]
        
        self.frames = self.right_frames
        self.image = self.frames[0]
        self.rect = self.image.get_rect(midbottom=(x, y))
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.scale = scale
        self.velocity_y = 0
        self.frame_index = 0
        self.animation_timer = 0
        self.direction = "right"
        self.collision_manager = CollisionManager(background_mask) if background_mask else None
        self.ground_y = screen_height - (self.GROUND_OFFSET * scale) if screen_height else 0

    def update(self, dt, keys, screen_width=0, screen_height=0):
        """Update player position, animation, and physics with pixel-perfect collision."""
        self.screen_width = screen_width or pygame.display.get_surface().get_width()
        self.screen_height = screen_height or pygame.display.get_surface().get_height()
        self.ground_y = self.screen_height - (self.GROUND_OFFSET * self.scale)

        moving = False
        prev_direction = self.direction
        
        # Scale movement speed
        move_speed = self.MOVE_SPEED * self.scale
        
        if keys[pygame.K_LEFT]:
            self.rect.x = max(0, self.rect.x - move_speed)
            self.direction = "left"
            moving = True
        elif keys[pygame.K_RIGHT]:
            self.rect.x = min(self.screen_width - self.rect.width, self.rect.x + move_speed)
            self.direction = "right"
            moving = True

        # Apply gravity
        self.velocity_y += self.GRAVITY
        self.rect.y += self.velocity_y

        # Collision detection
        if self.collision_manager:
            self.rect, self.velocity_y, _ = self.collision_manager.check_collision(self.rect, self.velocity_y)
        else:
            # Fallback to simple ground collision if no collision manager
            if self.rect.bottom >= self.ground_y:
                self.rect.bottom = self.ground_y
                self.velocity_y = 0

        # Boundary checks
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > self.screen_width:
            self.rect.right = self.screen_width

        if prev_direction != self.direction:
            self.frame_index = 0
            self.animation_timer = 0
        self.frames = self.left_frames if self.direction == "left" else self.right_frames

        if moving:
            self.animation_timer += dt
            if self.animation_timer >= self.ANIMATION_DELAY:
                self.animation_timer -= self.ANIMATION_DELAY
                self.frame_index = (self.frame_index + 1) % len(self.frames)
            self.image = self.frames[self.frame_index]
        else:
            self.frame_index = 0
            self.animation_timer = 0
            self.image = self.frames[0]

    def jump(self):
        """Execute a jump if player is on the ground (on pixels)."""
        if self.collision_manager:
            if self.collision_manager.is_on_ground(self.rect):
                self.velocity_y = self.JUMP_STRENGTH
