from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from datetime import datetime
import os
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Database configuration for Render (PostgreSQL) and local development (SQLite)
if os.environ.get('DATABASE_URL'):
    # Production - Render PostgreSQL
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL').replace('postgres://', 'postgresql://')
else:
    # Local development - SQLite
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///quiz_game.db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
CORS(app)

# Database Models
class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question_text = db.Column(db.Text, nullable=False)
    option_a = db.Column(db.String(255), nullable=False)
    option_b = db.Column(db.String(255), nullable=False)
    option_c = db.Column(db.String(255), nullable=False)
    option_d = db.Column(db.String(255), nullable=False)
    correct_answer = db.Column(db.String(1), nullable=False)  # A, B, C, or D
    category = db.Column(db.String(100), default='Programming')
    difficulty = db.Column(db.String(20), default='Medium')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'question_text': self.question_text,
            'options': {
                'A': self.option_a,
                'B': self.option_b,
                'C': self.option_c,
                'D': self.option_d
            },
            'correct_answer': self.correct_answer,
            'category': self.category,
            'difficulty': self.difficulty
        }

class GameSession(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, nullable=False)
    session_start = db.Column(db.DateTime, default=datetime.utcnow)
    session_end = db.Column(db.DateTime)
    total_questions = db.Column(db.Integer, default=0)
    correct_answers = db.Column(db.Integer, default=0)
    final_score = db.Column(db.Float, default=0.0)
    is_completed = db.Column(db.Boolean, default=False)
    
class StudentAnswer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey('game_session.id'), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id'), nullable=False)
    student_answer = db.Column(db.String(1), nullable=False)  # A, B, C, or D
    is_correct = db.Column(db.Boolean, nullable=False)
    answered_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    question = db.relationship('Question', backref='student_answers')
    session = db.relationship('GameSession', backref='answers')

# Initialize database and create sample questions
def init_db():
    db.create_all()
    
    # Check if questions already exist
    if Question.query.count() == 0:
        # Create 10 programming multiple choice questions
        sample_questions = [
            {
                'question_text': 'What does HTML stand for?',
                'option_a': 'Hyper Text Markup Language',
                'option_b': 'Home Tool Markup Language',
                'option_c': 'Hyperlinks and Text Markup Language',
                'option_d': 'Hyper Tool Markup Language',
                'correct_answer': 'A',
                'category': 'Web Development',
                'difficulty': 'Easy'
            },
            {
                'question_text': 'Which of the following is NOT a programming language?',
                'option_a': 'Python',
                'option_b': 'Java',
                'option_c': 'HTML',
                'option_d': 'C++',
                'correct_answer': 'C',
                'category': 'Programming',
                'difficulty': 'Easy'
            },
            {
                'question_text': 'What is the correct way to create a function in Python?',
                'option_a': 'function myFunction():',
                'option_b': 'def myFunction():',
                'option_c': 'create myFunction():',
                'option_d': 'func myFunction():',
                'correct_answer': 'B',
                'category': 'Python',
                'difficulty': 'Medium'
            },
            {
                'question_text': 'Which symbol is used for single-line comments in JavaScript?',
                'option_a': '#',
                'option_b': '//',
                'option_c': '/*',
                'option_d': '--',
                'correct_answer': 'B',
                'category': 'JavaScript',
                'difficulty': 'Easy'
            },
            {
                'question_text': 'What does CSS stand for?',
                'option_a': 'Computer Style Sheets',
                'option_b': 'Creative Style Sheets',
                'option_c': 'Cascading Style Sheets',
                'option_d': 'Colorful Style Sheets',
                'correct_answer': 'C',
                'category': 'Web Development',
                'difficulty': 'Easy'
            },
            {
                'question_text': 'Which of these is a correct way to declare a variable in JavaScript?',
                'option_a': 'var myVariable = 5;',
                'option_b': 'variable myVariable = 5;',
                'option_c': 'v myVariable = 5;',
                'option_d': 'declare myVariable = 5;',
                'correct_answer': 'A',
                'category': 'JavaScript',
                'difficulty': 'Medium'
            },
            {
                'question_text': 'What is the purpose of the "git" command?',
                'option_a': 'To create websites',
                'option_b': 'To manage version control',
                'option_c': 'To compile code',
                'option_d': 'To run programs',
                'correct_answer': 'B',
                'category': 'Version Control',
                'difficulty': 'Medium'
            },
            {
                'question_text': 'Which data type is used to store text in most programming languages?',
                'option_a': 'int',
                'option_b': 'float',
                'option_c': 'string',
                'option_d': 'boolean',
                'correct_answer': 'C',
                'category': 'Programming',
                'difficulty': 'Easy'
            },
            {
                'question_text': 'What does API stand for?',
                'option_a': 'Application Programming Interface',
                'option_b': 'Advanced Programming Interface',
                'option_c': 'Application Process Interface',
                'option_d': 'Automated Programming Interface',
                'correct_answer': 'A',
                'category': 'Programming',
                'difficulty': 'Medium'
            },
            {
                'question_text': 'Which of the following is a NoSQL database?',
                'option_a': 'MySQL',
                'option_b': 'PostgreSQL',
                'option_c': 'MongoDB',
                'option_d': 'SQLite',
                'correct_answer': 'C',
                'category': 'Database',
                'difficulty': 'Hard'
            }
        ]
        
        for q_data in sample_questions:
            question = Question(**q_data)
            db.session.add(question)
        
        db.session.commit()
        print("Sample questions created successfully!")

