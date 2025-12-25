from flask import Flask, render_template, request, session, redirect, jsonify
from datetime import datetime

app = Flask(__name__, template_folder='../templates', static_folder='../static')
app.secret_key = 'quiz_system_secure_key_2025'

QUIZ_DATABASE = {
    '💻 Programming': [
        {'id': 1, 'q': 'What is Python?', 'opts': ['Language', 'Tool', 'IDE', 'OS'], 'c': 0},
        {'id': 2, 'q': 'What does API stand for?', 'opts': ['Application Program Interface', 'Advanced Programming Info', 'App Procedure', 'Applied Programming'], 'c': 0},
        {'id': 3, 'q': 'Which is a loop construct?', 'opts': ['if', 'for', 'switch', 'class'], 'c': 1},
        {'id': 4, 'q': 'What is OOP?', 'opts': ['Object Oriented Programming', 'Operational Object Python', 'Open Operation Process', 'Output Oriented Program'], 'c': 0},
        {'id': 5, 'q': 'Variable naming starts with?', 'opts': ['Number', 'Letter/Underscore', 'Symbol', 'Space'], 'c': 1},
        {'id': 6, 'q': 'What is debugging?', 'opts': ['Testing', 'Finding bugs', 'Code review', 'Optimization'], 'c': 1},
        {'id': 7, 'q': 'Which is a data type?', 'opts': ['var', 'int', 'void', 'null'], 'c': 1},
        {'id': 8, 'q': 'What is a function?', 'opts': ['Variable', 'Reusable code block', 'Loop', 'Array'], 'c': 1},
        {'id': 9, 'q': 'What is a compiler?', 'opts': ['Editor', 'Code translator', 'Debugger', 'IDE'], 'c': 1},
        {'id': 10, 'q': 'What is version control?', 'opts': ['Git', 'Code management', 'Both', 'IDE'], 'c': 2}
    ],
    '🌐 Web Development': [
        {'id': 1, 'q': 'What is HTML?', 'opts': ['Style sheet', 'Markup language', 'Script', 'Database'], 'c': 1},
        {'id': 2, 'q': 'CSS is used for?', 'opts': ['Structure', 'Styling', 'Logic', 'Database'], 'c': 1},
        {'id': 3, 'q': 'JavaScript runs on?', 'opts': ['Server', 'Client', 'Database', 'All'], 'c': 1},
        {'id': 4, 'q': 'What is DOM?', 'opts': ['Data Object Model', 'Document Object Model', 'Digital Output Module', 'None'], 'c': 1},
        {'id': 5, 'q': 'REST API uses which methods?', 'opts': ['GET, POST, PUT, DELETE', 'Only GET', 'Only POST', 'Random'], 'c': 0},
        {'id': 6, 'q': 'What is responsive design?', 'opts': ['Fast loading', 'Mobile friendly', 'Secure', 'Interactive'], 'c': 1},
        {'id': 7, 'q': 'JSON format is?', 'opts': ['Text-based', 'Java specific', 'Binary', 'Encrypted'], 'c': 0},
        {'id': 8, 'q': 'Bootstrap is?', 'opts': ['Language', 'Framework', 'Tool', 'Library'], 'c': 1},
        {'id': 9, 'q': 'What is a framework?', 'opts': ['Single file', 'Tools/Libraries collection', 'Language', 'OS'], 'c': 1},
        {'id': 10, 'q': 'MVC stands for?', 'opts': ['Model View Control', 'My Version Code', 'Main Visual Component', 'None'], 'c': 0}
    ],
    '🗄️ Database Management': [
        {'id': 1, 'q': 'What is SQL?', 'opts': ['Structured Query Language', 'System Query Link', 'Simple Query Language', 'None'], 'c': 0},
        {'id': 2, 'q': 'PRIMARY KEY is?', 'opts': ['Optional', 'Unique identifier', 'Foreign key', 'Index'], 'c': 1},
        {'id': 3, 'q': 'What is normalization?', 'opts': ['Encryption', 'Organizing data', 'Compression', 'Indexing'], 'c': 1},
        {'id': 4, 'q': 'Foreign key links to?', 'opts': ['Same table', 'Primary key', 'Index', 'Sequence'], 'c': 1},
        {'id': 5, 'q': 'ACID property ensures?', 'opts': ['Reliability', 'Speed', 'Compression', 'Encryption'], 'c': 0},
        {'id': 6, 'q': 'What is join?', 'opts': ['Loop', 'Combine tables', 'Data type', 'Function'], 'c': 1},
        {'id': 7, 'q': 'NoSQL vs SQL difference?', 'opts': ['Both same', 'Schema vs Schema-less', 'Speed', 'Cost'], 'c': 1},
        {'id': 8, 'q': 'What is transaction?', 'opts': ['Query', 'Atomic operation', 'Backup', 'Log'], 'c': 1},
        {'id': 9, 'q': 'Index is used for?', 'opts': ['Sorting', 'Fast search', 'Encryption', 'Compression'], 'c': 1},
        {'id': 10, 'q': 'What is trigger?', 'opts': ['Button', 'Automatic action', 'Event', 'Rule'], 'c': 1}
    ],
    '🌍 Networking': [
        {'id': 1, 'q': 'What is IP address?', 'opts': ['Internet Person', 'Internet Protocol', 'Internal Program', 'None'], 'c': 1},
        {'id': 2, 'q': 'OSI model has layers?', 'opts': ['5', '6', '7', '8'], 'c': 2},
        {'id': 3, 'q': 'TCP/IP is?', 'opts': ['Protocol', 'Software', 'Hardware', 'Network'], 'c': 0},
        {'id': 4, 'q': 'DNS translates?', 'opts': ['IP to Data', 'Domain to IP', 'Text to Binary', 'Protocol'], 'c': 1},
        {'id': 5, 'q': 'Firewall protects?', 'opts': ['Cables', 'Data/Network', 'Servers', 'Users'], 'c': 1},
        {'id': 6, 'q': 'VPN stands for?', 'opts': ['Virtual Private Network', 'Virtual Public Network', 'Video Private Network', 'None'], 'c': 0},
        {'id': 7, 'q': 'MAC address is?', 'opts': ['Online address', 'Physical address', 'Virtual address', 'Port'], 'c': 1},
        {'id': 8, 'q': 'Router does?', 'opts': ['Storage', 'Forward packets', 'Backup', 'Encryption'], 'c': 1},
        {'id': 9, 'q': 'What is bandwidth?', 'opts': ['Speed', 'Capacity', 'Frequency', 'Signal'], 'c': 1},
        {'id': 10, 'q': 'HTTPS is?', 'opts': ['Protocol', 'Encrypted HTTP', 'Secure connection', 'All'], 'c': 2}
    ],
    '🤖 AI & Machine Learning': [
        {'id': 1, 'q': 'What is AI?', 'opts': ['Artificial Intelligence', 'Automated Integration', 'Advanced Internet', 'None'], 'c': 0},
        {'id': 2, 'q': 'Machine Learning is?', 'opts': ['Machines building', 'Learning from data', 'Algorithm', 'Software'], 'c': 1},
        {'id': 3, 'q': 'Neural network mimics?', 'opts': ['Computer', 'Brain', 'Network', 'Data'], 'c': 1},
        {'id': 4, 'q': 'Deep learning uses?', 'opts': ['Simple models', 'Neural networks', 'Decision trees', 'Regression'], 'c': 1},
        {'id': 5, 'q': 'Supervised learning needs?', 'opts': ['No labels', 'Labeled data', 'Clusters', 'Features'], 'c': 1},
        {'id': 6, 'q': 'Clustering is?', 'opts': ['Classification', 'Grouping similar data', 'Prediction', 'Regression'], 'c': 1},
        {'id': 7, 'q': 'What is NLP?', 'opts': ['Network Layer Protocol', 'Natural Language Processing', 'Network Learning Process', 'None'], 'c': 1},
        {'id': 8, 'q': 'Computer vision handles?', 'opts': ['Text', 'Images', 'Numbers', 'Audio'], 'c': 1},
        {'id': 9, 'q': 'Training data percentage?', 'opts': ['50%', '70%', '90%', 'Variable'], 'c': 3},
        {'id': 10, 'q': 'Overfitting means?', 'opts': ['Good fit', 'Too complex', 'Under trained', 'Converged'], 'c': 1}
    ],
    '☁️ Cloud Computing': [
        {'id': 1, 'q': 'Cloud computing is?', 'opts': ['On-premise', 'Internet-based services', 'Local storage', 'Data center'], 'c': 1},
        {'id': 2, 'q': 'IaaS provides?', 'opts': ['Software', 'Infrastructure', 'Platform', 'Tools'], 'c': 1},
        {'id': 3, 'q': 'PaaS is?', 'opts': ['Infrastructure', 'Platform', 'Software', 'Protocol'], 'c': 1},
        {'id': 4, 'q': 'SaaS is?', 'opts': ['Server as Service', 'Software as Service', 'Storage as Service', 'None'], 'c': 1},
        {'id': 5, 'q': 'AWS stands for?', 'opts': ['Amazon Web Services', 'Advanced Web System', 'Automated Web Service', 'None'], 'c': 0},
        {'id': 6, 'q': 'Container technology?', 'opts': ['Docker', 'Virtual box', 'Hypervisor', 'All'], 'c': 2},
        {'id': 7, 'q': 'Serverless computing?', 'opts': ['No servers', 'Managed servers', 'Virtual servers', 'Dedicated'], 'c': 1},
        {'id': 8, 'q': 'Lambda functions are?', 'opts': ['AWS compute', 'Math functions', 'Event handlers', 'Both 1 & 3'], 'c': 3},
        {'id': 9, 'q': 'Cloud scalability means?', 'opts': ['Fixed resources', 'Elastic resources', 'Limited capacity', 'Manual'], 'c': 1},
        {'id': 10, 'q': 'Multi-cloud strategy is?', 'opts': ['Single provider', 'Multiple providers', 'Hybrid', 'On-premise'], 'c': 1}
    ],
    'Current Affairs': [
        {'id': 1, 'q': 'What is the capital of India?', 'opts': ['Mumbai', 'New Delhi', 'Bangalore', 'Pune'], 'c': 1},
        {'id': 2, 'q': 'United Nations has how many member states?', 'opts': ['190', '193', '195', '200'], 'c': 1},
        {'id': 3, 'q': 'Who is the current UN Secretary-General?', 'opts': ['António Guterres', 'Ban Ki-moon', 'Kofi Annan', 'Dag Hammarskjöld'], 'c': 0},
        {'id': 4, 'q': 'Which country hosted the 2024 Olympics?', 'opts': ['France', 'Japan', 'UK', 'Australia'], 'c': 0},
        {'id': 5, 'q': 'What is the largest economy by GDP?', 'opts': ['China', 'Japan', 'USA', 'Germany'], 'c': 2},
        {'id': 6, 'q': 'Which organization aims for sustainable development goals?', 'opts': ['WHO', 'UN', 'UNESCO', 'IMF'], 'c': 1},
        {'id': 7, 'q': 'What is Bitcoin?', 'opts': ['Bank', 'Cryptocurrency', 'Stock', 'Currency'], 'c': 1},
        {'id': 8, 'q': 'Paris is the capital of which country?', 'opts': ['Belgium', 'Netherlands', 'France', 'Spain'], 'c': 2},
        {'id': 9, 'q': 'Which country is known as the Land of Rising Sun?', 'opts': ['China', 'Japan', 'Vietnam', 'Thailand'], 'c': 1},
        {'id': 10, 'q': 'What does COP stand for in climate conference?', 'opts': ['Conference of Parties', 'Climate Operation', 'Code of Practice', 'Conference of Partners'], 'c': 0}
    ],
    'History': [
        {'id': 1, 'q': 'In what year did World War II end?', 'opts': ['1943', '1944', '1945', '1946'], 'c': 2},
        {'id': 2, 'q': 'Who was the first President of the United States?', 'opts': ['Thomas Jefferson', 'George Washington', 'John Adams', 'Benjamin Franklin'], 'c': 1},
        {'id': 3, 'q': 'The Renaissance occurred during which period?', 'opts': ['Middle Ages', '14th-17th Century', 'Victorian Era', 'Modern Era'], 'c': 1},
        {'id': 4, 'q': 'Who painted the Mona Lisa?', 'opts': ['Michelangelo', 'Leonardo da Vinci', 'Raphael', 'Donatello'], 'c': 1},
        {'id': 5, 'q': 'The Roman Empire fell in which year?', 'opts': ['376 AD', '410 AD', '476 AD', '500 AD'], 'c': 2},
        {'id': 6, 'q': 'The Great Wall of China was built during which dynasty?', 'opts': ['Qin', 'Ming', 'Han', 'All of the above'], 'c': 3},
        {'id': 7, 'q': 'In which country did the Industrial Revolution begin?', 'opts': ['France', 'Germany', 'United Kingdom', 'United States'], 'c': 2},
        {'id': 8, 'q': 'Who wrote the Declaration of Independence?', 'opts': ['John Adams', 'Thomas Jefferson', 'Benjamin Franklin', 'James Madison'], 'c': 1},
        {'id': 9, 'q': 'The French Revolution occurred in which year?', 'opts': ['1776', '1789', '1799', '1815'], 'c': 1},
        {'id': 10, 'q': 'Which empire is known for building the Taj Mahal?', 'opts': ['Mauryan', 'Mughal', 'British', 'Sikh'], 'c': 1}
    ],
    'Geography': [
        {'id': 1, 'q': 'What is the largest ocean in the world?', 'opts': ['Atlantic', 'Indian', 'Pacific', 'Arctic'], 'c': 2},
        {'id': 2, 'q': 'Mount Everest is located in which mountain range?', 'opts': ['Andes', 'Rocky Mountains', 'Himalayas', 'Alps'], 'c': 2},
        {'id': 3, 'q': 'Which is the largest continent by area?', 'opts': ['Africa', 'Asia', 'North America', 'South America'], 'c': 1},
        {'id': 4, 'q': 'The Sahara is a desert in which continent?', 'opts': ['Asia', 'Europe', 'Africa', 'North America'], 'c': 2},
        {'id': 5, 'q': 'Which river is the longest in the world?', 'opts': ['Amazon', 'Nile', 'Yangtze', 'Mississippi'], 'c': 1},
        {'id': 6, 'q': 'What is the capital of Australia?', 'opts': ['Sydney', 'Melbourne', 'Canberra', 'Brisbane'], 'c': 2},
        {'id': 7, 'q': 'Which is the smallest country in the world?', 'opts': ['Monaco', 'Liechtenstein', 'Vatican City', 'San Marino'], 'c': 2},
        {'id': 8, 'q': 'The Strait of Malacca connects which two bodies of water?', 'opts': ['Indian Ocean & Pacific', 'Atlantic & Pacific', 'Mediterranean & Red Sea', 'North Sea & Atlantic'], 'c': 0},
        {'id': 9, 'q': 'Which country has the most islands?', 'opts': ['Philippines', 'Indonesia', 'Sweden', 'Norway'], 'c': 1},
        {'id': 10, 'q': 'The Atacama Desert is located in which continent?', 'opts': ['Africa', 'Asia', 'South America', 'Australia'], 'c': 2}
    ],
    'Science': [
        {'id': 1, 'q': 'What is the chemical symbol for Gold?', 'opts': ['Go', 'Gd', 'Au', 'Ag'], 'c': 2},
        {'id': 2, 'q': 'How many bones are in the human body?', 'opts': ['186', '206', '226', '246'], 'c': 1},
        {'id': 3, 'q': 'What is the speed of light?', 'opts': ['3 × 10^7 m/s', '3 × 10^8 m/s', '3 × 10^9 m/s', '3 × 10^10 m/s'], 'c': 1},
        {'id': 4, 'q': 'Which gas makes up about 78% of Earth\'s atmosphere?', 'opts': ['Oxygen', 'Carbon Dioxide', 'Nitrogen', 'Argon'], 'c': 2},
        {'id': 5, 'q': 'What is the most abundant element in the universe?', 'opts': ['Oxygen', 'Helium', 'Hydrogen', 'Carbon'], 'c': 2},
        {'id': 6, 'q': 'How many chambers does the human heart have?', 'opts': ['2', '3', '4', '5'], 'c': 2},
        {'id': 7, 'q': 'What is the SI unit of force?', 'opts': ['Joule', 'Newton', 'Pascal', 'Watt'], 'c': 1},
        {'id': 8, 'q': 'Which planet is closest to the Sun?', 'opts': ['Venus', 'Mercury', 'Earth', 'Mars'], 'c': 1},
        {'id': 9, 'q': 'What is the process by which plants make their food?', 'opts': ['Respiration', 'Photosynthesis', 'Fermentation', 'Digestion'], 'c': 1},
        {'id': 10, 'q': 'What is the pH of pure water?', 'opts': ['5', '6', '7', '8'], 'c': 2}
    ]
}


