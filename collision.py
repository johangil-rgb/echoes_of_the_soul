"""Collision detection system for Echos of the Soul."""
import pygame


class CollisionManager:
    """Handles pixel-perfect collision detection with background."""

    def __init__(self, background_mask):
        """Initialize collision manager with background mask.
        
        Args:
            background_mask: pygame.mask object from background image.
        """
        self.mask = background_mask
        self.mask_width, self.mask_height = background_mask.get_size()

    def check_collision(self, rect, velocity_y):
        """Check collision and return corrected position and velocity.
        
        Args:
            rect: Player rect.
            velocity_y: Current vertical velocity.
            
        Returns:
            tuple: (corrected_rect, corrected_velocity_y, on_ground)
        """
        if not self.mask:
            return rect, velocity_y, False

        # Check multiple points on the player
        test_points = [
            int(rect.centerx),
            int(rect.left + rect.width * 0.25),
            int(rect.right - rect.width * 0.25)
        ]

        # Check if currently over visible pixels
        on_ground = self._is_on_image(rect, test_points)

        if on_ground:
            # Player is on image, stop falling
            return rect, 0, True
        else:
            # Player is not on image, find nearest pixel
            new_rect = self._find_landing_spot(rect, test_points)
            return new_rect, 0, True

    def _is_on_image(self, rect, test_points):
        """Check if player is standing on visible pixels.
        
        Args:
            rect: Player rect.
            test_points: List of x-coordinates to check.
            
        Returns:
            bool: True if on visible pixels.
        """
        for test_x in test_points:
            test_x = max(0, min(test_x, self.mask_width - 1))
            test_y = int(rect.bottom)

            if 0 <= test_y < self.mask_height and 0 <= test_x < self.mask_width:
                try:
                    if self.mask.get_at((test_x, test_y)):
                        return True
                except IndexError:
                    pass
        return False

    def _find_landing_spot(self, rect, test_points):
        """Find nearest visible pixel and position player on top of it.
        
        Args:
            rect: Player rect.
            test_points: List of x-coordinates to check.
            
        Returns:
            rect: Corrected player rect.
        """
        new_rect = rect.copy()
        min_distance = float('inf')
        best_y = None

        # Search for nearest pixel (first downward, then upward)
        for test_x in test_points:
            test_x = max(0, min(test_x, self.mask_width - 1))
            
            # Search downward
            for y in range(int(rect.bottom), self.mask_height):
                if 0 <= y < self.mask_height and 0 <= test_x < self.mask_width:
                    try:
                        if self.mask.get_at((test_x, y)):
                            distance = abs(y - int(rect.bottom))
                            if distance < min_distance:
                                min_distance = distance
                                best_y = y
                            break
                    except IndexError:
                        pass
            
            # Search upward if nothing found below
            if best_y is None:
                for y in range(int(rect.bottom), -1, -1):
                    if 0 <= y < self.mask_height and 0 <= test_x < self.mask_width:
                        try:
                            if self.mask.get_at((test_x, y)):
                                distance = abs(y - int(rect.bottom))
                                if distance < min_distance:
                                    min_distance = distance
                                    best_y = y
                                break
                        except IndexError:
                            pass

        # Position player on top of found pixel
        if best_y is not None:
            new_rect.bottom = best_y
        
        return new_rect

    def is_on_ground(self, rect):
        """Check if player is on ground.
        
        Args:
            rect: Player rect.
            
        Returns:
            bool: True if on visible pixels.
        """
        test_points = [
            int(rect.centerx),
            int(rect.left + rect.width * 0.25),
            int(rect.right - rect.width * 0.25)
        ]
        return self._is_on_image(rect, test_points)
