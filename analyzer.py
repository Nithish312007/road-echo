from collections import defaultdict, deque
import math
import cv2
import numpy as np
from ultralytics import YOLO

class RoadEchoAnalyzer:
    PERSON, MOTORCYCLE = 0, 3

    def __init__(self, model_name="yolov8n.pt", proximity_px=90.0,
                 min_closing_speed_px_per_frame=1.5):
        self.model = YOLO(model_name)
        self.proximity = float(proximity_px)
        self.min_closing = float(min_closing_speed_px_per_frame)
        self.history = defaultdict(lambda: deque(maxlen=5))
        self.last_alert = {}

    @staticmethod
    def bottom_center(box):
        x1, y1, x2, y2 = map(float, box)
        return ((x1 + x2) / 2, y2)

    def process_frame(self, frame, frame_no, fps):
        result = self.model.track(frame, persist=True, tracker="bytetrack.yaml",
                                  verbose=False, conf=0.35)[0]
        annotated = frame.copy()
        objects = {}
        if result.boxes is not None:
            xyxy = result.boxes.xyxy.cpu().numpy()
            classes = result.boxes.cls.cpu().numpy().astype(int)
            ids = result.boxes.id.cpu().numpy().astype(int) if result.boxes.id is not None else [-1] * len(xyxy)
            for box, cls, tid in zip(xyxy, classes, ids):
                if tid < 0:
                    continue
                point = self.bottom_center(box)
                self.history[tid].append((frame_no, point))
                objects[tid] = (cls, point, box)
                x1, y1, x2, y2 = map(int, box)
                label = f"{self.class_name(cls)} ID:{tid}"
                cv2.rectangle(annotated, (x1,y1), (x2,y2), (40,180,90), 2)
                cv2.putText(annotated, label, (x1,max(20,y1-7)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (40,180,90), 2)

        people = [(i,o) for i,o in objects.items() if o[0] == self.PERSON]
        bikes = [(i,o) for i,o in objects.items() if o[0] == self.MOTORCYCLE]
        events = []
        for pid, po in people:
            for mid, mo in bikes:
                dist = float(np.linalg.norm(np.array(po[1]) - np.array(mo[1])))
                closing = self.closing_speed(pid, mid)
                if dist <= self.proximity and closing >= self.min_closing:
                    pair = (pid, mid)
                    if frame_no - self.last_alert.get(pair, -99999) >= max(1, int(fps)):
                        self.last_alert[pair] = frame_no
                        events.append({
                            "frame": frame_no, "time_seconds": round(frame_no / fps, 3),
                            "pedestrian_track_id": pid, "motorcycle_track_id": mid,
                            "distance_px": round(dist, 2),
                            "closing_speed_px_per_frame": round(closing, 2),
                            "review_status": "REQUIRES_MANUAL_REVIEW"
                        })
                    cv2.line(annotated, tuple(map(int,po[1])), tuple(map(int,mo[1])), (0,0,255), 2)
                    cv2.putText(annotated, "CANDIDATE INTERACTION", (18,32),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)
        cv2.putText(annotated, "ROAD ECHO | prototype - manual review required",
                    (15, annotated.shape[0]-15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1)
        return annotated, events

    def closing_speed(self, a, b):
        ha, hb = self.history[a], self.history[b]
        if len(ha) < 2 or len(hb) < 2:
            return 0.0
        fa, pa = ha[-2]; fb, pb = ha[-1]
        ga, qa = hb[-2]; gb, qb = hb[-1]
        if fb != gb:
            return 0.0
        return max(0.0, math.dist(pa, qa) - math.dist(pb, qb))

    @staticmethod
    def class_name(c):
        return {0:"person", 1:"bicycle", 2:"car", 3:"motorcycle",
                5:"bus", 7:"truck"}.get(c, f"class_{c}")
