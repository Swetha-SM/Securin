from app import app, db, Recipe
import json

def init_sample_data():
    """Initialize the database with sample recipe data"""
    with app.app_context():
        # Create tables
        db.create_all()
        
        # Check if data already exists
        if Recipe.query.first():
            print("Database already contains data. Skipping initialization.")
            return
        
        # Sample recipe data
        sample_recipes = [
            {
                "cuisine": "Southern Recipes",
                "title": "Sweet Potato Pie",
                "rating": 4.8,
                "prep_time": 15,
                "cook_time": 100,
                "total_time": 115,
                "description": "Shared from a Southern recipe, this homemade sweet potato pie is easy to make with boiled sweet potato. Try it, it may just be the best you've ever tasted!",
                "nutrients": {
                    "calories": "389 kcal",
                    "carbohydrateContent": "48 g",
                    "cholesterolContent": "78 mg",
                    "fatContent": "19 g",
                    "fiberContent": "3 g",
                    "proteinContent": "4 g",
                    "saturatedFatContent": "12 g",
                    "sodiumContent": "274 mg",
                    "sugarContent": "29 g"
                },
                "serves": "8 servings"
            },
            {
                "cuisine": "Italian",
                "title": "Classic Margherita Pizza",
                "rating": 4.7,
                "prep_time": 20,
                "cook_time": 15,
                "total_time": 35,
                "description": "A traditional Italian pizza with fresh mozzarella, tomatoes, and basil. Simple yet delicious!",
                "nutrients": {
                    "calories": "285 kcal",
                    "carbohydrateContent": "36 g",
                    "cholesterolContent": "25 mg",
                    "fatContent": "12 g",
                    "fiberContent": "2 g",
                    "proteinContent": "12 g",
                    "saturatedFatContent": "6 g",
                    "sodiumContent": "680 mg",
                    "sugarContent": "4 g"
                },
                "serves": "4 servings"
            },
            {
                "cuisine": "Mexican",
                "title": "Chicken Tacos",
                "rating": 4.6,
                "prep_time": 25,
                "cook_time": 15,
                "total_time": 40,
                "description": "Flavorful chicken tacos with fresh toppings and homemade salsa. Perfect for a quick dinner!",
                "nutrients": {
                    "calories": "320 kcal",
                    "carbohydrateContent": "28 g",
                    "cholesterolContent": "65 mg",
                    "fatContent": "14 g",
                    "fiberContent": "5 g",
                    "proteinContent": "24 g",
                    "saturatedFatContent": "4 g",
                    "sodiumContent": "520 mg",
                    "sugarContent": "3 g"
                },
                "serves": "6 servings"
            },
            {
                "cuisine": "Japanese",
                "title": "Chicken Teriyaki Bowl",
                "rating": 4.9,
                "prep_time": 15,
                "cook_time": 20,
                "total_time": 35,
                "description": "Tender chicken glazed with sweet and savory teriyaki sauce, served over steamed rice with vegetables.",
                "nutrients": {
                    "calories": "410 kcal",
                    "carbohydrateContent": "52 g",
                    "cholesterolContent": "85 mg",
                    "fatContent": "12 g",
                    "fiberContent": "4 g",
                    "proteinContent": "28 g",
                    "saturatedFatContent": "3 g",
                    "sodiumContent": "890 mg",
                    "sugarContent": "18 g"
                },
                "serves": "4 servings"
            },
            {
                "cuisine": "Indian",
                "title": "Butter Chicken",
                "rating": 4.8,
                "prep_time": 30,
                "cook_time": 45,
                "total_time": 75,
                "description": "Creamy and rich tomato-based curry with tender chicken pieces. A classic North Indian dish.",
                "nutrients": {
                    "calories": "450 kcal",
                    "carbohydrateContent": "18 g",
                    "cholesterolContent": "95 mg",
                    "fatContent": "32 g",
                    "fiberContent": "3 g",
                    "proteinContent": "28 g",
                    "saturatedFatContent": "18 g",
                    "sodiumContent": "780 mg",
                    "sugarContent": "8 g"
                },
                "serves": "6 servings"
            },
            {
                "cuisine": "Thai",
                "title": "Pad Thai",
                "rating": 4.5,
                "prep_time": 20,
                "cook_time": 15,
                "total_time": 35,
                "description": "Classic Thai stir-fried rice noodles with shrimp, tofu, peanuts, and tangy tamarind sauce.",
                "nutrients": {
                    "calories": "380 kcal",
                    "carbohydrateContent": "58 g",
                    "cholesterolContent": "125 mg",
                    "fatContent": "11 g",
                    "fiberContent": "3 g",
                    "proteinContent": "16 g",
                    "saturatedFatContent": "3 g",
                    "sodiumContent": "1120 mg",
                    "sugarContent": "12 g"
                },
                "serves": "4 servings"
            },
            {
                "cuisine": "Mediterranean",
                "title": "Greek Salad",
                "rating": 4.4,
                "prep_time": 15,
                "cook_time": 0,
                "total_time": 15,
                "description": "Fresh and healthy salad with cucumbers, tomatoes, olives, feta cheese, and olive oil dressing.",
                "nutrients": {
                    "calories": "185 kcal",
                    "carbohydrateContent": "8 g",
                    "cholesterolContent": "25 mg",
                    "fatContent": "15 g",
                    "fiberContent": "3 g",
                    "proteinContent": "6 g",
                    "saturatedFatContent": "6 g",
                    "sodiumContent": "420 mg",
                    "sugarContent": "6 g"
                },
                "serves": "4 servings"
            },
            {
                "cuisine": "French",
                "title": "Coq au Vin",
                "rating": 4.7,
                "prep_time": 25,
                "cook_time": 90,
                "total_time": 115,
                "description": "Traditional French dish of chicken braised in red wine with mushrooms, onions, and herbs.",
                "nutrients": {
                    "calories": "420 kcal",
                    "carbohydrateContent": "12 g",
                    "cholesterolContent": "105 mg",
                    "fatContent": "28 g",
                    "fiberContent": "2 g",
                    "proteinContent": "32 g",
                    "saturatedFatContent": "12 g",
                    "sodiumContent": "580 mg",
                    "sugarContent": "4 g"
                },
                "serves": "6 servings"
            },
            {
                "cuisine": "Chinese",
                "title": "Kung Pao Chicken",
                "rating": 4.6,
                "prep_time": 20,
                "cook_time": 15,
                "total_time": 35,
                "description": "Spicy Sichuan dish with chicken, peanuts, and vegetables in a savory sauce.",
                "nutrients": {
                    "calories": "340 kcal",
                    "carbohydrateContent": "22 g",
                    "cholesterolContent": "75 mg",
                    "fatContent": "18 g",
                    "fiberContent": "3 g",
                    "proteinContent": "26 g",
                    "saturatedFatContent": "3 g",
                    "sodiumContent": "980 mg",
                    "sugarContent": "8 g"
                },
                "serves": "4 servings"
            },
            {
                "cuisine": "American",
                "title": "Classic Cheeseburger",
                "rating": 4.5,
                "prep_time": 15,
                "cook_time": 20,
                "total_time": 35,
                "description": "Juicy beef patty with cheese, lettuce, tomato, and pickles on a toasted bun.",
                "nutrients": {
                    "calories": "540 kcal",
                    "carbohydrateContent": "35 g",
                    "cholesterolContent": "95 mg",
                    "fatContent": "32 g",
                    "fiberContent": "2 g",
                    "proteinContent": "28 g",
                    "saturatedFatContent": "15 g",
                    "sodiumContent": "980 mg",
                    "sugarContent": "8 g"
                },
                "serves": "4 servings"
            },
            {
                "cuisine": "Southern Recipes",
                "title": "Fried Chicken",
                "rating": 4.7,
                "prep_time": 30,
                "cook_time": 25,
                "total_time": 55,
                "description": "Crispy and juicy Southern-style fried chicken with a secret blend of spices.",
                "nutrients": {
                    "calories": "485 kcal",
                    "carbohydrateContent": "28 g",
                    "cholesterolContent": "115 mg",
                    "fatContent": "32 g",
                    "fiberContent": "2 g",
                    "proteinContent": "26 g",
                    "saturatedFatContent": "8 g",
                    "sodiumContent": "890 mg",
                    "sugarContent": "2 g"
                },
                "serves": "6 servings"
            },
            {
                "cuisine": "Italian",
                "title": "Spaghetti Carbonara",
                "rating": 4.8,
                "prep_time": 10,
                "cook_time": 20,
                "total_time": 30,
                "description": "Creamy pasta dish with eggs, cheese, and pancetta. A Roman classic!",
                "nutrients": {
                    "calories": "440 kcal",
                    "carbohydrateContent": "48 g",
                    "cholesterolContent": "125 mg",
                    "fatContent": "22 g",
                    "fiberContent": "2 g",
                    "proteinContent": "18 g",
                    "saturatedFatContent": "10 g",
                    "sodiumContent": "680 mg",
                    "sugarContent": "3 g"
                },
                "serves": "4 servings"
            }
        ]
        
        # Add recipes to database
        for recipe_data in sample_recipes:
            recipe = Recipe(**recipe_data)
            db.session.add(recipe)
        
        db.session.commit()
        print(f"Successfully added {len(sample_recipes)} recipes to the database!")

if __name__ == "__main__":
    init_sample_data()
