from ultralytics import YOLO
import cv2
import numpy as np

def train():
    # 1. 사전학습 모델 불러오기
    model = YOLO("yolo11s.pt") 

    # 2. 학습
    model.train(
        data="datasets/rummikub/data.yaml",
        epochs=50,
        imgsz=640,
        batch=16,
    )


def get_yolo_result(frame):
    model = YOLO("../runs/detect/train/weights/best.pt")

    results = model(
        frame,
        imgsz=640,
        conf=0.5,
        verbose=False
    )[0]
    vis = frame.copy()
    
    # 결과 박스 그리기 (디버깅용)
    boxes = results.boxes
    for box in boxes:
        x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
        conf = float(box.conf[0])
        cls = int(box.cls[0])

        # 타일 박스
        cv2.rectangle(vis,
                      (int(x1), int(y1)),
                      (int(x2), int(y2)),
                      (255, 0, 0), 2)

        label = f"tile {conf:.2f}"
        cv2.putText(vis, label,
                    (int(x1), int(y1) - 5),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5, (255, 255, 255), 1, cv2.LINE_AA)

    return vis, results


def results_to_tiles(results):
    boxes = results.boxes

    tiles = []

    for box in boxes:
        x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
        tiles.append({
            "x1": x1,
            "y1": y1,
            "x2": x2,
            "y2": y2,
        })

    return tiles

