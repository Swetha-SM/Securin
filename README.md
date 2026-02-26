# Recipe API Dashboard

A modern Recipe API with a beautiful web interface for browsing and searching recipes. Built with Flask, SQLAlchemy, and Tailwind CSS.

## Features

### API Endpoints

- **GET /api/recipes** - Get all recipes with pagination and sorting by rating
  - Query Parameters:
    - `page` (default: 1) - Page number
    - `limit` (default: 10, max: 50) - Recipes per page

- **GET /api/recipes/search** - Search recipes with advanced filters
  - Query Parameters:
    - `title` - Partial match search in recipe title
    - `cuisine` - Filter by cuisine type
    - `rating` - Filter by rating (supports >=, <=, = operators)
    - `calories` - Filter by calories (supports >=, <=, = operators)
    - `total_time` - Filter by total time in minutes (supports >=, <=, = operators)

- **GET /api/recipes/<id>** - Get detailed information for a specific recipe

- **GET /api/health** - Health check endpoint

### Web Interface

- **Modern UI** built with Tailwind CSS
- **Recipe Cards** displaying key information
- **Advanced Search** with multiple filters
- **Pagination** for browsing through recipes
- **Modal Details** for viewing complete recipe information
- **Responsive Design** that works on all devices

## Database Schema

The `recipes` table includes the following fields:

- `id` (Primary Key)
- `cuisine` (VARCHAR)
- `title` (VARCHAR)
- `rating` (FLOAT)
- `prep_time` (INT)
- `cook_time` (INT)
- `total_time` (INT)
- `description` (TEXT)
- `nutrients` (JSON)
- `serves` (VARCHAR)
- `created_at` (DATETIME)

## Installation and Setup

1. **Clone or navigate to the project directory**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the database with sample data:**
   ```bash
   python init_data.py
   ```

4. **Run the application:**
   ```bash
   python app.py
   ```

5. **Open your browser and navigate to:**
   ```
   http://localhost:5000
   ```

## Usage Examples

### API Usage

**Get all recipes (first page, 10 items):**
```bash
curl "http://localhost:5000/api/recipes"
```

**Get recipes with pagination:**
```bash
curl "http://localhost:5000/api/recipes?page=2&limit=5"
```

**Search recipes:**
```bash
curl "http://localhost:5000/api/recipes/search?title=pie&rating=>=4.5&calories=<=400"
```

**Get specific recipe:**
```bash
curl "http://localhost:5000/api/recipes/1"
```

### Web Interface Usage

1. **Browse Recipes**: The main page displays recipes in a grid layout, sorted by rating
2. **Search**: Use the search form to filter recipes by title, cuisine, rating, calories, or cooking time
3. **View Details**: Click on any recipe card to see detailed information including nutritional facts
4. **Navigate**: Use pagination controls to browse through multiple pages of recipes

## Sample Data

The application comes pre-loaded with 12 sample recipes from various cuisines:
- Southern Recipes (Sweet Potato Pie, Fried Chicken)
- Italian (Margherita Pizza, Spaghetti Carbonara)
- Mexican (Chicken Tacos)
- Japanese (Chicken Teriyaki Bowl)
- Indian (Butter Chicken)
- Thai (Pad Thai)
- Mediterranean (Greek Salad)
- French (Coq au Vin)
- Chinese (Kung Pao Chicken)
- American (Classic Cheeseburger)

## Technologies Used

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Tailwind CSS
- **Icons**: Font Awesome
- **API**: RESTful design with JSON responses

## Development

### Adding New Recipes

You can add new recipes by:

1. **Using the API**: POST to `/api/recipes` (endpoint needs to be implemented)
2. **Direct Database**: Add records directly to the SQLite database
3. **Update init_data.py**: Modify the sample data and re-run the initialization script

### Customization

- **Styling**: Modify the HTML templates and Tailwind classes
- **API Logic**: Update the Flask routes in `app.py`
- **Database Schema**: Modify the SQLAlchemy models in `app.py`

## API Response Format

### Recipe Object
```json
{
  "id": 1,
  "cuisine": "Southern Recipes",
  "title": "Sweet Potato Pie",
  "rating": 4.8,
  "prep_time": 15,
  "cook_time": 100,
  "total_time": 115,
  "description": "Shared from a Southern recipe...",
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
}
```

### Paginated Response
```json
{
  "data": [...],
  "pagination": {
    "page": 1,
    "limit": 10,
    "total": 50,
    "pages": 5,
    "has_next": true,
    "has_prev": false
  }
}
```

## License

This project is open source and available under the MIT License.
