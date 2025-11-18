from pygame.sprite import Sprite,Group
from pygame.surface import Surface
from pygame.color import Color
from pygame.draw import rect
from pygame.rect import Rect
from pygame.time import delay
from pygame.constants import *

WIDTH = 800
HEIGHT = 608
NEIGHBOUR_GRIDS = {
    (-1,-1), (0 ,-1), (1 ,-1),
    (-1, 0), (0 , 0), (1 , 0),
    (-1, 1), (0 , 1), (1 , 1)
}

class Tile(Sprite):
    platform = Surface((16,16),SRCALPHA)
    platform.fill(Color("white"))
    def __init__(self, x:int, y:int):
        super().__init__()
        # x , y in grid position
        self.image = Tile.platform
        self.rect = self.image.get_rect()
        self.rect.topleft = (x,y)
        
        
class TileMap():
    row_length = 50
    tile_size = 16
    def __init__(self):
        grids = list()
        for x in range(0,800,16):
            for y in range(0,608,16):
                grids.append((x,y))
        # 1900 grid points
        with open("grids.txt", "w") as f:
            counter = 0
            for x,y in grids:
                f.write(f"({x};{y}) ")
                counter += 1
                if counter == TileMap.row_length:
                    counter = 0
                    f.write("\n")
                
        
        self.map_data = {
            f"{i+10};{23}":{"type":"platform","pos":(i+10,23)} for i in range(20)
        }
        with open("platforms.txt", "w") as f:
            for key in self.map_data:
                f.write(f"{key}  ")
        
        self.group_map = Group()
        for key,info in self.map_data.items():
            if info["type"] == "platform":
                self.group_map.add(Tile(info["pos"][0]*TileMap.tile_size,info["pos"][1]*TileMap.tile_size))
        
        
    def draw_map(self, screen:Surface):
        self.group_map.draw(screen)
        
        
    def tiles_around_cursor(self, screen:Surface, mouse_position:tuple):
        mousex, mousey = mouse_position
        self.grid_pos = ((mousex//TileMap.tile_size)*TileMap.tile_size, (mousey//TileMap.tile_size)*TileMap.tile_size)
        
        neighbour_coords = []
        for neighbourX,neighbourY in NEIGHBOUR_GRIDS:
            x_topleft = self.grid_pos[0]+ TileMap.tile_size*neighbourX
            y_topleft = self.grid_pos[1]+ TileMap.tile_size*neighbourY
            neighbour_rect = Rect((x_topleft,y_topleft),(TileMap.tile_size, TileMap.tile_size))
            rect(screen, Color("red"), neighbour_rect, 1)
            neighbour_coords.append(f"{x_topleft//TileMap.tile_size};{y_topleft//TileMap.tile_size}")
            
        self.check_platform_collision(neighbour_coords)
        
        
    def check_platform_collision(self, neighbour_coords):
        for coord in neighbour_coords:
            if coord in self.map_data.keys():
                print("platform in sight...")
                
        
    