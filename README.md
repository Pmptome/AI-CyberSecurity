# 🛡️ Sentinel Learn - AI-Powered Cybersecurity Training

A beginner-friendly cybersecurity learning system that teaches security concepts through real-time simulated scenarios and AI guidance.

## 🎯 Features

- **Scenario-Based Learning**: 12 diverse cybersecurity scenarios covering:
  - Network attacks (brute force, DDoS, port scanning)
  - Web vulnerabilities (SQL injection, XSS, directory traversal)
  - Social engineering (malware distribution)
  - Normal traffic patterns

- **AI Teacher**: Powered by local Ollama LLM to provide personalized explanations
- **Think First Approach**: Forces active thinking before revealing answers
- **Micro-Learning**: Bite-sized concept cards after each scenario
- **Memory Reviews**: Spaced repetition every 3 scenarios
- **Score System**: Track your progress (+1 correct, -1 incorrect)
- **Dark Cyber Theme**: Immersive interface with neon accents

## 🚀 Quick Start

### Prerequisites

1. **Python 3.8+** installed
2. **Ollama** installed and running (for AI features)
   - Download from: https://ollama.ai
   - Run: `ollama pull mistral`
   - Keep Ollama running: `ollama serve`

### Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Make sure Ollama is running (optional - app works without AI):
```bash
ollama serve
```

3. Start the application:
```bash
python main.py
```

4. Open your browser and go to:
```
http://localhost:8000
```

## 🎮 How to Play

1. **Read the Scenario**: You'll see network traffic data with IP, event type, and details

2. **THINK FIRST**: Before any explanation, decide what you think it is:
   - ✓ NORMAL - Legitimate traffic
   - ? SUSPICIOUS - Questionable but not clearly malicious
   - ! ATTACK - Clearly malicious activity

3. **Get AI Feedback**: After answering, the AI teacher explains:
   - What's happening in simple terms
   - Whether it's safe or dangerous
   - The key cybersecurity concept involved
   - Why the correct answer is what it is

4. **Learn the Concept**: A bite-sized definition appears to reinforce learning

5. **Memory Review**: Every 3 scenarios, answer a recall question to strengthen memory

## 📁 Project Structure

```
D/
├── main.py                 # FastAPI backend server
├── scenarios.json          # 12 cybersecurity scenarios
├── requirements.txt        # Python dependencies
├── templates/
│   └── index.html         # Frontend HTML
└── static/
    ├── style.css          # Dark cyber theme styling
    └── script.js          # Frontend interaction logic
```

## 🧪 Testing Without Ollama

The application works even if Ollama is not running! You'll get fallback messages instead of AI-generated explanations. This is great for:
- Testing the interface
- Understanding the flow
- Using your own knowledge instead of AI hints

## 🎓 Learning Philosophy

**Sentinel Learn** follows these principles:

1. **Active Thinking**: Force yourself to analyze before seeing answers
2. **Just-in-Time Learning**: Concepts appear only when relevant
3. **Micro-Learning**: Short, focused explanations (2-3 lines max)
4. **Spaced Repetition**: Regular reviews to cement knowledge
5. **Learning by Doing**: Real-world scenarios, not abstract theory

## 🔧 API Endpoints

- `GET /` - Main application page
- `GET /api/scenario` - Get current scenario
- `POST /api/answer` - Submit answer and get feedback
- `GET /api/review` - Get memory review question
- `POST /api/review-answer` - Submit review answer
- `GET /api/score` - Get current score
- `POST /api/reset` - Reset all progress

## 🛠️ Customization

### Adding New Scenarios

Edit `scenarios.json` and add new entries following this format:

```json
{
  "id": 13,
  "title": "Your Scenario Title",
  "data": {
    "source_ip": "192.168.1.100",
    "event": "EVENT_TYPE",
    "details": "Additional details",
    "timestamp": "2026-03-22T10:00:00"
  },
  "category": "network_attack|web_vulnerability|social_engineering|normal_traffic",
  "correct_answer": "normal|suspicious|attack",
  "concept": "Concept Name",
  "concept_definition": "Simple 1-2 sentence definition"
}
```

### Changing AI Model

Edit `main.py` line 37 to use a different Ollama model:
```python
"model": "mistral",  # Change to: llama2, codellama, etc.
```

## 🐛 Troubleshooting

**Server won't start:**
- Check if port 8000 is available
- Ensure Python 3.8+ is installed
- Verify all dependencies are installed: `pip install -r requirements.txt`

**AI not working:**
- Make sure Ollama is installed and running
- Pull the mistral model: `ollama pull mistral`
- Check Ollama endpoint: `http://localhost:11434`

**UI not loading:**
- Clear browser cache
- Check browser console for errors
- Verify server is running on port 8000

## 📊 Success Metrics

You'll know you're learning when:
- ✅ You can quickly identify attack patterns
- ✅ You understand why something is suspicious vs. normal
- ✅ You can explain concepts in your own words
- ✅ Your score improves over time

## 🚀 Future Enhancements

Potential features to add:
- Difficulty progression (beginner → advanced)
- Achievement badges
- Detailed concept library
- Multi-language support
- Custom scenario editor
- Leaderboard system

---

**Built with ❤️ for cybersecurity education**

*Remember: The best defense is knowledge!*
