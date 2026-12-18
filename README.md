<div align="center">

<h1>Microlearner</h1>

<p><strong>A lightweight, 100% local micro-learning web application designed to run smoothly on CPU-only hardware using Docker and local Ollama.</strong></p>

<p>
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.11" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Ollama-Local_LLM-000000?style=for-the-badge" alt="Ollama" />
  <img src="https://img.shields.io/badge/Docker-CPU_Only-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
</p>

</div>

<hr />

<h2>Features</h2>

<ul>
  <li><strong>Guided Topic Scoping:</strong> Clarifying questions and one-click sub-topic suggestions to narrow down any subject.</li>
  <li><strong>5–10 Minute Structured Lessons:</strong> Easy-to-understand explanations broken into clear, focused sections.</li>
  <li><strong>Visual Diagrams:</strong> Auto-generated flowcharts and concept maps rendered locally via <strong>Mermaid.js</strong>.</li>
  <li><strong>Local Text-to-Speech (TTS):</strong> Offline voice synthesis powered by <strong>Piper TTS</strong> with instant switching between <strong>Audio + Text</strong>, <strong>Audio Only</strong>, and <strong>Text Only</strong>.</li>
  <li><strong>Interactive Reinforcement:</strong> Choose between a <strong>Quick Quiz</strong>, <strong>Major Points to Remember</strong>, or <strong>Interactive Q&amp;A</strong> after each lesson.</li>
  <li><strong>Lesson History &amp; Follow-Ups:</strong> Persistent <strong>SQLite</strong> storage for reviewing past lessons and launching follow-on topics.</li>
</ul>

<h2>Tech Stack</h2>

<table>
  <thead>
    <tr>
      <th>Layer</th>
      <th>Technology</th>
      <th>Role</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Backend</strong></td>
      <td>Python, FastAPI, SQLite</td>
      <td>API orchestration, TTS synthesis, and persistent lesson history</td>
    </tr>
    <tr>
      <td><strong>Frontend</strong></td>
      <td>Vanilla HTML/CSS/JS, Mermaid.js</td>
      <td>Zero-build UI, audio/text switcher, and local SVG diagrams</td>
    </tr>
    <tr>
      <td><strong>LLM</strong></td>
      <td>Local Ollama (<code>llama3.2:3b</code>)</td>
      <td>Offline lesson, quiz, Q&amp;A, and diagram generation</td>
    </tr>
    <tr>
      <td><strong>Audio</strong></td>
      <td>Piper TTS (<code>en_US-lessac-medium</code>)</td>
      <td>Fast, offline CPU-friendly neural speech synthesis</td>
    </tr>
    <tr>
      <td><strong>Container</strong></td>
      <td>Docker Compose (CPU-only)</td>
      <td>Single-command deployment with local volume storage</td>
    </tr>
  </tbody>
</table>

<h2>Quick Start</h2>

<h3>Prerequisites</h3>
<ul>
  <li>Docker Desktop (or Docker Engine + Compose)</li>
  <li>
    Local <a href="https://ollama.com">Ollama</a> running on your host with <code>llama3.2:3b</code> pulled:
    <pre><code>`ollama pull llama3.2:3b`</code></pre>
  </li>
  <li>
    <strong>Windows Users:</strong> Set <code>OLLAMA_HOST=0.0.0.0:11434</code> in your system environment variables and restart Ollama so Docker can reach it via <code>host.docker.internal</code>.
  </li>
</ul>

<h3>Installation</h3>
<ol>
  <li>
    Clone this repository and enter the folder:
    <pre><code>`git clone https://github.com/zmarlin/microlearner.git`
`cd microlearner`</code></pre>
  </li>
  <li>
    Build and start the container:
    <pre><code>`docker compose up -d --build`</code></pre>
  </li>
  <li>
    Visit <a href="http://localhost:8000"><code>`http://localhost:8000`</code></a> in your browser.
  </li>
</ol>

