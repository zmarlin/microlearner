<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Microlearner — Local AI Micro-Learning App</title>
    <style>
        :root {
            --bg: #f8fafc;
            --card: #ffffff;
            --primary: #2563eb;
            --text: #0f172a;
            --muted: #475569;
            --border: #e2e8f0;
            --code-bg: #1e293b;
            --code-text: #f8fafc;
        }
        * { box-sizing: border-box; }
        body {
            font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: var(--bg);
            color: var(--text);
            line-height: 1.6;
            margin: 0;
            padding: 40px 20px;
        }
        .container {
            max-width: 820px;
            margin: 0 auto;
        }
        header {
            background: var(--card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 32px;
            margin-bottom: 24px;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
        }
        h1 {
            margin: 0 0 12px 0;
            font-size: 2.25rem;
            color: var(--primary);
        }
        .subtitle {
            font-size: 1.1rem;
            color: var(--muted);
            margin: 0;
        }
        section {
            background: var(--card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 28px 32px;
            margin-bottom: 24px;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
        }
        h2 {
            margin-top: 0;
            font-size: 1.4rem;
            border-bottom: 2px solid var(--border);
            padding-bottom: 8px;
        }
        ul, ol {
            padding-left: 22px;
            margin-bottom: 0;
        }
        li {
            margin-bottom: 10px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 12px;
        }
        th, td {
            text-align: left;
            padding: 12px;
            border-bottom: 1px solid var(--border);
        }
        th {
            background: #f1f5f9;
            font-weight: 600;
        }
        pre {
            background: var(--code-bg);
            color: var(--code-text);
            padding: 14px 16px;
            border-radius: 8px;
            overflow-x: auto;
            font-size: 0.95rem;
            margin: 8px 0 16px 0;
        }
        code {
            font-family: Consolas, Monaco, "Courier New", monospace;
        }
        .inline-code {
            background: #f1f5f9;
            color: #be185d;
            padding: 2px 6px;
            border-radius: 4px;
            font-size: 0.92em;
        }
        footer {
            text-align: center;
            color: var(--muted);
            font-size: 0.9rem;
            margin-top: 32px;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Microlearner</h1>
            <p class="subtitle">A lightweight, 100% local micro-learning web application designed to run smoothly on CPU-only hardware using Docker and local Ollama.</p>
        </header>

        <section>
            <h2>Features</h2>
            <ul>
                <li><strong>Guided Topic Scoping:</strong> Clarifying questions and one-click sub-topic suggestions to narrow down any subject.</li>
                <li><strong>5–10 Minute Structured Lessons:</strong> Easy-to-understand explanations broken into clear sections.</li>
                <li><strong>Visual Diagrams:</strong> Auto-generated flowcharts and concept maps rendered locally via Mermaid.js.</li>
                <li><strong>Local Text-to-Speech (TTS):</strong> Offline voice synthesis powered by Piper TTS with instant switching between <strong>Audio + Text</strong>, <strong>Audio Only</strong>, and <strong>Text Only</strong>.</li>
                <li><strong>Interactive Reinforcement:</strong> Choose between a <strong>Quick Quiz</strong>, <strong>Major Points to Remember</strong>, or <strong>Interactive Q&amp;A</strong> after each lesson.</li>
                <li><strong>Lesson History &amp; Follow-Ups:</strong> Persistent SQLite storage for reviewing past lessons and launching follow-on topics.</li>
            </ul>
        </section>

        <section>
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
                        <td>Local Ollama (<span class="inline-code">llama3.2:3b</span>)</td>
                        <td>Offline lesson, quiz, Q&amp;A, and diagram generation</td>
                    </tr>
                    <tr>
                        <td><strong>Audio</strong></td>
                        <td>Piper TTS (<span class="inline-code">en_US-lessac-medium</span>)</td>
                        <td>Fast, offline CPU-friendly neural speech synthesis</td>
                    </tr>
                    <tr>
                        <td><strong>Container</strong></td>
                        <td>Docker Compose (CPU-only)</td>
                        <td>Single-command deployment with local volume storage</td>
                    </tr>
                </tbody>
            </table>
        </section>

        <section>
            <h2>Quick Start</h2>
            <ol>
                <li>
                    Ensure <a href="https://ollama.com/" target="_blank" rel="noopener">Ollama</a> is running locally on your machine with <span class="inline-code">llama3.2:3b</span> pulled:
                    <pre><code>ollama pull llama3.2:3b</code></pre>
                </li>
                <li>
                    Start the application container:
                    <pre><code>docker compose up -d --build</code></pre>
                </li>
                <li>
                    Open <span class="inline-code">http://localhost:8000</span> in your browser.
                </li>
            </ol>
        </section>

        <footer>
            Microlearner &bull; 100% Local &amp; Offline AI Learning Companion
        </footer>
    </div>
</body>
</html>
