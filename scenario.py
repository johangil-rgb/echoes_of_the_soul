"""Scenario management for Echos of the Soul."""
import pygame

from animations import load_asset


class Scenario:
    """Handles scenario/background rendering and collision."""

    def __init__(self, scale=1):
        """Initialize scenario with scaled background image.
        
        Args:
            scale: Scale factor for the background (default 1).
        """
        self.scale = scale
        self.background_path = load_asset(["GrassLand_Example.gif"])
        self.background = pygame.image.load(self.background_path)
        
        # Scale background
        self.width, self.height = self.background.get_size()
        self.scaled_width = int(self.width * scale)
        self.scaled_height = int(self.height * scale)
        self.background = pygame.transform.scale(self.background, (self.scaled_width, self.scaled_height))
        
        # Create mask for pixel-perfect collision
        self.mask = pygame.mask.from_surface(self.background)

    def get_size(self):
        """Return scaled scenario dimensions."""
        return (self.scaled_width, self.scaled_height)

    def get_mask(self):
        """Return collision mask."""
        return self.mask

    def draw(self, surface):
        """Draw scenario to surface."""
        surface.blit(self.background, (0, 0))
