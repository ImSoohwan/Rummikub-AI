import cv2
import numpy as np
from typing import List
from img_func import crop_img_by_coord, scale_image


class Tile:
    number: int          # number of Tile (1~13 같은 값)
    color: str           # color of Tile (ex: "red", "blue", "black", "orange")
    x1: int               # top left x coordinate 
    y1: int               # top left y coordinate
    x2: int           # bottom right x coordinate
    y2: int          # bottom right y coordinate
    tile_img: np.ndarray             # tile image object (numpy array, OpenCV image etc)
    board_img: np.ndarray         # board image object (numpy array, OpenCV image etc)
    is_mine: bool        # whether the tile is on player's board area

    def __init__(self, x1, y1, x2, y2, tile_img, board_img):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.tile_img = tile_img
        self.board_img = board_img

        self.is_mine = self.is_mine()
        # self.color = self.classify_color()
        # self.number = self.classify_number()

    def info(self):
        print(f"Tile Info: x1={self.x1}, y1={self.y1}, x2={self.x2}, y2={self.y2}, is_mine={self.is_mine}")

    def get_width(self):
        return self.x2 - self.x1
    
    def get_height(self):
        return self.y2 - self.y1
    
    def show_img(self):
        cv2.imshow("detected_tile", self.tile_img)

    def is_mine(self):
        board_h, board_w = self.board_img.shape[:2]
        board_boundary = board_h * 0.8

        if self.y2 > board_boundary: return True
        else: return False
    
    def classify_color(self):
        return None
    def classify_number(self):
        return None







def area_to_tile(tiles_area, frame):
    '''
    generate Tile objects from detected tile areas

    :param tiles_area: List of dictionaries containing tile coordinates
    :param frame: numpy array, captured frame (BGR)
    '''
    tiles: List[Tile] = []
    for tile in tiles_area:
        x1, x2, y1, y2 = tile["x1"], tile["x2"], tile["y1"], tile["y2"]
        crop_img = crop_img_by_coord(frame, x1, y1, x2, y2)
        crop_img = scale_image(crop_img, 5)
        new_tile = Tile(
            x1 = x1,
            y1 = y2,
            x2 = x2,
            y2 = y2,
            tile_img = crop_img,
            board_img = frame
        )
        tiles.append(new_tile)
    return tiles