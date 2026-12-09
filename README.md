<div align="center">

# ✈️ TripMate AI

### A Multi-Agent Travel Planner built with LangGraph

*Describe your dream trip in plain language. A team of AI agents finds flights, picks hotels, and writes your day-by-day itinerary.*

<br/>

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-Multi--Agent-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLM-F55036?style=for-the-badge)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Memory-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Run with Docker](#-run-with-docker)
- [API Reference](#-api-reference)
- [Example Prompts](#-example-prompts)
- [Limitations](#%EF%B8%8F-limitations)
- [Roadmap](#-roadmap)
- [License](#-license)

---

## 🌍 Overview

**TripMate AI** turns a single sentence like:

> *"Plan a complete 7 days Japan trip from Bangladesh including flights, hotels and sightseeing under 2 lakhs."*

into a complete travel plan with flight information, hotel suggestions, a day-by-day itinerary, and a budget estimate.

The work is split across **four agents** connected in a **LangGraph** workflow. Each agent does one job and passes its results on through a shared state. Conversations are saved to **PostgreSQL** so every trip plan has its own persistent thread.

---

## ✨ Features

| | Feature | Description |
|---|---|---|
| 🛫 | **Live flight lookup** | Real-time flight status data from the AviationStack API |
| 🧭 | **Smart route parsing** | Understands cities, countries, and IATA codes ("Dhaka", "Japan", "DAC to NRT") |
| 🏨 | **Hotel discovery** | Web search for hotel recommendations through Tavily |
| 🗓️ | **Day-by-day itinerary** | A practical, budget-aware plan written by the LLM |
| 💰 | **Budget estimate** | Cost breakdown that respects the budget you give |
| 🧠 | **Persistent memory** | LangGraph checkpoints stored in PostgreSQL, one thread per trip |
| 🎨 | **Web interface** | A responsive frontend served by FastAPI |
| 🐳 | **Docker ready** | Build and run with one command |

---

## 🧩 How It Works

```mermaid
flowchart LR
    U([🧑 User Prompt]) --> F

    subgraph LangGraph Workflow
        F[🛫 Flight Agent] --> H[🏨 Hotel Agent]
        H --> I[🗓️ Itinerary Agent]
        I --> R[📝 Final Response Agent]
    end

    F -. AviationStack API .-> F
    H -. Tavily Search .-> H
    I -. Groq LLM .-> I
    R -. Groq LLM .-> R

    R --> O([✅ Travel Plan])

    DB[(🐘 PostgreSQL<br/>Checkpointer)] <--> F & H & I & R
```

| Agent | Role | Powered by |
|---|---|---|
| **🛫 Flight Agent** | Parses the origin and destination from the prompt, resolves them to airport codes, and fetches live flights | AviationStack + `airportsdata` + `pycountry` |
| **🏨 Hotel Agent** | Searches the web for the best hotels at the destination | Tavily Search |
| **🗓️ Itinerary Agent** | Combines flights and hotels into a practical, budget-aware itinerary | Groq · `openai/gpt-oss-120b` |
| **📝 Final Response Agent** | Formats everything into a clean final answer | Groq · `openai/gpt-oss-120b` |

The final answer is organized into six sections:

1. **Trip Summary**
2. **Flight Information**
3. **Hotel Suggestions**
4. **Day-by-Day Itinerary**
5. **Estimated Budget**
6. **Final Recommendations**

---

## 🛠️ Tech Stack

- **Orchestration:** [LangGraph](https://github.com/langchain-ai/langgraph) and [LangChain](https://github.com/langchain-ai/langchain)
- **LLM:** [Groq](https://groq.com/) running `openai/gpt-oss-120b`
- **Flights:** [AviationStack API](https://aviationstack.com/)
- **Hotels / Web Search:** [Tavily](https://tavily.com/)
- **Memory:** PostgreSQL with `langgraph-checkpoint-postgres`
- **Backend:** FastAPI and Uvicorn
- **Frontend:** HTML, CSS, and vanilla JavaScript (Jinja2 templates)
- **Deployment:** Docker

---

## 📁 Project Structure

```
TripMate-AI/
├── app.py                 # FastAPI server: routes, UI, and API
├── backend.py             # LangGraph workflow: agents, state, and checkpointer
├── tools/
│   ├── flight_tool.py     # AviationStack flight search and route parser
│   └── travily_tool.py    # Tavily hotel and web search
├── templates/
│   └── index.html         # Web UI
├── static/
│   ├── style.css          # Styling
│   └── script.js          # Frontend logic
├── demo.excalidraw        # Architecture sketch
├── test.py                # Quick test script
├── requirements.txt       # Pip dependencies
├── pyproject.toml         # uv project config
├── Dockerfile             # Container image
└── LICENSE                # MIT
```

---

## 🚀 Getting Started

### 1. Prerequisites

- Python **3.11+**
- A PostgreSQL database (local, or hosted on Render, Neon, Supabase, etc.)
- API keys for **[Groq](https://console.groq.com/)**, **[Tavily](https://tavily.com/)**, and **[AviationStack](https://aviationstack.com/)**

### 2. Clone the repository

```bash
git clone <your-repo-url>
cd TripMate-AI-A-Multi-Agent-Travel-Planner-with-LangGraph
```

### 3. Install dependencies

**With pip:**

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

**Or with [uv](https://github.com/astral-sh/uv):**

```bash
uv sync
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
# Required
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
AVIATIONSTACK_API_KEY=your_aviationstack_api_key
DATABASE_URL=postgresql://user:password@host:5432/dbname

# Optional
DEFAULT_ORIGIN_IATA=DAC          # Origin used when the prompt names only a destination

# Optional: LangSmith tracing
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=tripmate-ai
```

| Variable | Required | Description |
|---|:---:|---|
| `GROQ_API_KEY` | ✅ | Key for the Groq LLM |
| `TAVILY_API_KEY` | ✅ | Key for Tavily web search |
| `AVIATIONSTACK_API_KEY` | ✅ | Key for live flight data |
| `DATABASE_URL` | ✅ | PostgreSQL connection string (`sslmode=require` is added automatically) |
| `DEFAULT_ORIGIN_IATA` | ➖ | Default departure airport (default: `DAC`) |
| `LANGSMITH_*` | ➖ | Tracing and observability with LangSmith |

> 🔒 **Never commit your `.env` file.** It is already listed in `.gitignore`.

### 5. Run the app

```bash
python app.py
```

Then open **http://127.0.0.1:8000** in your browser. 🎉

---

## 🐳 Run with Docker

```bash
# Build the image
docker build -t tripmate-ai .

# Run the container with your .env file
docker run --env-file .env -p 8000:8000 tripmate-ai
```

Open **http://localhost:8000**.

---

## 📡 API Reference

### `POST /api/travel`

Generates a travel plan.

**Request**

```json
{
  "message": "Plan a 5 days Thailand trip from Dhaka under 1 lakh",
  "thread_id": null
}
```

> Pass a previous `thread_id` to continue the same conversation thread. Leave it `null` to start a new one.

**Response**

```json
{
  "success": true,
  "thread_id": "user_3f9a2c...",
  "answer": "## Trip Summary ...",
  "flight_results": "Live flights from DAC to BKK ...",
  "hotel_results": "1. **Best Hotels in Bangkok** ...",
  "itinerary": "Day 1: ...",
  "llm_calls": 4
}
```

**cURL example**

```bash
curl -X POST http://127.0.0.1:8000/api/travel \
  -H "Content-Type: application/json" \
  -d '{"message": "Plan a 7 days Japan trip from Bangladesh"}'
```

### `GET /health`

Health check.

```json
{ "status": "ok", "message": "AI Travel Planner API is running" }
```

### `GET /docs`

Interactive Swagger UI, generated automatically by FastAPI.

---

## 💬 Example Prompts

```text
Plan a complete 7 days India trip from Bangladesh including flights, hotels and sightseeing under 2 lakhs.
```
```text
5 day budget trip from Dhaka to Bangkok with street food and night markets.
```
```text
Plan a 10 day honeymoon in Japan from Dubai, mid-range budget.
```
```text
DAC to SIN flights and a 3 day Singapore city plan.
```

---

## ⚠️ Limitations

- **No ticket prices:** AviationStack provides live flight *status* data, not fares. For real prices, connect a pricing API such as **Amadeus** or **Skyscanner**.
- **Free-tier API limits:** The free AviationStack plan limits monthly requests and features.
- **Fixed pipeline:** Agents run in a fixed order (Flight → Hotel → Itinerary → Final) and do not branch based on the request.

---

## 🗺️ Roadmap

- [ ] Real flight prices with the Amadeus API
- [ ] Run the flight and hotel agents in parallel
- [ ] Weather-aware itineraries
- [ ] Export the travel plan to PDF
- [ ] Multi-turn chat that refines a plan
- [ ] Interactive map view of the itinerary

---

## 🤝 Contributing

Contributions are welcome:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m "Add amazing feature"`
4. Push the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with ❤️ by Yassine Somai**

⭐ If you find this project useful, please give it a star!

</div>
