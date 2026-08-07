import torch
import cv2
import time
from ultralytics import YOLO

class ArgusDetector:
    """
    YOLOv8 Neural Network Inference Execution Layer for ARGUS-X.
    Handles optimized GPU scheduling via CUDA on NVIDIA systems with hardware telemetry tracking.
    """
    def __init__(self, model_variant="yolov8m.pt"):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = YOLO(model_variant)
        
    def process_frame(self, image_path, confidence_threshold=0.25):
        """
        Processes a static image input file through the model framework with performance telemetry.
        """
        start_time = time.time()
        results = self.model.predict(source=image_path, conf=confidence_threshold, device=self.device, verbose=False)
        latency = (time.time() - start_time) * 1000  # Convert to milliseconds
        
        annotated_img = results[0].plot() if len(results) > 0 else cv2.imread(image_path)
        return annotated_img, results, latency

    def process_video_frame(self, frame, confidence_threshold=0.25):
        """
        Processes a single raw video frame array with frame inference metrics and FPS calculation.
        """
        start_time = time.time()
        results = self.model.predict(source=frame, conf=confidence_threshold, device=self.device, verbose=False)
        end_time = time.time()
        
        latency = (end_time - start_time) * 1000  # Latency in ms
        fps = 1.0 / (end_time - start_time) if (end_time - start_time) > 0 else 0.0
        
        annotated_frame = results[0].plot() if len(results) > 0 else frame
        return annotated_frame, results, latency, fps