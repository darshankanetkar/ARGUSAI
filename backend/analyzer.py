class ArgusAnalyzer:
    """
    Telemetry Aggregation and Parsing Layer for YOLO Inference Outputs.
    Maps object classes to target tactical categories.
    """
    def __init__(self):
        pass

    def compute_telemetry(self, raw_yolo_output) -> dict:
        """
        Parses raw YOLO results into a standardized tactical asset dictionary.
        Extends mappings to support advanced infrastructure markers (buildings).
        """
        telemetry = {
            "person": 0,
            "vehicle": 0,
            "boat": 0,
            "building": 0
        }
        
        if not raw_yolo_output or len(raw_yolo_output) == 0:
            return telemetry

        first_result = raw_yolo_output[0]
        
        if hasattr(first_result, 'boxes') and first_result.boxes is not None:
            box_classes = first_result.boxes.cls.cpu().numpy().astype(int)
            names_dict = first_result.names
            
            for class_id in box_classes:
                class_name = names_dict.get(class_id, "").lower()
                
                if class_name == "person":
                    telemetry["person"] += 1
                elif class_name in ["car", "truck", "bus", "motorcycle", "vehicle"]:
                    telemetry["vehicle"] += 1
                elif class_name in ["boat", "vessel"]:
                    telemetry["boat"] += 1
                elif class_name in ["house", "building", "structure"]:
                    telemetry["building"] += 1

        return telemetry