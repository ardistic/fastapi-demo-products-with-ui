# FastAPI Products Demo with UI

A full-stack FastAPI application with PostgreSQL database and React frontend for managing a product catalog.

## Features

- **Backend**: FastAPI REST API with SQLAlchemy ORM
- **Database**: PostgreSQL with Pydantic models for validation
- **Frontend**: React-based UI for viewing and managing products
- **CORS**: Configured for local development
- **Type Safety**: Full type hints with Pydantic models

## Project Structure

```
.
├── backend/               # Backend files (if separate)
├── frontend/              # React frontend
│   ├── src/
│   ├── public/
│   └── package.json
├── main.py               # FastAPI application
├── models.py             # Pydantic models
├── database_models.py    # SQLAlchemy models
├── database.py           # Database connection config
├── requirements.txt      # Python dependencies
└── README.md
```

## Prerequisites

- Python 3.9+
- PostgreSQL running locally
- Node.js 14+ (for frontend)
- pip or poetry for dependency management

## Setup

### Backend Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/ardistic/fastapi-demo-products-with-ui.git
   cd fastapi-demo-products-with-ui
   ```

2. **Create and activate virtual environment**:
   ```bash
   python3 -m venv myenv
   source myenv/bin/activate  # On Windows: myenv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure database** (in `database.py`):
   - Update the connection string if needed:
     ```python
     db_url = "postgresql://username:password@localhost:5432/telusko"
     ```
   - Ensure PostgreSQL is running and the `telusko` database exists

5. **Run the FastAPI server**:
   ```bash
   uvicorn main:app --reload
   ```
   - API available at `http://localhost:8000`
   - Interactive docs at `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start development server**:
   ```bash
   npm start
   ```
   - Frontend available at `http://localhost:3000`

## API Endpoints

### Products

- `GET /products` - Get all products
- `GET /products/{id}` - Get product by ID
- `POST /products` - Create a new product
- `PUT /products?id={id}` - Update a product
- `DELETE /products?id={id}` - Delete a product

### Home

- `GET /` - Welcome message

## Product Model

```python
{
  "id": int,
  "name": str,
  "description": str,
  "price": float,
  "quantity": int
}
```

## Sample Data

The application comes with 5 sample products:
1. Phone (id: 1) - $2.00
2. TV (id: 7) - $9.80
3. Laptop (id: 10) - $499.99
4. Headphones (id: 11) - $199.99
5. Smartwatch (id: 12) - $149.99

## Database Sync

If the in-memory product list doesn't match the database:

1. The `init_db()` function auto-syncs on startup
2. For manual verification, check pgAdmin or use:
   ```sql
   SELECT * FROM product ORDER BY id;
   ```

## CORS Configuration

Currently configured to allow requests from `http://localhost:3000` for frontend development. Update `main.py` for production:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["your-domain.com"],
    allow_methods=["*"],
    allow_credentials=True,
    allow_headers=["*"],
)
```

## Development

### Run Tests
```bash
pytest
```

### Format Code
```bash
black .
```

### Lint
```bash
flake8 .
```

## Troubleshooting

### Database Connection Error
- Ensure PostgreSQL is running
- Check credentials in `database.py`
- Verify database `telusko` exists

### Products Not Syncing
- Check `init_db()` in `main.py`
- Ensure database is accessible
- Check database logs in pgAdmin

### CORS Errors
- Verify frontend URL matches `allow_origins` in `main.py`
- Clear browser cache and restart servers

## Technologies Used

- **FastAPI** - Modern web framework
- **SQLAlchemy** - ORM for database
- **Pydantic** - Data validation
- **PostgreSQL** - Database
- **React** - Frontend framework
- **Uvicorn** - ASGI server

## License

This project is open source and available under the MIT License.

## Author

ardistic - https://github.com/ardistic
