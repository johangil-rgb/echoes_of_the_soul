"""Animation utilities for loading and managing GIF frames."""
import os

import pygame
from PIL import Image, ImageSequence


def load_asset(path_parts):
    """Load asset path from project root."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, *path_parts)


def load_gif_frames(path):
    """Load all frames from a GIF file as pygame surfaces."""
    frames = []
    try:
        with Image.open(path) as img:
            for pil_frame in ImageSequence.Iterator(img):
                pil_frame = pil_frame.convert("RGBA")
                frame_data = pil_frame.tobytes()
                surface = pygame.image.fromstring(frame_data, pil_frame.size, "RGBA")
                frames.append(surface)
    except Exception as e:
        print(f"Error loading GIF {path}: {e}")
    return frames if frames else [pygame.Surface((1, 1))]
