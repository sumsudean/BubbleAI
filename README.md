# BubbleAI

A Flask-based backend service for BubbleAI - an AI-powered Q&A platform with user authentication and premium subscription management.

## Features

- **User Authentication**: Register, login, and JWT-based authentication
- **AI Responses**: Ask AI questions with tier-based response differentiation
- **Payment Processing**: DBS payment integration for Pro tier upgrades
- **Subscription Management**: Manage user tiers (Original, Pro)
- **Request Tracking**: Log all AI requests for analytics
- **CORS Support**: Cross-origin resource sharing enabled

## Tech Stack

- **Framework**: Flask
- **Database**: SQLAlchemy (SQLite by default, supports PostgreSQL)
- **Authentication**: Flask-JWT-Extended
- **Security**: Werkzeug password hashing
- **CORS**: Flask-CORS

## Installation

1. Clone the repository:
```bash
git clone https://github.com/sumsudean/BubbleAI.git
cd BubbleAI
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file from `.env.example`:
```bash
cp .env.example .env
```

5. Update `.env` with your configuration

6. Run the application:
```bash
python app.py
```

The server will start at `http://localhost:5000`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user info (requires JWT)

### AI
- `POST /api/ai/ask` - Ask AI a question (requires JWT)

### Payment
- `POST /api/payment/upgrade-to-pro` - Initiate Pro upgrade (requires JWT)
- `POST /api/payment/confirm/<payment_id>` - Confirm payment (requires JWT)

### Utility
- `GET /api/health` - Health check
- `GET /` - Welcome endpoint

## Database Models

### User
- Email (unique)
- Password hash
- Tier (original/pro)
- Subscription status
- Account creation date

### PaymentRecord
- User ID
- Amount and currency
- Payment method
- Status (pending/completed/failed)
- Transaction ID

### AIRequest
- User ID and tier
- Question and answer
- Response time
- Timestamp

## Environment Variables

- `DATABASE_URL` - Database connection string (default: sqlite:///bubble_ai.db)
- `SECRET_KEY` - Flask secret key for sessions
- `JWT_SECRET_KEY` - JWT signing secret
- `ADMIN_EMAIL` - Email for special admin access (gets free Pro)
- `FLASK_ENV` - Environment (development/production)

## Development

To enable debug mode and auto-reload:
```bash
export FLASK_ENV=development
python app.py
```

## Production

For production deployment:
1. Set `FLASK_ENV=production`
2. Use a production database (PostgreSQL recommended)
3. Use a production WSGI server (Gunicorn, uWSGI)
4. Set strong `SECRET_KEY` and `JWT_SECRET_KEY`
5. Use HTTPS

Example with Gunicorn:
```bash
gunicorn app:app
```

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
