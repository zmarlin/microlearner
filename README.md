Microlearner

A lightweight, 100% local micro-learning web application designed to run smoothly on CPU-only hardware using Docker and local Ollama.

Features

Guided Topic Scoping: Clarifying questions and one-click sub-topic suggestions to narrow down any subject.

5–10 Minute Structured Lessons: Easy-to-understand explanations broken into clear sections.

Visual Diagrams: Auto-generated flowcharts and concept maps rendered locally via Mermaid.js.

Local Text-to-Speech (TTS): Offline voice synthesis powered by Piper TTS with instant switching between Audio + Text, Audio Only, and Text Only.

Interactive Reinforcement: Choose between a Quick Quiz, Major Points to Remember, or Interactive Q&A after each lesson.

Lesson History & Follow-Ups: 

Persistent SQLite storage for reviewing past lessons and launching follow-on topics.

Tech Stack

Layer	        Technology	Role

Backend	      Python, FastAPI, SQLite	API orchestration, TTS synthesis, and persistent lesson history
Frontend	    Vanilla HTML/CSS/JS, Mermaid.js	Zero-build UI, audio/text switcher, and local SVG diagrams

LLM	          Local Ollama (llama3.2:3b)	Offline lesson, quiz, Q&A, and diagram generation

Audio	Piper   TTS (en_US-lessac-medium)	Fast, offline CPU-friendly neural speech synthesis

Container	    Docker Compose (CPU-only)	Single-command deployment with local volume storage


Quick Start

Ensure Ollama is running locally on your machine with llama3.2:3b pulled:
ollama pull llama3.2:3b
Start the application container:
docker compose up -d --build
Open http://localhost:8000 in your browser.
                                             
                              Microlearner • 100% Local & Offline AI Learning Companion
