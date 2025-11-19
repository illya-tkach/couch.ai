from langchain_core.tools import tool
from typing import List, Dict

@tool
def calculate_1rm(weight: float, reps: int) -> float:
    """
    Calculate One Rep Max (1RM) using the Epley formula.
    
    Args:
        weight: Weight lifted in kg or lbs
        reps: Number of repetitions performed
    """
    if reps == 1:
        return weight
    return weight * (1 + (reps / 30))

@tool
def calculate_target_heart_rate(age: int, intensity: str = "moderate") -> str:
    """
    Calculate target heart rate zone based on age and intensity.
    
    Args:
        age: Age of the person
        intensity: "light", "moderate", or "vigorous"
    """
    max_hr = 220 - age
    
    zones = {
        "light": (0.57, 0.63),
        "moderate": (0.64, 0.76),
        "vigorous": (0.77, 0.95)
    }
    
    low_mult, high_mult = zones.get(intensity.lower(), zones["moderate"])
    low = int(max_hr * low_mult)
    high = int(max_hr * high_mult)
    
    return f"{low}-{high} bpm"

@tool
def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    """
    Calculate Body Mass Index (BMI).
    
    Args:
        weight_kg: Weight in kilograms
        height_cm: Height in centimeters
    """
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)

@tool
def search_food_database(query: str) -> str:
    """
    Search for food items and their nutritional info.
    Use this to find calorie and macro content.
    
    Args:
        query: Name of the food (e.g., "chicken breast", "apple")
    """
    # Mock database for MVP
    mock_db = {
        "chicken breast": "100g: 165 cal, 31g protein, 3.6g fat, 0g carbs",
        "rice": "100g: 130 cal, 2.7g protein, 0.3g fat, 28g carbs",
        "avocado": "100g: 160 cal, 2g protein, 15g fat, 9g carbs",
        "egg": "1 large: 70 cal, 6g protein, 5g fat, 0g carbs",
        "salmon": "100g: 208 cal, 20g protein, 13g fat, 0g carbs"
    }
    
    query = query.lower()
    results = []
    for food, info in mock_db.items():
        if query in food:
            results.append(f"{food.title()} - {info}")
            
    if not results:
        return f"No specific data found for '{query}', but assume standard values for this food group."
        
    return "\n".join(results)

@tool
def calculate_bmr(weight_kg: float, height_cm: float, age: int, gender: str) -> int:
    """
    Calculate Basal Metabolic Rate (BMR) using Mifflin-St Jeor equation.
    """
    # 10W + 6.25H - 5A + 5 (men) / -161 (women)
    base = (10 * weight_kg) + (6.25 * height_cm) - (5 * age)
    if gender.lower().startswith('m'):
        return int(base + 5)
    else:
        return int(base - 161)
