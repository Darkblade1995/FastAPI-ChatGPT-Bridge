# FastAPI-ChatGPT-Bridge

A high-performance REST API designed to bridge user requests with OpenAI's **GPT-4o-mini** model. This project demonstrates modern Python development practices, focusing on speed, scalability, and strict asynchronous data validation.

---

## 🛠️ Tech Stack & Architecture

* **Framework:** [FastAPI](https://fastapi.tiangolo.com/) (Asynchronous, high-performance web framework).
* **AI Engine:** [OpenAI SDK](https://github.com/openai/openai-python) (Integration with GPT-4o-mini).
* **Package Manager:** [uv](https://github.com/astral-sh/uv) (Extremely fast Python package installer and resolver, used instead of pip for 10x better performance).
* **Environment:** Python 3.12.12 (Fully isolated from system global versions).



---

## ⚡ Performance Optimization: UV over PIP

For this project, I implemented **uv** as the core package manager. This strategic choice ensures:
* **Near-instant installation:** Resolved and installed 23+ dependencies in seconds.
* **Deterministic Environments:** Precise control over the Python 3.12 virtual environment (`.venv`), avoiding typical conflicts found in standard `pip` workflows.

---

## 🚀 Getting Started

### 1. Prerequisites
Install `uv` if you haven't already:
```powershell
powershell -c "irm [https://astral.sh/uv/install.ps1](https://astral.sh/uv/install.ps1) | iex"


2. Execution
Run the server on port 8080 to avoid local conflicts:

PowerShell

uv run uvicorn main:app --reload --port 8080


3. API Testing
Send a POST request to http://127.0.0.1:8080/chat with the following JSON:

JSON

{
    "message": "Hello ChatGPT, can you summarize Python in one sentence?"
}



👤 Author: Luis Fernando Agamez Atehortua
Software developer focused on building robust, scalable, and modern digital solutions.

💼 Portfolio: https://darkblade1995.github.io/mi-portafolio/
🔗 LinkedIn: linkedin.com/in/luis-fernando-agamez-atehortua

Developed for performance, built for the future.


