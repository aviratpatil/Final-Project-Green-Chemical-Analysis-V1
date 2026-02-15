from sqlalchemy.orm import Session
from .models import Ingredient
import difflib

def find_best_match(raw_name: str, db: Session, category: str = "shampoo"):
    """
    Finds the best matching ingredient in the database using fuzzy search.
    Returns the Ingredient object or None if no close match is found.
    """
    # Normalize input
    cleaned_name = raw_name.strip().lower()
    
    # 1. Exact match attempt
    # Filter by category (or 'both' if we assume shared ingredients)
    query = db.query(Ingredient).filter(
        Ingredient.name.ilike(cleaned_name),
        Ingredient.category.in_([category, "both"])
    )
    exact = query.first()
    
    if exact:
        return exact

    # 2. Fuzzy match
    # Fetch all names in this category
    all_ingredients = db.query(Ingredient).filter(
        Ingredient.category.in_([category, "both"])
    ).all()
    
    # Create a map of lower_name -> ingredient
    name_map = {ing.name.lower(): ing for ing in all_ingredients}
    
    matches = difflib.get_close_matches(cleaned_name, name_map.keys(), n=1, cutoff=0.7)
    
    if matches:
        return name_map[matches[0]]
        
    return None
