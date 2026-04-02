import pygame
import sys

# --- Configuration ---
SPRITESHEET_FILENAME = 'tank_spritesheet.jpg' # Make sure this matches your file name!
COLUMNS = 4
ROWS = 3
TOTAL_FRAMES = 12

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 10 # Frames per second (increase to make the tank move faster)

# --- Initialize Pygame ---
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tank Spritesheet Runner")
clock = pygame.time.Clock()

def load_frames(filename, cols, rows, total_frames):
    """Loads a spritesheet and slices it into individual frames."""
    try:
        # Load the image
        sheet = pygame.image.load(filename).convert_alpha()
    except pygame.error as e:
        print(f"Error: Cannot load image '{filename}'. Make sure it's in the same folder!")
        print(e)
        sys.exit()

    # Calculate the width and height of a single frame
    frame_width = sheet.get_width() // cols
    frame_height = sheet.get_height() // rows

    frames = []
    frame_count = 0

    # Loop through the grid and extract each frame
    for row in range(rows):
        for col in range(cols):
            if frame_count >= total_frames:
                break
            
            x = col * frame_width
            y = row * frame_height
            
            # Cut out the individual sprite
            rect = pygame.Rect(x, y, frame_width, frame_height)
            frame = sheet.subsurface(rect)
            frames.append(frame)
            frame_count += 1
            
    return frames

# --- Main Game Loop ---
def main():
    # Load our sliced frames
    frames = load_frames(SPRITESHEET_FILENAME, COLUMNS, ROWS, TOTAL_FRAMES)
    current_frame = 0

    running = True
    while running:
        # 1. Handle Events (like closing the window)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # 2. Update Logic
        # Loop back to 0 when we reach the end of the frames list
        current_frame = (current_frame + 1) % len(frames)

        # 3. Drawing
        screen.fill((30, 30, 30)) # Dark grey background
        
        # Get the current frame to draw
        image_to_draw = frames[current_frame]
        
        # Calculate X and Y to center the sprite on the screen
        x_pos = (SCREEN_WIDTH - image_to_draw.get_width()) // 2
        y_pos = (SCREEN_HEIGHT - image_to_draw.get_height()) // 2
        
        # Draw the frame to the screen
        screen.blit(image_to_draw, (x_pos, y_pos))

        # Update the display and wait for the next frame
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
