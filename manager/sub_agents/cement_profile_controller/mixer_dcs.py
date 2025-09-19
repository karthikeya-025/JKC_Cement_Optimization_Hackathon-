class CementPlantController:
    def __init__(self):
        # Default material ratios (can be percentages or real values)
        self.inputs = {
            "Limestone_Fe2O3": 0.5,
            "Bauxite_Al2O3": 0.2,
            "Bauxite_TiO2": 0.1,
            "Flyash_SiO2": 0.3,
            "Flyash_Al2O3": 0.25,
            "Flyash_Fe2O3": 0.2,
            "Flyash_LOI": 0.1,
            "Slag_CaO": 0.15,
            "Slag_MgO": 0.05,
            "Slag_SiO2": 0.2,
            "Slag_MnO": 0.01,
            "Slag_Fe2O3": 0.1,
            "Mill_Load_%": 70,
            "Separator_Speed_RPM": 1000,
            "Roller_Pressure_bar": 120,
            "Blaine_cm2g": 3200,
        }

        self.predefined_profiles = {
            "startup": {
                "Mill_Load_%": 50,
                "Separator_Speed_RPM": 900,
                "Roller_Pressure_bar": 100,
            },
            "high_performance": {
                "Mill_Load_%": 85,
                "Separator_Speed_RPM": 1100,
                "Roller_Pressure_bar": 150,
            },
            "eco_mode": {
                "Mill_Load_%": 60,
                "Separator_Speed_RPM": 950,
                "Roller_Pressure_bar": 110,
            }
        }
        
    def update_input(self, name, value):
        if name in self.inputs:
            self.inputs[name] = value
        else:
            print(f"[!] Invalid input name: {name}")

    def apply_profile(self, profile_name: str):
        profile = self.predefined_profiles.get(profile_name)
        if profile:
            for k, v in profile.items():
                self.update_input(k, v)
        else:
            return {'status': f"[!] Profile '{profile_name}' not found."}
        
        return {'status': f"✅ Applied profile '{profile_name}'", 'current_inputs': self.inputs}
    
    def display_inputs(self):
        for k, v in self.inputs.items():
            print(f"{k}: {v}")

controller = CementPlantController()



