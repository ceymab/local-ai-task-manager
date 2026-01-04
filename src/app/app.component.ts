import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';

interface Task {
  description: string;
  deadline: string;
  created_at: string;
  type: string;
  priority: string;
}

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
})
export class AppComponent implements OnInit {
  description = '';
  deadline = '';
  type = 'Task';         // default
  priority = 'Medium';   // default

  query = 'Prioritize my tasks by priority and deadline, suggest what to do first';
  result = '';
  isLoading = false;
  tasks: Task[] = [];

  // Options for dropdowns
  types = ['Story', 'Bug', 'Task', 'Spike', 'Research'];
  priorities = ['High', 'Medium', 'Low'];

  constructor(private http: HttpClient) {}

  ngOnInit() {
    this.loadTasks();
  }

  loadTasks() {
    this.http.get<any>('http://localhost:8000/tasks').subscribe(res => {
      this.tasks = res.tasks;
    });
  }

  addTask() {
    if (!this.description || !this.deadline) {
      alert('Please fill description and deadline');
      return;
    }
    this.http.post('http://localhost:8000/add-task', {
      description: this.description,
      deadline: this.deadline,
      type: this.type,
      priority: this.priority
    }).subscribe(() => {
      alert('Task added!');
      this.description = '';
      this.deadline = '';
      this.type = 'Task';
      this.priority = 'Medium';
      this.loadTasks();
    });
  }

  runAgents() {
    this.isLoading = true;
    this.result = '';
    this.http.post('http://localhost:8000/run-agents', { query: this.query })
      .subscribe({
        next: (res: any) => {
          this.result = res.result;
          this.isLoading = false;
        },
        error: () => {
          this.result = 'Error: Backend or Ollama not running';
          this.isLoading = false;
        }
      });
  }

  getDeadlineColor(deadline: string): string {
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    const due = new Date(deadline);
    due.setHours(0, 0, 0, 0);
    const diffDays = Math.floor((due.getTime() - today.getTime()) / (1000 * 60 * 60 * 24));
    if (diffDays < 0) return 'text-danger fw-bold';
    if (diffDays === 0) return 'text-danger fw-bold';
    if (diffDays <= 3) return 'text-warning fw-bold';
    return 'text-success';
  }

  getDeadlineLabel(deadline: string): string {
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    const due = new Date(deadline);
    due.setHours(0, 0, 0, 0);
    const diffDays = Math.floor((due.getTime() - today.getTime()) / (1000 * 60 * 60 * 24));
    if (diffDays < 0) return 'OVERDUE';
    if (diffDays === 0) return 'TODAY';
    if (diffDays === 1) return 'TOMORROW';
    if (diffDays <= 7) return `In ${diffDays} days`;
    return due.toLocaleDateString();
  }

  getPriorityBadgeClass(priority: string): string {
    switch (priority) {
      case 'High': return 'bg-danger';
      case 'Medium': return 'bg-warning';
      case 'Low': return 'bg-success';
      default: return 'bg-secondary';
    }
  }
}