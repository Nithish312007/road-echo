import argparse
import csv
from pathlib import Path
import cv2
from road_echo.analyzer import RoadEchoAnalyzer

def main():
    parser = argparse.ArgumentParser(description="ROAD ECHO candidate interaction analysis")
    parser.add_argument("--source", required=True, help="Authorised road video path")
    parser.add_argument("--model", default="yolov8n.pt")
    parser.add_argument("--proximity", type=float, default=90.0)
    parser.add_argument("--min-closing-speed", type=float, default=1.5)
    parser.add_argument("--output-dir", default="outputs")
    args = parser.parse_args()

    source = Path(args.source)
    if not source.exists():
        raise FileNotFoundError(f"Video not found: {source}")
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(str(source))
    if not cap.isOpened():
        raise RuntimeError("Cannot open input video.")
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    writer = cv2.VideoWriter(str(out / "annotated_video.mp4"),
                             cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height))
    if not writer.isOpened():
        cap.release()
        raise RuntimeError("Cannot create output video; check codec support.")

    analyzer = RoadEchoAnalyzer(args.model, args.proximity, args.min_closing_speed)
    events, frame_no = [], 0
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            annotated, found = analyzer.process_frame(frame, frame_no, fps)
            writer.write(annotated)
            events.extend(found)
            frame_no += 1
    finally:
        cap.release()
        writer.release()

    fields = ["frame", "time_seconds", "pedestrian_track_id", "motorcycle_track_id",
              "distance_px", "closing_speed_px_per_frame", "review_status"]
    with (out / "candidate_events.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(events)
    print(f"Processed {frame_no} frames. See {out}/")
    print("Manually review all candidate events; they are not confirmed near-misses.")

if __name__ == "__main__":
    main()
