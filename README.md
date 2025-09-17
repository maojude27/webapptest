# Quiz Game Backend

A Flask-based backend for Unity quiz games with Google Forms-style question management.

## Features

- **Admin Dashboard**: Google Forms-style interface for managing questions
- **Multiple Choice Questions**: Support for 4-option multiple choice questions
- **Progress Tracking**: Real-time progress tracking and score calculation
- **Unity Integration**: RESTful API endpoints for Unity game integration
- **Database Support**: SQLite for development, PostgreSQL for production
- **Deployment Ready**: Configured for Render deployment

## Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Visit `http://localhost:5000` to access the admin interface

## API Endpoints

### Unity Game Integration

- `POST /api/start_session` - Start a new game session
- `POST /api/submit_answer` - Submit an answer for a question
- `GET /api/get_session_progress/<session_id>` - Get session progress
- `GET /api/questions` - Get all questions

### Legacy Endpoints (for existing Unity integration)

- `POST /api/game_event` - Log game events
- `POST /api/game_answer` - Log game answers
- `POST /api/game_progress` - Log progress updates
- `POST /api/game_completion` - Log game completion

## Deployment on Render

1. Create a new Web Service on Render
2. Connect your GitHub repository
3. Set the following environment variables:
   - `DATABASE_URL` (automatically provided by Render PostgreSQL add-on)
4. Render will automatically use the `Procfile` and `requirements.txt`

## Question Management

The admin interface allows you to:
- Create new multiple choice questions
- Edit existing questions
- View question previews
- Track student performance
- View detailed results and statistics

## Database Schema

- **Question**: Stores question text, options, correct answer, category, and difficulty
- **GameSession**: Tracks student game sessions and overall progress
- **StudentAnswer**: Records individual question answers and correctness

## Unity Integration

The backend provides structured APIs that Unity can use to:
1. Fetch questions for the quiz
2. Submit answers and get immediate feedback
3. Track progress through the quiz
4. Receive final scores and completion status