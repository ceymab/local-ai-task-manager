# AI-Powered Task Manager (Local & Private)

A modern, beautiful task manager with built-in AI that runs **completely on your computer**.  
No internet needed · No costs · 100% private · Powered by real AI (Llama 3)

---

## Features
- Add tasks with deadlines
- See all tasks in a clean, color-coded list
  - **Red** → Due today or overdue
  - **Orange** → Due in 1–3 days
  - **Green** → Due later
- Ask AI anything: "What should I do first?", "Prioritize my tasks", "Summarize my week"
- AI gives smart, personalized answers using your real tasks
- Everything stays on your PC

---

## Tools & Packages Used

### Tech Stack & Frameworks
- **Frontend**: Angular (modern web app framework)
- **Backend**: FastAPI (fast, lightweight Python server)
- **AI Framework**: AutoGen (Microsoft's multi-agent system – stable & simple)
- **AI Model**: Llama 3 (powerful open-source LLM)
- **AI Runner**: Ollama (runs Llama 3 locally on your PC)
- **Database**: MongoDB (stores your tasks permanently)

### Python Packages (Backend)
- fastapi==0.115.0
- uvicorn==0.32.0
- pyautogen==0.2.35
- pymongo==4.10.1
- python-dotenv==1.0.1


### Frontend Packages
- Angular CLI
- Bootstrap 5 (for beautiful design)
- Node.js (runtime)

---

## How to Run the Project (Step-by-Step)

### 1. Install Required Tools (One-Time)
1. **Node.js** → [https://nodejs.org](https://nodejs.org) (LTS version)  
2. **Python** (3.10–3.12 recommended) → [https://python.org](https://python.org)  
3. **Angular CLI**
```powershell

npm install -g @angular/cli
Ollama → https://ollama.com/download
MongoDB Compass (optional, to view data) → https://www.mongodb.com/try/download/compass

# Create project folders
mkdir D:\AI-Task-Manager
cd D:\AI-Task-Manager
mkdir backend frontend


cd backend
python -m venv venv
venv\Scripts\Activate.ps1
pip install fastapi uvicorn pyautogen pymongo python-dotenv


cd ..\frontend
ng new task-manager --routing=false --style=css
cd task-manager

ollama run llama3

cd D:\AI-Task-Manager\backend
venv\Scripts\Activate.ps1
uvicorn app:app --reload --port 8000

cd D:\AI-Task-Manager\frontend\task-manager
ng serve
