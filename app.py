from flask import Flask, render_template, request, jsonify
from database import init_db, save_scan, get_all_scans, get_dashboard_stats
from scam_logic import analyze_message

app = Flask(__name__)

# Initialize database on startup
with app.app_context():
    init_db()

@app.route('/')
def index():
    # Redirect root to dashboard
    stats = get_dashboard_stats()
    return render_template('dashboard.html', stats=stats)

@app.route('/dashboard')
def dashboard():
    stats = get_dashboard_stats()
    return render_template('dashboard.html', stats=stats)

@app.route('/analyze', methods=['GET', 'POST'])
def analyze():
    if request.method == 'POST':
        # Get data from form submission
        message = request.form.get('message', '').strip()
        category = request.form.get('category', 'SMS')

        if not message:
            return render_template('analyze.html', error="Please enter a message to analyze.")

        # Analyze message
        result = analyze_message(message, category)
        
        # Save to database
        save_scan(message, category, result['score'], result['classification'], result['reasons'])

        return render_template('analyze.html', 
                               message=message,
                               category=category,
                               result=result)

    return render_template('analyze.html')

@app.route('/history')
def history():
    scans = get_all_scans()
    return render_template('history.html', scans=scans)

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)
