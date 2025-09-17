# Deployment Guide for Quiz Game Backend

## 📋 What We've Created

### Flask Backend Features:
- ✅ **Google Forms-style admin interface** for creating and managing questions
- ✅ **10 pre-loaded programming questions** with multiple choice options
- ✅ **Progress tracking system** that syncs with Unity
- ✅ **Question-by-question gameplay** with immediate feedback
- ✅ **Score calculation and results display**
- ✅ **Render deployment ready** configuration

### Unity Integration:
- ✅ **New QuizGameController script** for question-based gameplay
- ✅ **Backward compatibility** with existing GameMechanicDragButtons
- ✅ **Progress slider sync** with server
- ✅ **Real-time feedback** (Q1 correct, Q2 wrong, etc.)
- ✅ **Final results popup** after completing all questions

## 🚀 Deploy to Render

### Step 1: Prepare Your Repository
1. Upload the `Flask_Backend` folder to your GitHub repository
2. Make sure all files are committed:
   - `app.py`
   - `requirements.txt`
   - `Procfile`
   - `templates/` folder with all HTML files

### Step 2: Create Render Web Service
1. Go to [render.com](https://render.com) and sign up/login
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Name**: `quiz-game-backend` (or your preferred name)
   - **Region**: Choose closest to your users
   - **Branch**: `main` (or your branch)
   - **Root Directory**: `Flask_Backend` (if backend is in subfolder)
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`

### Step 3: Add Database (Optional but Recommended)
1. In Render dashboard, click "New +" → "PostgreSQL"
2. Create database with any name
3. Copy the database URL from the PostgreSQL dashboard
4. In your Web Service, go to "Environment" tab
5. Add environment variable:
   - **Key**: `DATABASE_URL`
   - **Value**: Your PostgreSQL URL

### Step 4: Deploy
1. Click "Create Web Service"
2. Wait for deployment (5-10 minutes)
3. Your app will be available at: `https://your-app-name.onrender.com`

## 🎮 Unity Setup

### Option 1: Use New Quiz System (Recommended)
1. Create an empty GameObject in your scene
2. Add the `QuizGameController` script to it
3. Configure the UI components:
   - Set `Flask URL` to your Render URL
   - Assign UI elements (question text, answer toggles, buttons, etc.)
   - Set `Student ID` for tracking

### Option 2: Update Existing System
1. In your existing `GameMechanicDragButtons` script:
   - Set `useNewQuizAPI = true`
   - Update `flaskURL` to your Render URL
   - Assign the `QuizGameController` reference

## 🔧 Configuration

### Update Unity Script URLs
Replace in your Unity scripts:
```csharp
public string flaskURL = "https://your-app-name.onrender.com";
```

### Local Development
For testing locally:
```csharp
public string flaskURL = "http://127.0.0.1:5000";
```

## 📊 Using the Admin Interface

### Access Admin Panel
Visit: `https://your-app-name.onrender.com`

### Features Available:
1. **Dashboard**: View all questions, game statistics
2. **Create Question**: Add new multiple choice questions
3. **Edit Questions**: Modify existing questions
4. **View Results**: See student performance and scores

### Sample Admin Tasks:
1. **Add Questions**: Click "Add New Question" → Fill form → Save
2. **Edit Questions**: Click edit icon on any question → Modify → Update
3. **View Stats**: Dashboard shows pass rates, average scores, completion rates

## 🎯 Game Flow

### How the Quiz Works:
1. **Start**: Unity calls `/api/start_session` → Gets session ID and questions
2. **Questions**: Display questions one by one with 4 options (A, B, C, D)
3. **Answers**: Submit each answer → Get immediate feedback (correct/wrong)
4. **Progress**: Progress bar updates with each question (25%, 50%, 75%, 100%)
5. **Results**: After all questions → Show final score and completion message

### API Endpoints Used:
- `POST /api/start_session` - Initialize quiz session
- `POST /api/submit_answer` - Submit individual answers
- `GET /api/get_session_progress/{id}` - Check progress
- Admin routes for question management

## 🐛 Troubleshooting

### Common Issues:

**1. "Failed to connect to server"**
- Check if Render URL is correct
- Ensure Render service is running
- Verify internet connection

**2. "No questions loaded"**
- Check if questions exist in admin panel
- Verify database connection
- Check browser console for errors

**3. Progress not syncing**
- Ensure `session_id` is being passed correctly
- Check Unity Debug.Log for API responses
- Verify progress calculation logic

### Testing Steps:
1. **Backend**: Visit your Render URL → Should see admin interface
2. **Questions**: Create a test question → Verify it appears
3. **Unity**: Set correct URL → Test connection → Check logs

## 📈 Monitoring

### Check Render Logs:
1. Go to Render dashboard
2. Click your service
3. Check "Logs" tab for errors

### Unity Debug Information:
- All API calls are logged to Unity Console
- Check for "Quiz Game" and "API" messages
- Response data is logged for debugging

## 🔄 Next Steps

1. **Deploy to Render** following the steps above
2. **Test admin interface** by creating questions
3. **Update Unity** with new Render URL
4. **Test gameplay** end-to-end
5. **Add more questions** as needed
6. **Monitor performance** through admin dashboard

Your quiz game backend is now ready for production! 🎉