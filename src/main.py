import cv2
from capture import select_capture_area, capture, adjust_area
from yolo import get_yolo_result, results_to_tiles
from tile import Tile, area_to_tile

def single_frame_ai():
    area = select_capture_area() # get area from user input

    if area: # if valid input
        area = adjust_area(area)
        frame = capture(area)
    else: # invalid input
        print("Area Input Error")
        return
    
    # tile detection by YOLO
    vis, results = get_yolo_result(frame)
    cv2.imshow("Rummikub YOLO", vis)
    cv2.waitKey(0)

    # YOLO results to Tile objects
    tiles_area = results_to_tiles(results)
    tiles = area_to_tile(tiles_area, frame)

    for tile in tiles:
        tile.info()
        tile.show_img()
        cv2.waitKey(0)

    cv2.waitKey(0)


# program entry point
if __name__ == "__main__":
    single_frame_ai()


cv2.destroyAllWindows()








