# 🎮 SENTINEL LEARN - USER GUIDE

## Welcome, Cyber Defender! 🛡️

You're about to start your cybersecurity training journey. This guide will help you make the most of Sentinel Learn.

---

## 🚀 GETTING STARTED (30 seconds)

### Step 1: Open the Application
Click the **preview button** in your tool panel to open Sentinel Learn.

### Step 2: You'll See the Main Screen
```
┌─────────────────────────────────────────────┐
│  🛡️ SENTINEL LEARN          SCORE: 0      │
├─────────────────────────────────────────────┤
│  Progress: [=====>..........] 1 of 12      │
├─────────────────────────────────────────────┤
│                                             │
│  Failed Login Attempt                       │
│                                             │
│  SOURCE IP:  192.168.1.5                   │
│  EVENT:      FAILED_LOGIN                  │
│  DETAILS:    Attempt 3 of 5                │
│  TIMESTAMP:  2026-03-22T10:15:23           │
│                                             │
│  ⚠️ THINK FIRST!                            │
│  What do you think this is?                 │
│                                             │
│  [✓ NORMAL]  [? SUSPICIOUS]  [! ATTACK]    │
│                                             │
└─────────────────────────────────────────────┘
```

### Step 3: Make Your Decision
Look at the data and click one of the three buttons.

---

## 📖 HOW IT WORKS

### The Learning Cycle

```
     ┌──────────────┐
     │   SCENARIO   │
     │   Appears    │
     └──────┬───────┘
            ↓
     ┌──────────────┐
     │  ANALYZE &   │
     │   THINK      │
     └──────┬───────┘
            ↓
     ┌──────────────┐
     │   CLICK      │
     │   BUTTON     │
     └──────┬───────┘
            ↓
     ┌──────────────┐
     │  AI TEACHER  │
     │  EXPLAINS    │
     └──────┬───────┘
            ↓
     ┌──────────────┐
     │   CONCEPT    │
     │    CARD      │
     └──────┬───────┘
            ↓
     ┌──────────────┐
     │   CONTINUE   │
     │   TO NEXT    │
     └──────────────┘
```

---

## 🎯 DECISION MAKING GUIDE

### When to click "NORMAL" ✓
- Regular user activities
- Successful logins from known users
- Standard web page requests
- System health checks
- Expected API calls

**Example:**
```
IP: 10.0.0.15
Event: GET /index.html
Details: HTTP 200 OK
→ This is normal web browsing
```

### When to click "SUSPICIOUS" ?
- Unusual patterns but not clearly malicious
- Multiple failed attempts (could be innocent)
- Accessing admin pages without authorization
- Slightly out-of-ordinary behavior
- Needs investigation but not an emergency

**Example:**
```
IP: 192.168.1.5
Event: FAILED_LOGIN
Details: Attempt 3 of 5
→ Could be a user forgetting password, 
  or could be brute force starting
```

### When to click "ATTACK" !
- Clear malicious intent
- Known attack patterns
- Exploitation attempts
- Malware distribution
- Active exploitation

**Example:**
```
IP: 10.0.0.50
Event: GET /users?id=1' OR '1'='1
Details: Suspicious query pattern
→ Classic SQL injection attempt!
```

---

## 💡 LEARNING TIPS

### 1. Read All Details
Don't just glance at the event type. Look at:
- The IP address (internal vs. external?)
- The specific details (how many attempts?)
- The timestamp (unusual time?)

### 2. Think Before Clicking
The system forces you to decide BEFORE showing explanations. This builds:
- Critical thinking skills
- Pattern recognition
- Decision-making under uncertainty

### 3. Learn from Mistakes
Wrong answer? That's okay! Pay attention to:
- Why it was wrong
- What you missed
- The correct reasoning

### 4. Study Concept Cards
Each concept card contains the essence of a cybersecurity principle. Memorize these!

### 5. Take Reviews Seriously
Memory reviews reinforce learning. Type full answers for better retention.

---

## 📊 UNDERSTANDING THE UI

### Header Section
```
🛡️ SENTINEL LEARN          SCORE: 5
```
- **Logo**: App name and branding
- **Score**: Your current points (correct - incorrect)

### Progress Bar
```
Progress: [========>.......] 5 of 12
```
- Shows how far you've completed
- Updates after each scenario

### Scenario Card
```
┌─────────────────────────────────┐
│  Scenario Title                 │
│                                 │
│  Data Table:                    │
│  - Source IP                    │
│  - Event Type                   │
│  - Details                      │
│  - Timestamp                    │
└─────────────────────────────────┘
```
- Main information display
- Monospace font for technical data
- Clean, readable layout

### Decision Buttons
```
[✓ NORMAL]  [? SUSPICIOUS]  [! ATTACK]
   Green        Orange         Red
```
- Color-coded for quick recognition
- Large, easy to click
- Hover effects for feedback

### Feedback Section
```
┌─────────────────────────────────┐
│ ✓ CORRECT! Well done!           │
├─────────────────────────────────┤
│ 📚 AI Teacher Explanation:      │
│ [Detailed explanation here]     │
├─────────────────────────────────┤
│ 💡 CONCEPT: Brute Force Attack  │
│ When someone tries many         │
│ passwords repeatedly...         │
├─────────────────────────────────┤
│        [CONTINUE →]             │
└─────────────────────────────────┘
```
- Appears after answering
- Shows if you were right/wrong
- AI explanation (if Ollama running)
- Concept definition
- Continue button

