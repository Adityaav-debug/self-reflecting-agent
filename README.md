# Self-Reflecting AI Agent (Ollama Version)

## 🚀 Overview
This project implements a self-reflecting AI agent that:
1. Generates an initial response
2. Critiques its own output
3. Improves the response iteratively

Runs completely offline using Ollama.

---

## 🧠 Architecture

Modules:
- generator → creates initial answer
- reflector → evaluates answer
- refiner → improves answer
- agent → orchestrates loop

---

## 🔁 Workflow

1. User query
2. Initial response
3. Reflection (self-critique)
4. Refinement
5. Repeat

---

## ⚙️ Setup

### Install dependencies
```bash
pip install -r requirements.txt
```