USERS = {
    'student1': 'password123',
    'user2': 'pass456',
    'admin': 'admin123'
}

@app.route('/')
def index():
    return redirect('/login') if 'user' not in session else redirect('/quiz')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        u, p = request.form.get('username'), request.form.get('password')
        if u in USERS and USERS[u] == p:
            session['user'] = u
            session['login_time'] = datetime.now().isoformat()
            return redirect('/quiz')
        return render_template('login.html', error='Invalid credentials'), 401
    return render_template('login.html')

@app.route('/quiz')
def quiz():
    if 'user' not in session:
        return redirect('/login')
    return render_template('quiz.html', categories=list(QUIZ_DATABASE.keys()), user=session['user'])

@app.route('/api/quiz/<category>')
def get_quiz(category):
    if 'user' not in session or category not in QUIZ_DATABASE:
        return jsonify({'error': 'Not found'}), 401
    
    questions = [{'id': q['id'], 'q': q['q'], 'opts': q['opts']} for q in QUIZ_DATABASE[category]]
    return jsonify({'category': category, 'questions': questions, 'total': len(questions)})

@app.route('/api/submit', methods=['POST'])
def submit_quiz():
    if 'user' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    data = request.get_json()
    category, answers = data.get('category'), data.get('answers')
    
    if category not in QUIZ_DATABASE:
        return jsonify({'error': 'Invalid category'}), 404
    
    questions = QUIZ_DATABASE[category]
    score, total, results = 0, len(questions), []
    
    for q in questions:
        user_ans = answers.get(str(q['id']), -1)
        is_correct = user_ans == q['c']
        score += is_correct
        results.append({
            'q': q['q'],
            'user_ans': q['opts'][user_ans] if user_ans >= 0 else 'Not answered',
            'correct_ans': q['opts'][q['c']],
            'correct': is_correct
        })
    
    percentage = (score / total * 100) if total > 0 else 0
    session.update({
        'last_score': score, 'last_total': total, 'last_percentage': percentage,
        'last_category': category, 'last_results': results, 'submit_time': datetime.now().isoformat()
    })
    
    return jsonify({'score': score, 'total': total, 'percentage': percentage, 'results': results})

@app.route('/result')
def result():
    if 'user' not in session:
        return redirect('/login')
    return render_template('result.html',
        score=session.get('last_score', 0),
        total=session.get('last_total', 0),
        percentage=session.get('last_percentage', 0),
        category=session.get('last_category', 'General Knowledge'),
        results=session.get('last_results', []),
        user=session['user']
    )

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
