from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import json
import random
import httpx
from typing import Optional

app = FastAPI(title="Sentinel Learn")

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# In-memory state management
class GameState:
    def __init__(self):
        self.score = 0
        self.current_scenario_index = 0
        self.scenarios_completed = 0
        self.scenarios_answered = []
        self.review_concepts = []
        
game_state = GameState()

# Load scenarios
def load_scenarios():
    with open("scenarios.json", "r") as f:
        data = json.load(f)
    return data["scenarios"]

scenarios = load_scenarios()

# Ollama AI integration
async def call_ollama(prompt: str) -> dict:
    """Call local Ollama API to get AI explanation"""
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "mistral",
                    "prompt": prompt,
                    "stream": False
                }
            )
            if response.status_code == 200:
                result = response.json()
                return {"success": True, "text": result.get("response", "")}
            else:
                return {"success": False, "error": f"Ollama error: {response.status_code}"}
    except Exception as e:
        return {"success": False, "error": f"AI service unavailable: {str(e)}"}

def generate_ai_prompt(scenario: dict, user_choice: str) -> str:
    """Generate structured prompt for AI teacher"""
    return f"""You are a cybersecurity teacher helping a complete beginner understand security concepts.

SCENARIO DATA:
- Title: {scenario['title']}
- Source IP: {scenario['data']['source_ip']}
- Event: {scenario['data']['event']}
- Details: {scenario['data']['details']}
- Category: {scenario['category']}

USER'S ANSWER: {user_choice}
CORRECT CLASSIFICATION: {scenario['correct_answer']}
KEY CONCEPT: {scenario['concept']}

Explain in simple terms:
1. WHAT IS HAPPENING: One-sentence plain English description
2. SAFETY LEVEL: Is this safe or dangerous? Why?
3. KEY CONCEPT: What cybersecurity concept does this demonstrate? (Use: {scenario['concept']})
4. CORRECT REASONING: Why is the correct answer what it is?

RULES:
- Use simple language (no jargon without explanation)
- Keep each section under 2 sentences
- Use analogies when helpful
- Be encouraging, not condescending
- Format your response clearly with these 4 sections"""

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    """Serve main HTML page"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/scenario")
async def get_scenario():
    """Get current scenario"""
    if game_state.current_scenario_index >= len(scenarios):
        # Reset game when all scenarios completed
        game_state.current_scenario_index = 0
        game_state.scenarios_completed = 0
    
    scenario = scenarios[game_state.current_scenario_index]
    return {
        "id": scenario["id"],
        "title": scenario["title"],
        "data": scenario["data"],
        "scenarios_completed": game_state.scenarios_completed,
        "total_scenarios": len(scenarios)
    }

@app.post("/api/answer")
async def submit_answer(data: dict):
    """Process user answer and get AI response"""
    user_choice = data.get("choice")
    
    if not user_choice or user_choice not in ["normal", "suspicious", "attack"]:
        raise HTTPException(status_code=400, detail="Invalid choice")
    
    current_scenario = scenarios[game_state.current_scenario_index]
    correct_answer = current_scenario["correct_answer"]
    
    # Update score
    if user_choice == correct_answer:
        game_state.score = max(0, game_state.score + 1)
        is_correct = True
    else:
        game_state.score = max(0, game_state.score - 1)
        is_correct = False
    
    # Track answered scenarios
    game_state.scenarios_answered.append({
        "scenario_id": current_scenario["id"],
        "user_choice": user_choice,
        "is_correct": is_correct
    })
    
    # Add concept to review list
    game_state.review_concepts.append({
        "concept": current_scenario["concept"],
        "definition": current_scenario["concept_definition"]
    })
    
    # Generate AI explanation
    prompt = generate_ai_prompt(current_scenario, user_choice)
    ai_response = await call_ollama(prompt)
    
    # Increment counters
    game_state.scenarios_completed += 1
    game_state.current_scenario_index += 1
    
    # Prepare response
    response_data = {
        "is_correct": is_correct,
        "correct_answer": correct_answer,
        "score": game_state.score,
        "concept": current_scenario["concept"],
        "concept_definition": current_scenario["concept_definition"],
        "explanation": ai_response.get("text", "Unable to generate AI explanation at this time.") if ai_response["success"] else ai_response.get("error"),
        "ai_available": ai_response["success"],
        "scenarios_completed": game_state.scenarios_completed,
        "next_is_review": (game_state.scenarios_completed % 3 == 0 and game_state.scenarios_completed > 0)
    }
    
    return response_data

@app.get("/api/review")
async def get_review():
    """Get memory review question after every 3 scenarios"""
    if not game_state.review_concepts:
        raise HTTPException(status_code=404, detail="No concepts to review")
    
    # Get the most recent concept to review
    concept_to_review = game_state.review_concepts[-1]
    
    return {
        "question": f"What is {concept_to_review['concept']}?",
        "concept": concept_to_review["concept"],
        "hint": f"Think about what you learned earlier..."
    }

@app.post("/api/review-answer")
async def submit_review_answer(data: dict):
    """Submit answer for review question"""
    user_answer = data.get("answer", "").lower()
    concept = data.get("concept", "")
    
    # Find the concept definition
    concept_def = ""
    for c in game_state.review_concepts:
        if c["concept"] == concept:
            concept_def = c["definition"]
            break
    
    # Simple keyword matching for review (can be enhanced with AI later)
    is_correct = any(keyword in user_answer for keyword in concept.lower().split())
    
    return {
        "is_correct": is_correct,
        "correct_answer": concept_def,
        "message": "Great effort! The key idea is:" if not is_correct else "Perfect! You remembered it!"
    }

@app.get("/api/score")
async def get_score():
    """Get current score"""
    return {
        "score": game_state.score,
        "scenarios_completed": game_state.scenarios_completed
    }

@app.post("/api/reset")
async def reset_game():
    """Reset game state"""
    game_state.score = 0
    game_state.current_scenario_index = 0
    game_state.scenarios_completed = 0
    game_state.scenarios_answered = []
    game_state.review_concepts = []
    
    return {"message": "Game reset successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
