const express = require('express');
const fs = require('fs');
const csv = require('csv-parser');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(express.json());
app.use(express.static('public'));

// Load questions from CSV
let questions = [];

function loadQuestions() {
    questions = [];
    return new Promise((resolve, reject) => {
        fs.createReadStream('questions.csv')
            .pipe(csv())
            .on('data', (row) => {
                questions.push({
                    question: row.Question,
                    options: [row.OptionA, row.OptionB, row.OptionC, row.OptionD],
                    answer: row.Answer.trim().toUpperCase()
                });
            })
            .on('end', () => {
                console.log(`Loaded ${questions.length} questions`);
                resolve();
            })
            .on('error', reject);
    });
}

// Shuffle array
function shuffleArray(array) {
    const shuffled = [...array];
    for (let i = shuffled.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
    }
    return shuffled;
}

// API endpoint to get quiz questions
app.get('/api/quiz', (req, res) => {
    const numQuestions = parseInt(req.query.count) || 50;
    const shuffled = shuffleArray(questions);
    const selected = shuffled.slice(0, Math.min(numQuestions, questions.length));
    
    // Return questions without answers
    const quizQuestions = selected.map((q, index) => ({
        id: index,
        question: q.question,
        options: q.options
    }));
    
    // Store answers in session (for production, use proper session management)
    res.json({
        questions: quizQuestions,
        answers: selected.map(q => q.answer)
    });
});

// API endpoint to check answer
app.post('/api/check', (req, res) => {
    const { questionIndex, userAnswer, correctAnswer } = req.body;
    const isCorrect = userAnswer.toUpperCase() === correctAnswer.toUpperCase();
    res.json({ correct: isCorrect });
});

// Start server
loadQuestions().then(() => {
    app.listen(PORT, () => {
        console.log(`Quiz server running on http://localhost:${PORT}`);
    });
}).catch(err => {
    console.error('Error loading questions:', err);
    process.exit(1);
});
