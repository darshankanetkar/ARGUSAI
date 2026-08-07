class ArgusReporter:
    """
    Strategic Intelligence and Tactical Reporting System for ARGUS-X.
    Translates raw numbers into operational threat matrices.
    """
    def __init__(self):
        pass

    def evaluate_threat_profile(self, telemetry: dict) -> dict:
        """
        Calculates tactical risk quotients based on asset density matrices.
        """
        people = telemetry.get("person", 0)
        vehicles = telemetry.get("vehicle", 0)
        boats = telemetry.get("boat", 0)
        buildings = telemetry.get("building", 0)
        
        base_score = (people * 1.5) + (vehicles * 1.2) + (boats * 4.0) + (buildings * 0.5)
        threat_score = min(int(base_score), 100)
        
        if threat_score < 15:
            level = "LOW SECURE"
            color = "#76B900"  # NVIDIA Green Accent
        elif threat_score < 45:
            level = "ELEVATED ALERT"
            color = "#FFCC00"
        elif threat_score < 75:
            level = "HIGH RISK"
            color = "#FF6600"
        else:
            level = "CRITICAL BREACH"
            color = "#FF3333"
            
        return {
            "score": threat_score,
            "level": level,
            "color": color
        }

    def calculate_environmental_hazard(self, telemetry: dict) -> float:
        """
        Analyzes scene features to calculate proxy flood coverage metrics.
        """
        people = telemetry.get("person", 0)
        vehicles = telemetry.get("vehicle", 0)
        boats = telemetry.get("boat", 0)

        if boats > 0 and vehicles == 0:
            return 84.5
        elif boats > 0:
            return 42.8
        elif people > 10 and vehicles == 0:
            return 65.2
        return 0.0

    def generate_mission_brief(self, telemetry: dict, threat_profile: dict, flood_pct: float) -> str:
        """
        Compiles structural data profiles into an operational tactical brief.
        """
        brief = (
            f"=== ARGUS-X DISASTER INTELLIGENCE BRIEF ===\n"
            f"SECURITY LEVEL      : {threat_profile['level']} ({threat_profile['score']}/100)\n"
            f"ENVIRONMENTAL RISK  : FLOOD COVERAGE AT {flood_pct}%\n\n"
            f"ASSET METRICS TALLY:\n"
            f" - HUMAN LIFESIGNS DETECTED   : {telemetry.get('person', 0)}\n"
            f" - MOTORIZED VEHICLES LOGGED  : {telemetry.get('vehicle', 0)}\n"
            f" - MARITIME VESSELS IDENTIFIED: {telemetry.get('boat', 0)}\n"
            f" - STRUCTURES SCANNED         : {telemetry.get('building', 0)}\n\n"
            f"COMMAND DIRECTIVE:\n"
        )
        
        if flood_pct > 50:
            brief += (
                "CRITICAL URBAN FLOOD CONTEXT ACTIVE.\n"
                "Deploying emergency amphibious assets. Tactical priority: Human life safety markers inside flooded quadrants."
            )
        elif flood_pct > 20:
            brief += (
                "MODERATE FLASH SURGE CONTEXT IDENTIFIED.\n"
                "Ground transportation routes compromised. Commencing localized civilian evacuation tracking protocols."
            )
        else:
            brief += "NOMINAL STANDING CONTEXT. Monitoring geospatial grid coordinates for emergent hazard anomalies."
            
        return brief