# ROAD ECHO 🚦
### The Road Remembers What Humans Forget

**AI-Powered Road Safety Analytics Using Computer Vision**

ROAD ECHO is an AI-assisted road safety monitoring and analytics prototype designed to identify potentially dangerous interactions between pedestrians and two-wheelers by analysing road video footage.

Instead of focusing only on accidents that have already happened, ROAD ECHO explores how recurring near-miss patterns can help identify potentially dangerous road locations before serious accidents occur.

---

## 🎯 Problem Statement

Many dangerous road interactions never result in actual accidents and therefore may not appear in conventional accident records.

Examples include:
- Pedestrians narrowly avoiding approaching vehicles.
- Two-wheelers making sudden evasive movements.
- Repeated risky interactions near pedestrian crossings.
- Sudden braking caused by unexpected road-user movements.

These incidents may indicate recurring road safety risks that deserve attention.

## 💡 Our Solution

ROAD ECHO uses computer vision and movement analysis to identify candidate near-miss interactions and maintain a historical record of these events.

The system aims to:
- Detect pedestrians and vehicles.
- Track their movements across video frames.
- Analyse proximity and relative movement.
- Identify potentially risky interactions.
- Store candidate events for further analysis.
- Support the identification of recurring risk patterns.

## ✨ Key Features

- **Object Detection:** Identifies pedestrians, motorcycles and other road users using YOLO.
- **Object Tracking:** Tracks detected objects using ByteTrack.
- **Interaction Analysis:** Analyses relative movement and image-space proximity.
- **Candidate Near-Miss Detection:** Flags potentially risky pedestrian–motorcycle interactions.
- **Event Logging:** Stores detected candidate events in CSV format.
- **Video Annotation:** Generates an output video showing detected objects and candidate interactions.
- **Privacy Awareness:** Does not perform face recognition or number-plate recognition.

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| YOLO | Object detection |
| ByteTrack | Object tracking |
| OpenCV | Video processing |
| NumPy | Numerical calculations |
| Pandas | Data analysis |
| CSV | Event storage |

## 🏗️ System Workflow

1. Input road video.
2. Detect pedestrians and motorcycles.
3. Track detected objects across frames.
4. Calculate relative image-space distance and movement.
5. Flag candidate interactions based on experimental thresholds.
6. Save event information.
7. Generate annotated video for review.

## 📂 Project Structure

```text
road-echo/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── road_echo/
│   ├── __init__.py
│   └── analyzer.py
│
├── sample_data/
│
└── outputs/
```

## 🚀 Installation and Setup

**Prerequisites**
- Python 3.10 or 3.11
- Git
- Road video in MP4, AVI or MOV format

**Step 1: Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/road-echo.git
```

**Step 2: Open the project**

```bash
cd road-echo
```

**Step 3: Create a virtual environment**

```bash
python -m venv .venv
```

**Step 4: Activate the environment**

Windows:

```bash
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

**Step 5: Install dependencies**

```bash
pip install -r requirements.txt
```

## ▶️ Run the Project

Place an authorised road video on your system and execute:

```bash
python main.py --source path/to/road_video.mp4
```

Optional configuration:

```bash
python main.py --source road_video.mp4 --proximity 90 --min-closing-speed 1.5
```

The first execution may download the YOLO model weights automatically.

## 📊 Output

The system generates:

- `annotated_video.mp4` – Video containing object detection, tracking and candidate interaction annotations.
- `candidate_events.csv` – Recorded candidate interactions with timestamps, tracking IDs and experimental image-space measurements.

All generated files are saved in the `outputs/` directory.

## 🔬 Innovation

### Near-Miss Memory Engine

ROAD ECHO proposes a Near-Miss Memory Engine that stores candidate risky interactions and analyses repeated patterns over time.

### Risk Pattern Fingerprint

The proposed Risk Pattern Fingerprint aims to identify common characteristics across repeated events, helping highlight road locations that may require further safety investigation.

These are the project's intended innovation directions; complete historical pattern analysis and validated risk prediction remain future development goals.

## 🌍 Expected Impact

- Supports proactive road safety analysis.
- Helps identify recurring risky interactions.
- Provides additional information for road safety investigations.
- Encourages preventive infrastructure improvements.
- Supports safer environments for pedestrians and two-wheeler riders.

## ⚠️ Limitations

This is an experimental proof-of-concept, not a certified road-safety system.

- Image-space distances are not real-world distances.
- Proximity does not automatically indicate a near-miss.
- Camera angle, lighting, occlusion and video quality affect performance.
- Candidate events require manual verification.
- No validated crash prediction or accident reduction is claimed.

## 🔮 Future Enhancements

- Historical risk-pattern dashboard.
- Real-world distance estimation using camera calibration.
- Improved trajectory prediction.
- Real-time CCTV integration.
- Location-based risk visualisation.
- Validation using labelled road-safety datasets.

## 🔐 Privacy and Responsible Use

Use only publicly available, licensed or authorised road footage. Avoid publishing identifiable CCTV recordings, personal information or sensitive video data. Any real-world deployment requires appropriate permissions and privacy safeguards.

## 👨‍💻 Project Information

**Project:** ROAD ECHO  
**Hackathon:** Road Safety Innovation Challenge and Hackathon 2027  
**Organiser:** Centre of Excellence for Road Safety (CoERS), IIT Madras  
**Theme:** Protecting Two-Wheeler Riders and Pedestrians  
**Category:** Artificial Intelligence | Computer Vision | Software Development

---

### ROAD ECHO
**The Road Remembers What Humans Forget.** 🚦
