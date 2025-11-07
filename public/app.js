let allQuestions = [];
let questions = [];
let answers = [];
let currentQuestion = 0;
let score = 0;
let selectedAnswer = null;

// Load questions from CSV file
async function loadQuestionsFromCSV() {
    try {
        const response = await fetch('questions.csv');
        const csvText = await response.text();
        
        const lines = csvText.split('\n');
        allQuestions = [];
        
        // Skip header row
        for (let i = 1; i < lines.length; i++) {
            const line = lines[i].trim();
            if (!line) continue;
            
            // Parse CSV line (handling quoted fields)
            const parts = parseCSVLine(line);
            if (parts.length >= 6) {
                allQuestions.push({
                    question: parts[0],
                    options: [parts[1], parts[2], parts[3], parts[4]],
                    answer: parts[5].trim().toUpperCase()
                });
            }
        }
        
        console.log(`Loaded ${allQuestions.length} questions`);
    } catch (error) {
        console.error('Error loading questions:', error);
        alert('Failed to load questions. Please make sure questions.csv is in the same folder.');
    }
}

// Simple CSV parser that handles quoted fields
function parseCSVLine(line) {
    const result = [];
    let current = '';
    let inQuotes = false;
    
    for (let i = 0; i < line.length; i++) {
        const char = line[i];
        
        if (char === '"') {
            inQuotes = !inQuotes;
        } else if (char === ',' && !inQuotes) {
            result.push(current.trim());
            current = '';
        } else {
            current += char;
        }
    }
    
    result.push(current.trim());
    return result;
}

async function startQuiz() {
    const count = parseInt(document.getElementById('question-count').value);
    
    if (allQuestions.length === 0) {
        alert('Questions not loaded yet. Please wait...');
        return;
    }
    
    // Shuffle and select questions
    const shuffled = [...allQuestions].sort(() => Math.random() - 0.5);
    const selected = shuffled.slice(0, Math.min(count, allQuestions.length));
    
    questions = selected.map((q, index) => ({
        id: index,
        question: q.question,
        options: q.options
    }));
    answers = selected.map(q => q.answer);
    
    currentQuestion = 0;
    score = 0;
    
    document.getElementById('start-screen').classList.add('hidden');
    document.getElementById('quiz-screen').classList.remove('hidden');
    document.getElementById('total-questions').textContent = questions.length;
    
    showQuestion();
}

function showQuestion() {
    const question = questions[currentQuestion];
    selectedAnswer = null;
    
    document.getElementById('current-question').textContent = currentQuestion + 1;
    document.getElementById('question-text').textContent = question.question;
    
    const optionsDiv = document.getElementById('options');
    optionsDiv.innerHTML = '';
    
    const letters = ['A', 'B', 'C', 'D'];
    question.options.forEach((option, index) => {
        const button = document.createElement('button');
        button.className = 'option';
        button.innerHTML = `<strong>${letters[index]}.</strong> ${option}`;
        button.onclick = () => selectAnswer(letters[index], button);
        optionsDiv.appendChild(button);
    });
    
    document.getElementById('feedback').classList.add('hidden');
    document.getElementById('next-btn').classList.add('hidden');
    
    updateProgress();
}

function selectAnswer(letter, button) {
    if (selectedAnswer !== null) return; // Already answered
    
    selectedAnswer = letter;
    const correctAnswer = answers[currentQuestion];
    const isCorrect = letter === correctAnswer;
    
    // Disable all options
    document.querySelectorAll('.option').forEach(opt => {
        opt.classList.add('disabled');
    });
    
    // Show correct/incorrect
    if (isCorrect) {
        button.classList.add('correct');
        showFeedback(true, correctAnswer);
        score++;
    } else {
        button.classList.add('incorrect');
        // Highlight correct answer
        const options = document.querySelectorAll('.option');
        const correctIndex = ['A', 'B', 'C', 'D'].indexOf(correctAnswer);
        options[correctIndex].classList.add('correct');
        showFeedback(false, correctAnswer);
    }
    
    document.getElementById('next-btn').classList.remove('hidden');
}

function showFeedback(isCorrect, correctAnswer) {
    const feedback = document.getElementById('feedback');
    feedback.classList.remove('hidden');
    
    if (isCorrect) {
        feedback.className = 'feedback correct';
        feedback.textContent = '✅ Correct!';
    } else {
        feedback.className = 'feedback incorrect';
        feedback.textContent = `❌ Wrong! Correct answer: ${correctAnswer}`;
    }
}

function nextQuestion() {
    currentQuestion++;
    
    if (currentQuestion < questions.length) {
        showQuestion();
    } else {
        showResults();
    }
}

function showResults() {
    document.getElementById('quiz-screen').classList.add('hidden');
    document.getElementById('result-screen').classList.remove('hidden');
    
    const percentage = Math.round((score / questions.length) * 100);
    
    document.getElementById('final-score').textContent = score;
    document.getElementById('final-total').textContent = questions.length;
    document.getElementById('percentage').textContent = percentage;
    
    const gradeDiv = document.getElementById('grade');
    let gradeText = '';
    let gradeClass = '';
    
    if (percentage >= 90) {
        gradeText = 'Excellent! 🌟';
        gradeClass = 'excellent';
    } else if (percentage >= 75) {
        gradeText = 'Good Job! 👍';
        gradeClass = 'good';
    } else if (percentage >= 60) {
        gradeText = 'You Passed! ✓';
        gradeClass = 'pass';
    } else {
        gradeText = 'Keep Studying! 📚';
        gradeClass = 'fail';
    }
    
    gradeDiv.textContent = gradeText;
    gradeDiv.className = `grade ${gradeClass}`;
}

function updateProgress() {
    const progress = ((currentQuestion + 1) / questions.length) * 100;
    document.getElementById('progress').style.width = progress + '%';
}

function restartQuiz() {
    document.getElementById('result-screen').classList.add('hidden');
    document.getElementById('start-screen').classList.remove('hidden');
}

// Allow Enter key to start quiz
document.addEventListener('DOMContentLoaded', () => {
    // Load questions when page loads
    loadQuestionsFromCSV();
    
    document.getElementById('question-count').addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            startQuiz();
        }
    });
});
