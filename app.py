from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_migrate import Migrate
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///recipes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Recipe Model
class Recipe(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    cuisine = db.Column(db.String(100))
    title = db.Column(db.String(200), nullable=False)
    rating = db.Column(db.Float)
    prep_time = db.Column(db.Integer)
    cook_time = db.Column(db.Integer)
    total_time = db.Column(db.Integer)
    description = db.Column(db.Text)
    nutrients = db.Column(db.JSON)
    serves = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self, include_pagination=None):
        result = {
            'id': self.id,
            'cuisine': self.cuisine,
            'title': self.title,
            'rating': self.rating,
            'prep_time': self.prep_time,
            'cook_time': self.cook_time,
            'total_time': self.total_time,
            'description': self.description,
            'nutrients': self.nutrients,
            'serves': self.serves
        }
        
        # Add pagination info if provided
        if include_pagination:
            result['pagination'] = include_pagination
            
        return result

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/recipes', methods=['GET'])
def get_recipes():
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 10, type=int)
    
    # Validate limit
    if limit > 50:
        limit = 50
    
    # Special logic: if page=1, show all recipes, otherwise show 0 recipes
    if page == 1:
        # Show all recipes for page 1
        recipes = Recipe.query.order_by(Recipe.rating.desc().nulls_last()).all()
        pagination_info = {
            'page': 1,
            'limit': len(recipes),
            'total': len(recipes),
            'pages': 1,
            'has_next': False,
            'has_prev': False
        }
    else:
        # Show empty list for pages other than 1
        recipes = []
        pagination_info = {
            'page': page,
            'limit': limit,
            'total': 0,
            'pages': 0,
            'has_next': False,
            'has_prev': False
        }
    
    return jsonify({
        'data': [recipe.to_dict({
            'page': pagination_info['page'],
            'limit': pagination_info['limit'],
            'total': pagination_info['total']
        }) for recipe in recipes],
        'pagination': pagination_info
    })

@app.route('/api/recipes/search', methods=['GET'])
def search_recipes():
    query = Recipe.query
    
    # Filter by calories (from nutrients)
    calories = request.args.get('calories')
    if calories:
        if calories.startswith('>='):
            try:
                value = float(calories[2:])
                query = query.filter(db.cast(Recipe.nutrients['calories'], db.Float) >= value)
            except (ValueError, TypeError):
                pass
        elif calories.startswith('<='):
            try:
                value = float(calories[2:])
                query = query.filter(db.cast(Recipe.nutrients['calories'], db.Float) <= value)
            except (ValueError, TypeError):
                pass
        else:
            try:
                value = float(calories)
                query = query.filter(db.cast(Recipe.nutrients['calories'], db.Float) == value)
            except (ValueError, TypeError):
                pass
    
    # Filter by title (partial match)
    title = request.args.get('title')
    if title:
        query = query.filter(Recipe.title.ilike(f'%{title}%'))
    
    # Filter by cuisine
    cuisine = request.args.get('cuisine')
    if cuisine:
        query = query.filter(Recipe.cuisine.ilike(f'%{cuisine}%'))
    
    # Filter by total_time
    total_time = request.args.get('total_time')
    if total_time:
        if total_time.startswith('>='):
            try:
                value = int(total_time[2:])
                query = query.filter(Recipe.total_time >= value)
            except ValueError:
                pass
        elif total_time.startswith('<='):
            try:
                value = int(total_time[2:])
                query = query.filter(Recipe.total_time <= value)
            except ValueError:
                pass
        else:
            try:
                value = int(total_time)
                query = query.filter(Recipe.total_time == value)
            except ValueError:
                pass
    
    # Filter by rating
    rating = request.args.get('rating')
    if rating:
        if rating.startswith('>='):
            try:
                value = float(rating[2:])
                query = query.filter(Recipe.rating >= value)
            except ValueError:
                pass
        elif rating.startswith('<='):
            try:
                value = float(rating[2:])
                query = query.filter(Recipe.rating <= value)
            except ValueError:
                pass
        else:
            try:
                value = float(rating)
                query = query.filter(Recipe.rating == value)
            except ValueError:
                pass
    
    # Pagination parameters
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 10, type=int)
    
    # Validate limit
    if limit > 50:
        limit = 50
    
    # Execute query with pagination
    recipes = query.order_by(Recipe.rating.desc().nulls_last()).paginate(
        page=page, per_page=limit, error_out=False
    )
    
    return jsonify({
        'data': [recipe.to_dict({
            'page': page,
            'limit': limit,
            'total': recipes.total
        }) for recipe in recipes.items],
        'pagination': {
            'page': page,
            'limit': limit,
            'total': recipes.total,
            'pages': recipes.pages,
            'has_next': recipes.has_next,
            'has_prev': recipes.has_prev
        },
        'search_filters': {
            'calories': calories,
            'title': title,
            'cuisine': cuisine,
            'total_time': total_time,
            'rating': rating
        }
    })

@app.route('/api/recipes/<int:recipe_id>', methods=['GET'])
def get_recipe(recipe_id):
    recipe = Recipe.query.get_or_404(recipe_id)
    return jsonify(recipe.to_dict())

