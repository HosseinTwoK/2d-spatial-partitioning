import pygame
from pygame.constants import *
import tilemap
import grids

WIDTH = 800
HEIGHT = 608

class Game():
    def __init__(self):
        pygame.init()
        
        pygame.display.set_caption("Spatial Partitioning")
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        
        self.clock = pygame.time.Clock()
        self.tilemap = tilemap.TileMap()
        # TODO remove later
        self.showgrids = grids.ShowGrids()
        
        self.mouse_pos = (0,0)
        self.running = True
    
    def update(self):
        self.screen.fill(pygame.Color("black"))
        self.tilemap.draw_map(self.screen)
        # TODO guide (remove later)
        self.showgrids.update(self.screen)
        self.tilemap.tiles_around_cursor(self.screen, self.mouse_pos)
    
        pygame.display.update()
    

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == QUIT or (event.type == KEYDOWN and event.key==K_q):
                    self.running = not self.running
                if event.type == MOUSEMOTION:
                    self.mouse_pos = event.pos
                    # TODO PURPOSE: (TEST) remove later
                    mousex = self.mouse_pos[0]
                    mousey = self.mouse_pos[1]
                    grid_pos = ((mousex//16)*16, (mousey//16)*16)
                    print(f"px:{self.mouse_pos}\tgrid:{grid_pos}")
            
            self.update()
                    
        pygame.quit()
        



if __name__ == "__main__":
    demo = Game()
    demo.run()