### Memory Review
```
┌─────────────────────────────────┐
│ 🧠 MEMORY REVIEW                │
│ You've completed 3 scenarios!   │
├─────────────────────────────────┤
│ What is Brute Force Attack?     │
│                                 │
│ [Type your answer here...]      │
│                                 │
│    [SUBMIT ANSWER]              │
├─────────────────────────────────┤
│ Great effort! The key idea is:  │
│ [Correct definition shown]      │
├─────────────────────────────────┤
│   [CONTINUE TRAINING →]         │
└─────────────────────────────────┘
```
- Appears every 3 scenarios
- No score impact
- Reinforces learning
- Immediate feedback

---

## 🎓 WHAT YOU'LL LEARN

### Category 1: Network Attacks

**Brute Force Attack**
- Multiple failed login attempts
- Trying many passwords quickly
- Goal: Guess credentials

**DDoS Attack**
- Overwhelming traffic volume
- Many requests in short time
- Goal: Crash or slow down service

**Port Scanning**
- Checking many network ports
- Looking for open doors
- Goal: Find vulnerabilities

### Category 2: Web Vulnerabilities

**SQL Injection**
- Special characters in URLs
- Manipulating database queries
- Goal: Steal or modify data

**XSS (Cross-Site Scripting)**
- Script tags in input fields
- Executing code in browsers
- Goal: Steal sessions/cookies

**Directory Traversal**
- Accessing restricted paths
- Using ../.. patterns
- Goal: Read protected files

### Category 3: Social Engineering

**Malware Distribution**
- Suspicious file downloads
- Executable files (.exe)
- Goal: Infect systems

### Category 4: Normal Traffic

Learn to recognize legitimate activity:
- Regular web browsing
- User logins
- API health checks
- Password resets
- Image requests

---

## 🏆 SCORING STRATEGY

### Points System
- **Correct Answer**: +1 point
- **Incorrect Answer**: -1 point
- **Minimum Score**: 0 (no negatives)

### How to Improve Your Score

1. **First Pass**: Go through all 12 scenarios
   - Don't worry about mistakes
   - Focus on learning

2. **Second Pass**: Reset and try again
   - Apply what you learned
   - Aim for perfect score

3. **Mastery**: Recognize patterns instantly
   - Fast decisions
   - High accuracy
   - Consistent performance

---

## 🔧 CONTROLS & NAVIGATION

### Main Controls

**Decision Buttons**
- Click to submit your answer
- Three options: Normal, Suspicious, Attack

**Continue Button**
- Appears after feedback
- Moves to next scenario
- Always says "CONTINUE →"

**Submit Answer (Review)**
- In review mode only
- Sends your text response
- Shows correct answer after

**Reset Progress**
- Bottom of page
- Restarts everything
- Confirms before resetting

### Keyboard Shortcuts
(Not implemented - mouse/touch only)

---

## ❓ FAQ

**Q: What if I don't know the answer?**
A: Guess! The explanation will teach you. There's no penalty beyond the point system.

**Q: Can I skip a scenario?**
A: No, you must answer each one to progress. This ensures complete learning.

**Q: What if the AI isn't working?**
A: The app still works! You'll see fallback messages instead of AI explanations.

**Q: How long does it take?**
A: 10-15 minutes for one full run-through. Reviews add extra time.

**Q: Can I replay scenarios?**
A: Yes! Use the "Reset Progress" button to start over anytime.

**Q: Is my score saved?**
A: Only in browser memory. Refreshing resets it. Use Reset button to keep going.

**Q: What if I close the browser?**
A: Progress is lost. Reopen and start fresh - you'll learn even more!

---

## 💪 BEST PRACTICES

### For Maximum Learning

1. **Take Your Time**
   - Don't rush through scenarios
   - Read every detail carefully
   - Think before clicking

2. **Read Explanations Thoroughly**
   - AI teacher insights are valuable
   - Understand why, not just what
   - Connect concepts together

3. **Engage with Reviews**
   - Type full sentences
   - Try to recall from memory
   - Learn from feedback

4. **Multiple Passes**
   - First pass: Learn concepts
   - Second pass: Test yourself
   - Third pass: Master patterns

5. **Apply to Real World**
   - Think about real attacks
   - Connect to news stories
   - Imagine defending networks

---

## 🎉 SUCCESS INDICATORS

You're succeeding when:
- ✅ You pause to think before clicking
- ✅ You can explain why something is suspicious
- ✅ You recognize attack patterns quickly
- ✅ Your score improves over time
- ✅ You can teach concepts to others

---

## 🚨 TROUBLESHOOTING

**Problem: Scenarios won't load**
- Solution: Refresh the page
- Check: Server is running on port 8000

**Problem: Buttons don't respond**
- Solution: Wait for loading indicator
- Check: Internet connection stable

**Problem: AI explanations missing**
- Solution: Start Ollama service
- Or: It's okay - learn from concept cards

**Problem: Can't see progress**
- Solution: Check browser zoom level
- Try: Different browser or refresh

---

## 🌟 FINAL TIPS

1. **Think Like a Defender**
   - Always ask: "Is this normal?"
   - Consider: "What would an attacker do?"
   - Evaluate: "Does this match expected behavior?"

2. **Pattern Recognition is Key**
   - Notice IP address patterns
   - Learn common attack signatures
   - Understand normal vs. abnormal

3. **Stay Curious**
   - Google terms you don't know
   - Explore related concepts
   - Build on what you learn

4. **Practice Regularly**
   - Short daily sessions work best
   - Repetition builds intuition
   - Skills compound over time

---

## 🎯 READY TO BEGIN?

You now have everything you need to succeed!

**Click the preview button and start your cybersecurity training journey!**

Remember: Every expert was once a beginner. 

*Happy learning, cyber defender!* 🛡️

---

*Sentinel Learn v1.0*
*Your first step into cybersecurity*
