# 🦅 ARGUS-X DISASTER OPERATING SYSTEM
### Geospatial Risk Intelligence & Crisis Logistics Support Platform | NVIDIA AI Capstone

---

## 📋 Table of Contents
1. [About the Project](#-about-the-project)
2. [System Interface & UI Architecture](#-system-interface--ui-architecture)
3. [Core Technical Features](#-core-technical-features)
4. [Hardware & System Telemetry](#-hardware--system-telemetry)
5. [Tech Stack & Dependencies](#-tech-stack--dependencies)
6. [Project File Structure](#-project-file-structure)
7. [Installation & Local Setup](#-installation--local-setup)
8. [Author & License](#-author--license)

---

## 🎯 About the Project
**ARGUS-X** is an advanced, production-grade Disaster Operating System and Geospatial Intelligence platform engineered to revolutionize crisis logistics, emergency response coordination, and visual tactical streaming analysis. Powered by **NVIDIA AI hardware acceleration**, the platform provides emergency responders and command centers with real-time threat evaluation, automated computer vision object tracking, dynamic flood inundation severity metrics, and AI-driven socio-rescue deployment planning.

---

## 🖼️ System Interface & UI Architecture

### 1. Mission Control & Command Interface
The central mission control interface provides real-time hardware telemetry status (NVIDIA GeForce RTX 3050 CUDA layer integration), Ollama model configurations, and direct access to the **ARGUS AI Socio-Rescue Command & Dispatch Chatbot**.
![Dashboard Overview](assets/Dashboard-overview.png)

### 2. NVIDIA Expert Compute Detections
Leveraging high-speed neural network inference (`yolov8n.pt` / `yolov8m.pt`), the system processes ingested geospatial feed data to isolate, track, and classify critical assets such as human survivors, ground vehicles, amphibious vessels, and structural hazards in real time.
![NVIDIA Detections](assets/nvidia-detections.png)

### 3. Hazard Index Matrix & Hardware Telemetry
The analytics suite monitors deep hardware performance metrics, tracking inference latency, frame rates (FPS), VRAM safety ceilings, and calculating dynamic threat matrix quotients and flood inundation percentages.
![Hardware Telemetry](assets/hardware-telemetry.png)

### 4. Strategic Mission Briefing & Run Logs
Archival system run logs record historical telemetry sessions with threat classification levels, enabling commanders to export structured CSV telemetry or compile automated PDF mission briefings and rescue plans.
![Mission Brief Logs](assets/mission-brief-logs.png)

---

## ⚡ Core Technical Features
* **Geospatial Feed Data Ingestion:** Securely process high-resolution visual tactical streaming assets (Images/Videos up to 200MB) across multiple formats (JPG, PNG, WEBP, MP4, MOV, AVI).
* **NVIDIA Edge AI Compute:** Embedded Ultralytics YOLOv8 architecture optimized for rapid object detection, localization, and confidence filtering.
* **Dynamic Hazard Matrix Analytics:** Automated assessment of flood coverage percentages and calculated threat severity matrix quotients.
* **ARGUS AI Command Bot:** Integrated LLM assistant (`llama3` via Ollama) capable of answering disaster preparedness inquiries and generating automated rescue deployment blueprints.
* **Automated Telemetry & Compliance Logging:** Real-time data logging tracking frame throughput, inference latency trajectories, and system VRAM utilization curves.

---

## ⚙️ Hardware & System Telemetry
* **GPU Core:** NVIDIA GeForce RTX 3050
* **Execution Target:** CUDA Layer Enabled
* **Operational Status:** Fully Operational
* **Inference Engine:** Optimized for real-time bounding box rendering and performance threshold fault alerts.

---

## 🧰 Tech Stack & Dependencies
* **Core Language:** Python
* **Web Interface Framework:** Streamlit
* **Computer Vision & AI:** Ultralytics YOLOv8, OpenCV, PyTorch (CUDA)
* **Large Language Model Integration:** Ollama (`llama3`)
* **Data Handling & Reporting:** Pandas, NumPy, ReportLab / Custom PDF/CSV export routines

---

## 📁 Project File Structure
```text
ARGUSAI/
├── ai_models/              # Neural network weights and model configs
├── backend/                # Core processing logic
│   ├── analyzer.py         # Hazard and telemetry calculations
│   ├── detector.py         # YOLOv8 computer vision wrapper
│   └── report.py           # Mission brief and PDF/CSV compilers
├── docs/                   # Technical documentation and specifications
├── frontend/               # UI components and styling layers
├── app.py                  # Main Streamlit application entry point
├── README.md               # Project documentation
├── requirements.txt        # Python package dependencies
├── yolov8m.pt              # YOLOv8 Medium model weights
├── yolov8n.pt              # YOLOv8 Nano model weights
├── dashboard-overview.jpg  # Mission control UI preview
├── nvidia-detections.jpg   # YOLOv8 object detection preview
├── hardware-telemetry.jpg  # Hardware and metrics preview
└── mission-brief-logs.jpg  # Strategic logs and briefing preview
