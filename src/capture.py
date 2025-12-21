import cv2
import numpy as np
from mss import mss
from ultralytics import YOLO
import tile as t

def adjust_area(area):
    '''
    adjust the capture area by keyboard input
    
    :param area: dict, capture area with keys: top, left, width, height
    :return: dict, adjusted area
    '''
    sct = mss()
    print("==========================[adjust window]==========================")
    print(f"current pos: {area}")
    print("[→↓←↑]: move [d]: width+ [a]: width- [w]: height+ [s]: height-")
    print("    - Adjust Window Pos and Press Enter")
    print("====================================================================\n")

    while True:
        k = cv2.waitKeyEx(1)
        if k == 13:
            break
        elif k == 2490368: #up
            area["top"] += 5
        elif k == 2621440: #down
            area["top"] -= 5
        elif k == 2424832: #left
            area["left"] +=5
        elif k == 2555904: #right
            area["left"] -=5
        elif k == ord('w'):
            area["height"] += 5
        elif k == ord('s'):
            area["height"] -= 5
        elif k == ord('a'):
            area["width"] -= 5
        elif k == ord('d'):
            area["width"] += 5
        
        if (area["width"] <= 0): area["width"] = 5
        if (area["height"] <= 0): area["height"] = 5

        screenshot =  np.array(sct.grab(area))
        cv2.imshow("Rummikub YOLO", screenshot)

    print(f"Final Area: {area}")
    return area

def select_capture_area():
    '''
    get capture area from user input
    :return: dict, capture area with keys: top, left, width, height
    '''
    print("\n\n")
    print("캡쳐하실 영역을 x y widht height 순서로 입력하세요.")
    area_input = list(map(int, input(">> ").split(" ")))

    try:
        if len(area_input) != 4: raise ValueError
        area = {
            "top": area_input[0],
            "left": area_input[1],
            "width": area_input[2],
            "height": area_input[3]
        }
    except :
        print("Wrong Area Input!")
        return -1

    return area

def capture(area):
    '''
    apply screen capture to the given area
    
    :param area: dict, capture area with keys: top, left, width, height
    :return: numpy array, captured frame (BGR)
    '''
    sct = mss()
    screenshot = sct.grab(area)
    frame = np.array(screenshot)  # BGRA
    if frame.shape[2] == 4:
        frame = frame[:, :, :3]   # BGR 3채널로 자르기
    
    return frame
