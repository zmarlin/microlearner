# Microlearner

A lightweight, 100% local micro-learning web application designed to run smoothly on CPU-only hardware using Docker and local Ollama.

## Features
- **Guided Topic Scoping:** Clarifying questions and one-click sub-topic suggestions to narrow down any subject.
- **5â€“10 Minute Structured Lessons:** Easy-to-understand explanations broken into clear sections.
- **Visual Diagrams:** Auto-generated flowcharts and concept maps rendered locally via Mermaid.js.
- **Local Text-to-Speech (TTS):** Offline voice synthesis powered by Piper TTS with instant switching between **Audio + Text**, **Audio Only**, and **Text Only**.
- **Interactive Reinforcement:** Choose between a **Quick Quiz**, **Major Points to Remember**, or **Interactive Q&A** after each lesson.
- **Lesson History & Follow-Ups:** Persistent SQLite storage for reviewing past lessons and launching follow-on topics.

## Tech Stack
- **Backend:** Python, FastAPI, SQLite
- **Frontend:** Vanilla HTML/CSS/JS, Mermaid.js
- **LLM:** Local Ollama (llama3.2:3b)
- **Audio:** Piper TTS (en_US-lessac-medium)
- **Container:** Docker Compose (CPU-only)

## Quick Start
1. Ensure [Ollama](https://ollama.com/) is running locally on your machine with llama3.2:3b pulled:
   `ash
   ollama pull llama3.2:3b
   `
2. Start the application container:
   `ash
   docker compose up -d --build
   `
3. Open http://localhost:8000 in your browser.
