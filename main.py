import pygame
import sys
import random

pygame.init()

debug = False
infiniteLoop = False
paused = False

cellWidth = 10

# width, height = 2160, 1440
width, height = 2420, 1440
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("PYG")

clock = pygame.time.Clock()

black=(35, 37, 60)
white=(16,16,31)
red=(255,0,0)
green=(0,255,0)
blue=(0,0,255)
violet=(184,119,180)

gridCol = int(width/cellWidth)
gridRow = int(height/cellWidth)
grid = []
newGrid=[]

def drawGrid(screen):
    for x in range(0, width, cellWidth):
        pygame.draw.line(screen, white, (x, 0), (x, height))
    for y in range(0, height, cellWidth):
        pygame.draw.line(screen, white, (0, y), (width, y))

def fillGrid(_random = False):
    _grid = []
    for x in range(0, gridRow):
        row = []
        for y in range(0, gridCol):
            if(_random == False):
                row.append(0)
            else:
                row.append(random.randint(0,1))

        _grid.append(row)

    return _grid

# grid = fillGrid(False)
newGrid = fillGrid(False)

time = 0

while True:
    time += 1
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        # spacebar
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                paused=not paused
            if event.key == pygame.K_r:
                grid = fillGrid(True)
            if event.key == pygame.K_s:
                for row in grid:
                    print(str(row) + ",")
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                pos = pygame.mouse.get_pos()
                x = int(pos[0]/cellWidth)
                y = int(pos[1]/cellWidth)
                grid[y][x] = 1 if grid[y][x] == 0 else 0

    # Update game logic

    if(time%500 == 0 and infiniteLoop):
        grid = fillGrid(True)

    # Render graphics
    screen.fill(black)

    drawGrid(screen)

    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if(cell == 1):
                # pygame.draw.rect(screen, (x*6%255,y*6%255,200), (x * cellWidth, y * cellWidth, cellWidth, cellWidth))
                pygame.draw.rect(screen, violet, (x * cellWidth, y * cellWidth, cellWidth, cellWidth), border_radius=0)

            neighborPositions = [
                (x - 1, y - 1),
                (x, y - 1),
                (x + 1, y - 1),
                (x - 1, y),
                (x + 1, y),
                (x - 1, y + 1),
                (x, y + 1),
                (x + 1, y + 1),
            ]

            activeNeighbors = 0
            for neighbor in neighborPositions:
                if(neighbor[0] >= 0 and neighbor[1] >= 0 and neighbor[0] < gridCol and neighbor[1] < gridRow):
                    if(grid[neighbor[1]][neighbor[0]] == 1):
                        activeNeighbors += 1

                        if(debug):
                            pygame.draw.rect(screen, red, (neighbor[0] * cellWidth + (cellWidth/4), neighbor[1] * cellWidth + (cellWidth/4), cellWidth/2, cellWidth/2))
            
            if(activeNeighbors < 2):
                newGrid[y][x] = 0
            elif(activeNeighbors > 3):
                newGrid[y][x] = 0
            elif(activeNeighbors == 3):
                newGrid[y][x] = 1
            else:
                newGrid[y][x] = cell

            if(debug):
                font = pygame.font.SysFont("Arial", 12)
                text = font.render(f"{y} - {x}", True, green)
                screen.blit(text, (x * cellWidth + 6, y * cellWidth + 15))

    if(not paused):
        for y, row in enumerate(grid):
            for x, cell in enumerate(row):
                grid[y][x] = newGrid[y][x]
        
    pygame.display.flip()
    clock.tick(60)
