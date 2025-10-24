# 👩‍💻 Worker and Supervisor — OOP Practice Project in Python

🐍 **Python:** 3.10+
⚙️ **Concepts:** Inheritance · Enums · Validation  

---

### 🧠 Overview
This project demonstrates **object-oriented programming (OOP)** concepts in Python — focusing on **inheritance**, **encapsulation**, and **validation**.  
It models a small team with employees, production workers, and supervisors.

---

### 🧩 Class Structure

| 🧱 Class | 💡 Description |
|----------|----------------|
| `Employee` | Base class with name, ID, and benefits info |
| `ProductionWorker` | Adds shift, hourly pay, and hours worked |
| `ShiftSupervisor` | Manages workers, salary, and awards bonuses |
| `Shift (Enum)` | Defines work shifts: Day · Swing · Night |

---

### ⚙️ Features
- 🧾 Employee ID and input validation  
- 💵 Gross pay calculation  
- 👩‍🏭 Supervisor bonus logic for managing ≥5 workers  
- ⚠️ Shift match validation  
- 🎲 Random salary generation for demo  

---

### ▶️ Run Example
```bash
python worker_supervisor.py
