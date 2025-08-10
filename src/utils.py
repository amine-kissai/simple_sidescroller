import pygame

def slice_sheet(sheet: pygame.Surface, frame_w: int, frame_h: int, cols: int, rows: int):
    """
    Slice out exactly cols×rows frames of size (frame_w, frame_h)
    from the top‐left of the sheet.
    """
    frames = []
    for row in range(rows):
        for col in range(cols):
            x = col * frame_w
            y = row * frame_h
            rect = pygame.Rect(x, y, frame_w, frame_h)
            frames.append(sheet.subsurface(rect))
    return frames
