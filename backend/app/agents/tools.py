# ... existing imports ...
from typing import List, Dict

# ... existing tools ...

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
