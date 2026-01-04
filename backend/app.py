from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from autogen import AssistantAgent, UserProxyAgent
from pymongo import MongoClient
from dotenv import load_dotenv
from datetime import datetime
import os

load_dotenv()

app = FastAPI(title="AI Task Manager")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ollama config
config_list = [
    {
        "model": "llama3",
        "base_url": "http://localhost:11434/v1",
        "api_type": "open_ai",
        "api_key": "ollama",
    }
]

# MongoDB
client = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017/task_manager"))
db = client["task_manager"]
tasks_collection = db["tasks"]

def fetch_tasks():
    tasks = list(tasks_collection.find({}, {"_id": 0}))
    if not tasks:
        return "No tasks found in the database."
    formatted = "Current tasks:\n\n"
    for i, task in enumerate(tasks, 1):
        formatted += (
            f"{i}. [{task.get('type', 'Task')}] {task['description']} "
            f"(Priority: {task.get('priority', 'Medium')}, "
            f"Deadline: {task['deadline']})\n"
        )
    return formatted

def run_ai_agent(query: str):
    tasks_info = fetch_tasks()
    assistant = AssistantAgent(
        name="TaskAssistant",
        system_message=f"""
You are a helpful task manager assistant.
Current tasks:
{tasks_info}
Answer the user's question directly and clearly. Be concise and actionable.
Do not ask questions back. Always give practical advice.
        """.strip(),
        llm_config={"config_list": config_list},
    )
    user_proxy = UserProxyAgent(
        name="User",
        human_input_mode="NEVER",
        max_consecutive_auto_reply=1,
        code_execution_config=False,
    )
    user_proxy.initiate_chat(assistant, message=query)
    return assistant.last_message()["content"]

# === Updated Models ===
class TaskInput(BaseModel):
    description: str
    deadline: str
    type: str = "Task"          # Default: Task
    priority: str = "Medium"    # Default: Medium

class QueryInput(BaseModel):
    query: str = "Prioritize my tasks by priority and deadline, suggest what to do first"

# === Routes ===
@app.get("/")
def home():
    return {"message": "AI Task Manager Backend is running!"}

@app.post("/add-task")
async def add_task(task: TaskInput):
    doc = {
        "description": task.description,
        "deadline": task.deadline,
        "type": task.type,
        "priority": task.priority,
        "created_at": datetime.now()
    }
    result = tasks_collection.insert_one(doc)
    return {"message": "Task added!", "id": str(result.inserted_id)}

@app.post("/run-agents")
async def run_agents(input: QueryInput):
    try:
        response = run_ai_agent(input.query)
        return {"result": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

@app.get("/tasks")
async def get_tasks():
    # Sort by priority first (High > Medium > Low), then by deadline
    priority_order = {"High": 0, "Medium": 1, "Low": 2}
    tasks = list(tasks_collection.find({}, {"_id": 0}))
    tasks.sort(key=lambda t: (priority_order.get(t.get("priority", "Medium"), 1), t["deadline"]))
    return {"tasks": tasks}