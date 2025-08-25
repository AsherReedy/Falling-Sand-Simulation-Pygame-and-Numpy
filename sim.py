import numpy as np
import pygame

"""
----RULES----
cells with state "1" have to fall down if there are cells with state "0" below it

"""
FPS = 60
BLACK = (0,0,0)
WHITE = (255,255,255)
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
cell_w = 10
cols = int(SCREEN_WIDTH / cell_w)
rows = int(SCREEN_HEIGHT / cell_w)
screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))


def Make_2d_Array(rows, columns):
    arr = np.zeros((rows,columns))
    return arr

def setup():
    pygame.init()
    pygame.display.set_caption("Falling Sand")
    clock = pygame.time.Clock()
    game_grid = Make_2d_Array(rows,cols)

    # game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                # add on click
                mouse_x, mouse_y = event.pos
                game_grid[int(mouse_y/cell_w), int(mouse_x/cell_w)] = 1

            elif event.type == pygame.MOUSEMOTION:
                # check if left button is pressed while moving
                if pygame.mouse.get_pressed()[0]:  
                    mouse_x, mouse_y = event.pos
                    grid_x, grid_y = int(mouse_x / cell_w), int(mouse_y / cell_w)
                    if 0 <= grid_x < cols and 0 <= grid_y < rows:
                        game_grid[grid_y, grid_x] = 1

        game_grid = Update_Grid(game_grid)

        screen.fill(BLACK)
        Draw_Squares(game_grid)
        Draw_Grid()
        pygame.display.update()
        clock.tick(FPS)
        # The clock says "run this loop at most 60 times per second"

def Update_Grid(grid):
    for r in range(rows - 2, -1, -1):   # skip bottom row
        for c in range(cols):
            if grid[r, c] == 1:  
                if grid[r + 1, c] == 0:  # empty below
                    grid[r + 1, c] = 1
                    grid[r, c] = 0
    return grid

def Draw_Grid():
    for i in range(rows):
        pygame.draw.line(screen, (WHITE),(0,i*cell_w),(SCREEN_WIDTH,i*cell_w))
    for j in range(cols):
        pygame.draw.line(screen, (WHITE),(j*cell_w,0),(j*cell_w,SCREEN_WIDTH))

def Draw_Squares(arr):
    for r in range(rows):
            for c in range(cols):
                
                x = c * (cell_w)
                y = r * (cell_w)

                color = BLACK if arr[r,c] == 0 else WHITE
                pygame.draw.rect(screen, color, (x, y, cell_w, cell_w))

def main():
    setup()

if __name__ == "__main__":
    main()

