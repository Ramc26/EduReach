# EduReach MCP

**Empowering Rural Youth with AI-Powered Skill Building**

***

## 💡 Overview

EduReach MCP is an open-source AI tool designed for the Puch AI Hackathon. It delivers personalized, hands-on education to rural youth through accessible messaging platforms and web. Using powerful LLMs, EduReach enables learners to receive practical lessons, test their understanding, and take part in real activities—all tailored to their background and context.

***

## 🚀 How It Works

- **Teach:** `/teach/` — Learn any skill with simple, locally relevant, conversational lessons.
- **Quiz:** `/quiz//start`, `/quiz//submit`, `/quiz//results` — Test your knowledge with instant feedback and progress tracking.
- **Hands-On:** `/handson/` — Try practical challenges and micro-projects for real-world application.

All endpoints are MCP-compliant, allowing integration with any LLM agent compatible with the Model Context Protocol.

***

## 🏆 Puch AI Hackathon Process

- **Phase 1: Be Wozniak**  
  Ideate and build your educational tool using Puch AI and MCP in 48 hours.
- **Phase 2: Be Jobs**  
  Pitch, launch, and grow user traction in the next 48 hours—focus on virality and real impact!

You win based on how many users you reach and the difference you make!

***

## 📂 Project Structure

```
EduReach/
├── main.py            # FastAPI app entry point
├── tools/
│   ├── teach.py       # Teaching endpoints
│   ├── quiz.py        # Quiz endpoints & logic
│   ├── handson.py     # Hands-on challenge endpoints
│   └── __init__.py    # Module initializer
├── utils/
│   └── llm.py         # LLM integration helper
├── .env               # Environment variables
├── pyproject.toml     # Dependencies & config
├── README.md          # This documentation
```

***

## ⚙️ Getting Started

1. **Clone the repo:**
    ```bash
    git clone https://github.com/your-username/edureach-mcp.git
    cd edureach-mcp
    ```

2. **Set up environment:**
    ```
    python -m venv .venv
    source .venv/bin/activate    # (On Windows: .venv\Scripts\activate)
    pip install -r requirements.txt
    ```

3. **Start the server:**
    ```
    uvicorn main:app --reload
    ```

4. **Configure your LLM API keys** by editing `.env` and `utils/llm.py` as needed.

***

## 🛠️ Usage

- Access the endpoints via REST or connect your LLM agent (OpenAI, Gemini, etc.) using MCP.
- Each tool offers powerful, real-time skill-building for users.

**Example Call:**  
`POST /teach/python_basics` — Get a conversational lesson on Python basics.

`POST /quiz/digital_marketing/start` — Start a quiz on digital marketing.

`POST /handson/crop_planning` — Try a hands-on challenge in crop planning.

***

## 🤖 AI Integration

- EduReach uses the Gemini API by default (`utils/llm.py`), but can be configured for other models.
- Prompts are optimized for clarity, simplicity, and local relevance.

***

## 📝 Contributing

Pull requests, feedback, and feature ideas are always welcome! Help EduReach grow its impact and reach more communities.

***

## 👤 Author

- **Ram Bikkina**
- Email: itsrambikkina@gmail.com

***

## 📜 License

MIT License

***

*EduReach: Bridging the digital divide, one skill at a time.*

***

Let me know if you want to customize this further or add any sections for hackathon partners, deployment, or advanced API docs!

[1] https://vscode.dev/