# 🦅 ARGUS-X: DISASTER OPERATING SYSTEM
> Geospatial Risk Intelligence & Crisis Logistics Support Platform | NVIDIA AI Capstone

---

## 🖥️ SYSTEM OVERVIEW
**ARGUS-X** is an advanced, autonomous disaster response system designed to drastically reduce decision-latency in emergency scenarios. By bridging real-time computer vision (YOLO) with an agentic-based local architecture, the platform processes live video feeds, evaluates environmental hazards, isolates survivor coordinates, and automatically compiles tactical rescue deployment plans.

---

## 🚀 CORE ARCHITECTURE
The system operates on a modular agentic framework designed to split complex disaster tasks into specialized components:

*   **The Observer (Vision-Telemetry Agent):** Processes real-time visual feeds via YOLOv8, tracking human lifesigns, ground vehicles, and amphibious watercraft.
*   **The Strategist (Rescue Logistics Agent):** Calculates flood inundation percentages and threat severity matrix quotients to output structured emergency extraction plans.
*   **The Synthesizer (Report & Documentation Agent):** Manages historical event log run arrays and compiles data structures into clean CSV logs and formatted PDF mission briefs.
*   **The Supervisor (Orchestration Agent):** Monitors hardware health limits, handling performance exceptions and runtime data handoffs[cite: 1, 2].

---

## ⚡ HARDWARE-AWARE PERFORMANCE
Designed specifically for high-performance edge hardware:
*   **GPU Engine:** NVIDIA GeForce RTX 3050 (CUDA Accelerated)[cite: 1, 2].
*   **VRAM Allocation:** Maintained under a strict 3.0GB safety ceiling via dynamic frame-skipping[cite: 1, 2].
*   **Throughput Optimizer:** Automatically balances frame processing rates to sustain high real-time responsiveness[cite: 1, 2].

---

## 🛠️ REPOSITORY STRUCTURE
```text
ARGUSAI/
│
├── ai_models/          # Local model weights (YOLOv8 variant files)[cite: 1, 2]
├── assets/             # System media assets and UI graphics[cite: 1, 2]
├── backend/            # Core processing modules[cite: 1, 2]
│   ├── analyzer.py     # Telemetry and hazard calculation logic[cite: 1, 2]
│   ├── detector.py     # YOLO computer vision pipeline[cite: 1, 2]
│   └── report.py       # Threat assessment and brief generation[cite: 1, 2]
├── docs/               # Technical documentation and reports[cite: 1, 2]
├── frontend/           # UI layout configuration files[cite: 1, 2]
├── outputs/            # Temporary operational storage and export logs[cite: 1, 2]
├── app.py              # Main Streamlit orchestration dashboard[cite: 1, 2]
└── requirements.txt    # Project dependencies list[cite: 1, 2]