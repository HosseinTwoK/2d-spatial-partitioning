from pygame.draw import line
from pygame.surface import Surface
from pygame.color import Color

WIDTH = 800
HEIGHT = 608
TILE_SIZE = 16

class ShowGrids():
    def __init__(self):
        self.top_points = [(x,0) for x in range(0,WIDTH, TILE_SIZE)]
        self.left_points = [(0,y) for y in range(0, HEIGHT, TILE_SIZE)]
    
    def update(self, screen:Surface):
        for point in self.top_points:
            line(screen, Color("cyan"), point, (point[0],HEIGHT), 1)
        for point in self.left_points:
            line(screen, Color("cyan"), point, (WIDTH,point[1]), 1)
        
        