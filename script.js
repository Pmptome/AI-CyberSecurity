// Sentinel Learn - Frontend Logic

let currentScenario = null;
let isReviewMode = false;
let reviewConcept = null;

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    loadScenario();
});

// Load a new scenario
async function loadScenario() {
    try {
        const response = await fetch('/api/scenario');
        if (!response.ok) {
            throw new Error('Failed to load scenario');
        }
        
        const data = await response.json();
        currentScenario = data;
        
        // Update UI
        document.getElementById('scenario-title').textContent = data.title;
        document.getElementById('source-ip').textContent = data.data.source_ip;
        document.getElementById('event-type').textContent = data.data.event;
        document.getElementById('event-details').textContent = data.data.details;
        document.getElementById('timestamp').textContent = data.data.timestamp;
        
        // Update progress
        document.getElementById('current-scenario').textContent = data.scenarios_completed + 1;
        document.getElementById('total-scenarios').textContent = data.total_scenarios;
        
        const progressPercent = ((data.scenarios_completed) / data.total_scenarios) * 100;
        document.getElementById('progress-fill').style.width = progressPercent + '%';
        
        // Show main content, hide feedback and review
        document.getElementById('main-content').style.display = 'block';
        document.getElementById('feedback-section').style.display = 'none';
        document.getElementById('review-section').style.display = 'none';
        document.getElementById('decision-buttons').style.display = 'grid';
        
    } catch (error) {
        console.error('Error loading scenario:', error);
        alert('Failed to load scenario. Please refresh the page.');
    }
}

// Submit answer for current scenario
async function submitAnswer(choice) {
    // Disable buttons during processing
    document.getElementById('decision-buttons').style.pointerEvents = 'none';
    
    // Show loading indicator
    document.getElementById('decision-buttons').style.display = 'none';
    document.getElementById('loading').style.display = 'block';
    
    try {
        const response = await fetch('/api/answer', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ choice: choice })
        });
        
        if (!response.ok) {
            throw new Error('Failed to submit answer');
        }
        
        const data = await response.json();
        
        // Hide loading
        document.getElementById('loading').style.display = 'none';
        
        // Update score display
        updateScore(data.score);
        
        // Display feedback
        displayFeedback(data, choice);
        
        // Check if review is next
        if (data.next_is_review) {
            setTimeout(triggerReview, 500);
        }
        
    } catch (error) {
        console.error('Error submitting answer:', error);
        document.getElementById('loading').style.display = 'none';
        document.getElementById('decision-buttons').style.display = 'grid';
        document.getElementById('decision-buttons').style.pointerEvents = 'auto';
        alert('Failed to submit answer. Please try again.');
    }
}

// Display feedback after answer
function displayFeedback(data, userChoice) {
    const feedbackHeader = document.getElementById('feedback-header');
    
    // Set header based on correct/incorrect
    if (data.is_correct) {
        feedbackHeader.className = 'feedback-header correct';
        feedbackHeader.textContent = '✓ CORRECT! Well done!';
    } else {
        feedbackHeader.className = 'feedback-header incorrect';
        feedbackHeader.textContent = '✗ Not quite right...';
    }
    
    // Display AI explanation
    const explanationDiv = document.getElementById('ai-explanation');
    explanationDiv.innerHTML = formatExplanation(data.explanation);
    
    // Display concept card
    document.getElementById('concept-name').textContent = data.concept;
    document.getElementById('concept-definition').textContent = data.concept_definition;
    
    // Show feedback section
    document.getElementById('main-content').style.display = 'none';
    document.getElementById('feedback-section').style.display = 'block';
}

// Format AI explanation text
function formatExplanation(text) {
    // Simple formatting to preserve line breaks
    return text.replace(/\n/g, '<br>');
}

// Continue to next scenario
function continueToNext() {
    if (isReviewMode) {
        // Should not happen, but just in case
        isReviewMode = false;
    }
    loadScenario();
}

// Trigger memory review
async function triggerReview() {
    isReviewMode = true;
    
    try {
        const response = await fetch('/api/review');
        if (!response.ok) {
            throw new Error('Failed to load review');
        }
        
        const data = await response.json();
        reviewConcept = data.concept;
        
        // Update UI
        document.getElementById('review-question-text').textContent = data.question;
        document.getElementById('review-answer').value = '';
        document.getElementById('review-feedback').style.display = 'none';
        document.getElementById('review-continue-btn').style.display = 'none';
        
        // Hide feedback, show review
        document.getElementById('feedback-section').style.display = 'none';
        document.getElementById('review-section').style.display = 'block';
        
    } catch (error) {
        console.error('Error triggering review:', error);
        // Skip review if there's an error
        isReviewMode = false;
        loadScenario();
    }
}

// Submit review answer
async function submitReviewAnswer() {
    const answer = document.getElementById('review-answer').value.trim();
    
    if (!answer) {
        alert('Please type an answer before submitting.');
        return;
    }
    
    try {
        const response = await fetch('/api/review-answer', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                answer: answer,
                concept: reviewConcept
            })
        });
        
        if (!response.ok) {
            throw new Error('Failed to submit review answer');
        }
        
        const data = await response.json();
        
        // Display review feedback
        const feedbackDiv = document.getElementById('review-feedback-content');
        feedbackDiv.innerHTML = `
            <p><strong>${data.message}</strong></p>
            <p style="margin-top: 10px;">${data.correct_answer}</p>
        `;
        
        const feedbackContainer = document.getElementById('review-feedback');
        feedbackContainer.className = 'review-feedback ' + (data.is_correct ? 'correct' : 'incorrect');
        feedbackContainer.style.display = 'block';
        
        // Show continue button
        document.getElementById('review-continue-btn').style.display = 'flex';
        
    } catch (error) {
        console.error('Error submitting review answer:', error);
        alert('Failed to submit review answer. Please try again.');
    }
}

// Continue after review
function continueAfterReview() {
    isReviewMode = false;
    reviewConcept = null;
    loadScenario();
}

// Update score display
function updateScore(score) {
    const scoreElement = document.getElementById('score');
    scoreElement.textContent = score;
    
    // Add animation
    scoreElement.style.transform = 'scale(1.2)';
    setTimeout(() => {
        scoreElement.style.transform = 'scale(1)';
    }, 300);
}

// Reset game progress
async function resetGame() {
    if (!confirm('Are you sure you want to reset all progress? This will set your score back to 0.')) {
        return;
    }
    
    try {
        const response = await fetch('/api/reset', {
            method: 'POST'
        });
        
        if (!response.ok) {
            throw new Error('Failed to reset game');
        }
        
        // Reset UI
        updateScore(0);
        loadScenario();
        
    } catch (error) {
        console.error('Error resetting game:', error);
        alert('Failed to reset game. Please refresh the page.');
    }
}