# Web Routes (Admin Interface)
@app.route('/')
def index():
    """Admin dashboard - Google Forms style question management"""
    questions = Question.query.all()
    total_sessions = GameSession.query.count()
    completed_sessions = GameSession.query.filter_by(is_completed=True).count()
    
    # Calculate average score
    completed_sessions_data = GameSession.query.filter_by(is_completed=True).all()
    avg_score = 0
    if completed_sessions_data:
        avg_score = sum(session.final_score for session in completed_sessions_data) / len(completed_sessions_data)
    
    return render_template('index.html', 
                         questions=questions,
                         total_sessions=total_sessions,
                         completed_sessions=completed_sessions,
                         avg_score=round(avg_score, 2))

@app.route('/create_question', methods=['GET', 'POST'])
def create_question():
    """Create new question - Google Forms style"""
    if request.method == 'POST':
        question = Question(
            question_text=request.form['question_text'],
            option_a=request.form['option_a'],
            option_b=request.form['option_b'],
            option_c=request.form['option_c'],
            option_d=request.form['option_d'],
            correct_answer=request.form['correct_answer'],
            category=request.form.get('category', 'Programming'),
            difficulty=request.form.get('difficulty', 'Medium')
        )
        db.session.add(question)
        db.session.commit()
        flash('Question created successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('create_question.html')

@app.route('/edit_question/<int:question_id>', methods=['GET', 'POST'])
def edit_question(question_id):
    """Edit existing question"""
    question = Question.query.get_or_404(question_id)
    
    if request.method == 'POST':
        question.question_text = request.form['question_text']
        question.option_a = request.form['option_a']
        question.option_b = request.form['option_b']
        question.option_c = request.form['option_c']
        question.option_d = request.form['option_d']
        question.correct_answer = request.form['correct_answer']
        question.category = request.form.get('category', 'Programming')
        question.difficulty = request.form.get('difficulty', 'Medium')
        
        db.session.commit()
        flash('Question updated successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('edit_question.html', question=question)

@app.route('/delete_question/<int:question_id>', methods=['POST'])
def delete_question(question_id):
    """Delete question"""
    question = Question.query.get_or_404(question_id)
    db.session.delete(question)
    db.session.commit()
    flash('Question deleted successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/view_results')
def view_results():
    """View game results and statistics"""
    sessions = GameSession.query.filter_by(is_completed=True).order_by(GameSession.session_end.desc()).all()
    return render_template('results.html', sessions=sessions)

# Unity API Endpoints
@app.route('/api/start_session', methods=['POST'])
def start_session():
    """Start a new game session for Unity"""
    try:
        data = request.get_json()
        student_id = data.get('student_id', 1)
        
        # Create new game session
        session = GameSession(student_id=student_id)
        db.session.add(session)
        db.session.commit()
        
        # Get all questions for this session
        questions = Question.query.all()
        
        return jsonify({
            'success': True,
            'session_id': session.id,
            'total_questions': len(questions),
            'questions': [q.to_dict() for q in questions]
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/submit_answer', methods=['POST'])
def submit_answer():
    """Submit answer for a specific question"""
    try:
        data = request.get_json()
        session_id = data['session_id']
        question_id = data['question_id']
        student_answer = data['answer']  # A, B, C, or D
        
        # Get the question to check correct answer
        question = Question.query.get(question_id)
        if not question:
            return jsonify({'success': False, 'error': 'Question not found'}), 404
        
        # Check if answer is correct
        is_correct = question.correct_answer == student_answer
        
        # Save the answer
        answer = StudentAnswer(
            session_id=session_id,
            question_id=question_id,
            student_answer=student_answer,
            is_correct=is_correct
        )
        db.session.add(answer)
        
        # Update session progress
        session = GameSession.query.get(session_id)
        session.total_questions = Question.query.count()
        session.correct_answers = StudentAnswer.query.filter_by(
            session_id=session_id, 
            is_correct=True
        ).count()
        
        # Calculate progress percentage
        answered_questions = StudentAnswer.query.filter_by(session_id=session_id).count()
        progress_percentage = (answered_questions / session.total_questions) * 100
        
        # Check if session is complete
        if answered_questions >= session.total_questions:
            session.is_completed = True
            session.session_end = datetime.utcnow()
            session.final_score = (session.correct_answers / session.total_questions) * 100
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'is_correct': is_correct,
            'correct_answer': question.correct_answer,
            'progress_percentage': progress_percentage,
            'questions_answered': answered_questions,
            'total_questions': session.total_questions,
            'current_score': session.correct_answers,
            'is_session_complete': session.is_completed,
            'final_score': session.final_score if session.is_completed else None
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/get_session_progress/<int:session_id>')
def get_session_progress(session_id):
    """Get current session progress"""
    try:
        session = GameSession.query.get(session_id)
        if not session:
            return jsonify({'success': False, 'error': 'Session not found'}), 404
        
        answered_questions = StudentAnswer.query.filter_by(session_id=session_id).count()
        progress_percentage = (answered_questions / session.total_questions) * 100 if session.total_questions > 0 else 0
        
        return jsonify({
            'success': True,
            'session_id': session_id,
            'student_id': session.student_id,
            'progress_percentage': progress_percentage,
            'questions_answered': answered_questions,
            'total_questions': session.total_questions,
            'correct_answers': session.correct_answers,
            'is_completed': session.is_completed,
            'final_score': session.final_score
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/questions')
def get_questions():
    """Get all questions for Unity (fallback endpoint)"""
    try:
        questions = Question.query.all()
        return jsonify({
            'success': True,
            'questions': [q.to_dict() for q in questions]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# Legacy endpoints for existing Unity integration
@app.route('/api/game_event', methods=['POST'])
def game_event():
    """Handle game events from Unity"""
    try:
        data = request.get_json()
        print(f"Game Event: {data}")
        return jsonify({'success': True, 'message': 'Event logged'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/game_answer', methods=['POST'])
def game_answer():
    """Handle game answers from Unity (legacy)"""
    try:
        data = request.get_json()
        print(f"Game Answer: {data}")
        return jsonify({'success': True, 'message': 'Answer logged'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/game_progress', methods=['POST'])
def game_progress():
    """Handle progress updates from Unity (legacy)"""
    try:
        data = request.get_json()
        print(f"Game Progress: {data}")
        return jsonify({'success': True, 'message': 'Progress logged'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/game_completion', methods=['POST'])
def game_completion():
    """Handle game completion from Unity (legacy)"""
    try:
        data = request.get_json()
        print(f"Game Completion: {data}")
        return jsonify({'success': True, 'message': 'Completion logged'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# Health check for Render
@app.route('/health')
def health_check():
    return jsonify({'status': 'healthy', 'timestamp': datetime.utcnow().isoformat()})

if __name__ == '__main__':
    with app.app_context():
        init_db()
    
    # Use environment PORT or default to 5000
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)