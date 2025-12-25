let cat = '', qs = [];

// Get category icon based on category name
function getCategoryIcon(category) {
    const iconMap = {
        '💻 Programming': '💻',
        '🌐 Web Development': '🌐',
        '🗄️ Database Management': '🗄️',
        '🌍 Networking': '🌍',
        '🤖 AI & Machine Learning': '🤖',
        '☁️ Cloud Computing': '☁️',
        'Current Affairs': '📰',
        'History': '📚',
        'Geography': '🗺️',
        'Science': '🔬'
    };
    return iconMap[category] || '📖';
}

async function startQuiz(c) {
    cat = c;
    try {
        const r = await fetch(`/api/quiz/${c}`);
        const d = await r.json();
        if (r.ok) {
            qs = d.questions;
            showQuiz(c, d.questions);
        } else {
            alert('Error loading quiz. Category not found.');
        }
    } catch (e) {
        console.error('Error:', e);
        alert('Error loading quiz.');
    }
}

function showQuiz(c, questions) {
    document.getElementById('categoriesView').classList.add('hidden');
    document.getElementById('quizView').classList.remove('hidden');
    
    const icon = getCategoryIcon(c);
    document.getElementById('quizTitle').innerHTML = `<span class="quiz-title-icon">${icon}</span> ${c}`;
    
    const cont = document.getElementById('questionsContainer');
    cont.innerHTML = '';
    
    questions.forEach((q, idx) => {
        const div = document.createElement('div');
        div.className = 'question-container';
        let opts = '';
        
        q.opts.forEach((o, oi) => {
            const id = `q${q.id}_o${oi}`;
            opts += `<div class="option"><input type="radio" id="${id}" name="q_${q.id}" value="${oi}"><label for="${id}">${o}</label></div>`;
        });
        
        div.innerHTML = `<div class="question-number">Q${idx + 1}/${questions.length}</div><div class="question-text">${q.q}</div><div class="options">${opts}</div>`;
        cont.appendChild(div);
    });
    
    document.querySelectorAll('input[type="radio"]').forEach(r => {
        r.addEventListener('change', updateProgress);
    });
    updateProgress();
}

function updateProgress() {
    const checked = document.querySelectorAll('input[type="radio"]:checked').length;
    const pct = (checked / qs.length) * 100;
    document.getElementById('progressFill').style.width = pct + '%';
}

function back() {
    document.getElementById('quizView').classList.add('hidden');
    document.getElementById('categoriesView').classList.remove('hidden');
    cat = '';
    qs = [];
}

async function submitQuiz() {
    const ans = {};
    document.querySelectorAll('input[type="radio"]:checked').forEach(r => {
        ans[r.getAttribute('name').replace('q_', '')] = parseInt(r.value);
    });
    
    if (Object.keys(ans).length !== qs.length) {
        alert('Please answer all questions before submitting.');
        return;
    }
    
    try {
        const r = await fetch('/api/submit', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({category: cat, answers: ans})
        });
        if (r.ok) {
            window.location.href = '/result';
        } else {
            alert('Error submitting quiz. Please try again.');
        }
    } catch (e) {
        console.error('Error:', e);
        alert('Error submitting quiz.');
    }
}