@app.route('/api/recipes', methods=['POST'])
def create_recipe():
    """Create a new recipe from JSON data"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or 'title' not in data:
            return jsonify({'error': 'Title is required'}), 400
        
        # Handle NaN values for numeric fields
        numeric_fields = ['rating', 'prep_time', 'cook_time', 'total_time']
        for field in numeric_fields:
            if field in data and (data[field] is None or data[field] == 'NaN' or str(data[field]).lower() == 'nan'):
                data[field] = None
            elif field in data and data[field] is not None:
                try:
                    data[field] = float(data[field]) if field == 'rating' else int(data[field])
                except (ValueError, TypeError):
                    data[field] = None
        
        # Create new recipe
        recipe = Recipe(
            cuisine=data.get('cuisine'),
            title=data['title'],
            rating=data.get('rating'),
            prep_time=data.get('prep_time'),
            cook_time=data.get('cook_time'),
            total_time=data.get('total_time'),
            description=data.get('description'),
            nutrients=data.get('nutrients'),
            serves=data.get('serves')
        )
        
        db.session.add(recipe)
        db.session.commit()
        
        return jsonify(recipe.to_dict()), 201
        
    except Exception as e:
        return jsonify({'error': f'Failed to create recipe: {str(e)}'}), 500

@app.route('/api/recipes/import', methods=['POST'])
def import_recipes():
    """Import multiple recipes from JSON file or array"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Handle both single recipe and array of recipes
        recipes_data = data if isinstance(data, list) else [data]
        
        imported_count = 0
        errors = []
        
        for i, recipe_data in enumerate(recipes_data):
            try:
                # Validate required fields
                if 'title' not in recipe_data:
                    errors.append(f"Recipe {i+1}: Title is required")
                    continue
                
                # Handle NaN values for numeric fields
                numeric_fields = ['rating', 'prep_time', 'cook_time', 'total_time']
                for field in numeric_fields:
                    if field in recipe_data and (recipe_data[field] is None or recipe_data[field] == 'NaN' or str(recipe_data[field]).lower() == 'nan'):
                        recipe_data[field] = None
                    elif field in recipe_data and recipe_data[field] is not None:
                        try:
                            recipe_data[field] = float(recipe_data[field]) if field == 'rating' else int(recipe_data[field])
                        except (ValueError, TypeError):
                            recipe_data[field] = None
                
                # Create new recipe
                recipe = Recipe(
                    cuisine=recipe_data.get('cuisine'),
                    title=recipe_data['title'],
                    rating=recipe_data.get('rating'),
                    prep_time=recipe_data.get('prep_time'),
                    cook_time=recipe_data.get('cook_time'),
                    total_time=recipe_data.get('total_time'),
                    description=recipe_data.get('description'),
                    nutrients=recipe_data.get('nutrients'),
                    serves=recipe_data.get('serves')
                )
                
                db.session.add(recipe)
                imported_count += 1
                
            except Exception as e:
                errors.append(f"Recipe {i+1}: {str(e)}")
        
        db.session.commit()
        
        return jsonify({
            'message': f'Successfully imported {imported_count} recipes',
            'imported_count': imported_count,
            'total_processed': len(recipes_data),
            'errors': errors if errors else None
        })
        
    except Exception as e:
        return jsonify({'error': f'Failed to import recipes: {str(e)}'}), 500

@app.route('/api/recipes/<int:recipe_id>', methods=['PUT'])
def update_recipe(recipe_id):
    """Update an existing recipe"""
    try:
        recipe = Recipe.query.get_or_404(recipe_id)
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Update fields
        if 'cuisine' in data:
            recipe.cuisine = data['cuisine']
        if 'title' in data:
            recipe.title = data['title']
        if 'rating' in data:
            recipe.rating = data['rating'] if data['rating'] != 'NaN' else None
        if 'prep_time' in data:
            recipe.prep_time = data['prep_time'] if data['prep_time'] != 'NaN' else None
        if 'cook_time' in data:
            recipe.cook_time = data['cook_time'] if data['cook_time'] != 'NaN' else None
        if 'total_time' in data:
            recipe.total_time = data['total_time'] if data['total_time'] != 'NaN' else None
        if 'description' in data:
            recipe.description = data['description']
        if 'nutrients' in data:
            recipe.nutrients = data['nutrients']
        if 'serves' in data:
            recipe.serves = data['serves']
        
        db.session.commit()
        
        return jsonify(recipe.to_dict())
        
    except Exception as e:
        return jsonify({'error': f'Failed to update recipe: {str(e)}'}), 500

@app.route('/api/recipes/<int:recipe_id>', methods=['DELETE'])
def delete_recipe(recipe_id):
    """Delete a recipe"""
    try:
        recipe = Recipe.query.get_or_404(recipe_id)
        db.session.delete(recipe)
        db.session.commit()
        
        return jsonify({'message': f'Recipe {recipe_id} deleted successfully'})
        
    except Exception as e:
        return jsonify({'error': f'Failed to delete recipe: {str(e)}'}), 500

@app.route('/api/recipes/export', methods=['GET'])
def export_recipes():
    """Export all recipes as JSON"""
    try:
        recipes = Recipe.query.all()
        recipes_data = [recipe.to_dict() for recipe in recipes]
        
        return jsonify({
            'recipes': recipes_data,
            'total_count': len(recipes_data),
            'export_timestamp': datetime.utcnow().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': f'Failed to export recipes: {str(e)}'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'timestamp': datetime.utcnow().isoformat()})

# Create database tables
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
