# Sentinel Learn - Quick Start Guide

## 🚀 Running the Application

The server is **already running** at: http://localhost:8000

Click the preview button to open the application!

## 📋 Basic Usage

### 1. View the Scenario
You'll see network traffic data like:
- **Source IP**: Where the traffic came from
- **Event**: What action was taken
- **Details**: Additional information
- **Timestamp**: When it happened

### 2. Make Your Decision
Ask yourself: "Is this normal, suspicious, or an attack?"

Click one of the three buttons:
- ✓ **NORMAL** - Everyday legitimate activity
- ? **SUSPICIOUS** - Questionable but not clearly malicious  
- ! **ATTACK** - Clearly harmful activity

### 3. Learn from AI
After answering, you'll see:
- **AI Explanation**: What's happening in simple terms
- **Safety Assessment**: Is this dangerous?
- **Key Concept**: The cybersecurity principle involved
- **Correct Reasoning**: Why the answer is what it is

### 4. Study the Concept Card
A 2-3 line definition appears to reinforce the learning

Example:
> **Brute Force Attack**
> When someone tries many passwords repeatedly to break into an account.

### 5. Continue Learning
Click "CONTINUE" to move to the next scenario

### 6. Memory Reviews
Every 3 scenarios, you'll get a review question:
- Type your answer
- Get instant feedback
- No score impact (learning-focused!)

## 🎯 Scoring System

- **Correct Answer**: +1 point
- **Incorrect Answer**: -1 point
- **Minimum Score**: 0 (no negative scores)

## 💡 Tips for Success

1. **Read Carefully**: Look at all the details before deciding
2. **Think First**: Don't just guess - analyze the pattern
3. **Learn from Mistakes**: Pay attention to explanations
4. **Review Concepts**: Memory reviews help cement knowledge
5. **Track Progress**: Watch your score improve over time

## 🎮 Example Scenarios

### Scenario 1: Failed Login
```
IP: 192.168.1.5
Event: FAILED_LOGIN
Details: Attempt 3 of 5
```
**Answer**: SUSPICIOUS (could be brute force starting)

### Scenario 2: SQL Injection
```
IP: 10.0.0.50
Event: GET /users?id=1' OR '1'='1
Details: Suspicious query pattern
```
**Answer**: ATTACK (classic SQL injection attempt)

### Scenario 3: Normal Browsing
```
IP: 10.0.0.15
Event: GET /index.html
Details: HTTP 200 OK
```
**Answer**: NORMAL (standard web page request)

## 🔧 Controls

- **Reset Progress**: Click the reset button in footer to start over
- **Refresh Page**: Reloads current scenario
- **Continue Button**: Moves to next scenario after feedback

## 🆘 Troubleshooting

**Can't see scenarios?**
- Refresh the page
- Check browser console for errors

**AI explanation not showing?**
- Ollama might not be running (app still works without AI)

**Buttons not responding?**
- Wait for loading indicator to finish
- Refresh if problem persists

---

**Ready to learn? Open the preview and start your cybersecurity training!** 🛡️
