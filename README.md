# Product API - Django REST Framework

A RESTful API for managing products, reviews, and favorites built with Django and Django REST Framework.

## Features

- **Product Management**: Browse and view product details with categories
- **Reviews System**: Authenticated users can review products with ratings and comments
- **Favorites**: Users can add/remove products from their favorites
- **API Documentation**: Interactive API documentation with Swagger UI and ReDoc
- **PostgreSQL Support**: Production-ready database configuration
- **Environment-based Configuration**: Secure configuration using environment variables

## Technology Stack

- **Django 5.2.8**: Web framework
- **Django REST Framework 3.16.1**: API development
- **drf-spectacular**: OpenAPI 3.0 schema generation and documentation
- **PostgreSQL**: Production database (SQLite for development)
- **python-decouple**: Environment variable management
- **Gunicorn**: WSGI HTTP server for production

## Models

### Product
- Category (ForeignKey)
- Name, Description
- Price, Discount Price
- Brand, Material, Length
- Image URL

### Review
- Product (ForeignKey)
- User (ForeignKey)
- Rating (1-5 stars)
- Comment
- Created timestamp

### Favorite
- Product (ForeignKey)
- User (ForeignKey)
- Created timestamp
- Unique constraint per user-product pair

## API Endpoints

| Endpoint | Method | Description | Authentication |
|----------|--------|-------------|----------------|
| `/api/products/` | GET | List all products | No |
| `/api/products/{id}/` | GET | Get product details | No |
| `/api/products/{id}/review/` | POST | Create a review | Required |
| `/api/products/{id}/favorite/` | POST | Toggle favorite status | Required |
| `/api/docs/` | GET | Swagger UI documentation | No |
| `/redoc/` | GET | ReDoc documentation | No |
| `/api/schema/` | GET | OpenAPI schema | No |

## Installation

### Prerequisites
- Python 3.8+
- PostgreSQL (for production)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/mohamedtalatOB/task.git
cd task
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Production Database (Optional)
DB_NAME=your_db_name
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=your_db_host
DB_PORT=5432
```

5. Run migrations:
```bash
python manage.py migrate
```

6. Create a superuser:
```bash
python manage.py createsuperuser
```

7. (Optional) Populate sample data:
```bash
python populate_products.py
```

8. Run the development server:
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`

## API Documentation

Access interactive API documentation:
- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/redoc/
- **OpenAPI Schema**: http://localhost:8000/api/schema/

## Usage Examples

### Get all products
```bash
curl http://localhost:8000/api/products/
```

### Get product details
```bash
curl http://localhost:8000/api/products/1/
```

### Create a review (requires authentication)
```bash
curl -X POST http://localhost:8000/api/products/1/review/ \
  -H "Authorization: Token YOUR_AUTH_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"rating": 5, "comment": "Great product!"}'
```

### Toggle favorite (requires authentication)
```bash
curl -X POST http://localhost:8000/api/products/1/favorite/ \
  -H "Authorization: Token YOUR_AUTH_TOKEN"
```

## Development

### Database
- **Development**: SQLite (`db.sqlite3`)
- **Production**: PostgreSQL (configured via environment variables)

### Running Tests
```bash
python manage.py test
```

## Deployment

The project includes configuration for deployment:
- `vercel.json`: Vercel deployment configuration
- `gunicorn`: Production WSGI server
- Environment-based settings for DEBUG and ALLOWED_HOSTS

## Project Structure

```
task/
├── product/              # Product app
│   ├── models.py        # Database models
│   ├── serializers.py   # DRF serializers
│   ├── views.py         # API views
│   └── urls.py          # App URLs
├── task/                # Project settings
│   ├── settings.py      # Django settings
│   └── urls.py          # Main URL configuration
├── manage.py
├── requirements.txt
├── populate_products.py # Sample data script
└── .env                 # Environment variables (create this)
```

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Contact

For questions or support, please open an issue on GitHub.
