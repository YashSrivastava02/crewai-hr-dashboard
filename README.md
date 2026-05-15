<div align="center">
  <h1>🤖 CrewAI-HR</h1>
  <p><strong>Multi-Agent AI Powered HR Data Management & Analytics Dashboard</strong></p>
  <p>
    <img src="https://img.shields.io/badge/python-3.12-blue?style=flat-square" alt="Python 3.12">
    <img src="https://img.shields.io/badge/crewai-0.20+-orange?style=flat-square" alt="CrewAI">
    <img src="https://img.shields.io/badge/streamlit-1.33+-red?style=flat-square" alt="Streamlit">
    <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="License">
  </p>
</div>

---

## 📋 Overview

CrewAI-HR is an intelligent, multi-agent HR analytics system that transforms raw employee data into actionable insights. Built on **CrewAI**'s agent orchestration framework and powered by **Google Gemini**, it automates the entire HR data pipeline — from cleaning and validation to trend analysis and strategic recommendations — all wrapped in an intuitive **Streamlit** dashboard.

Upload a CSV or Excel file with your HR data and get instant departmental statistics (joinings, exits, promotions, attrition, training counts) alongside AI-generated insights and recommendations.

---

## 🧠 Architecture

```
┌──────────────────────────────────────────────────┐
│                 Streamlit Dashboard               │
│   ┌──────────┐  ┌──────────┐   ┌──────────────┐  │
│   │ Upload   │  │ Raw Data │   │ AI Insights  │  │
│   │   CSV    │  │  Table   │   │   & Report   │  │
│   └────┬─────┘  └──────────┘   └──────┬───────┘  │
└────────┼───────────────────────────────┼──────────┘
         │                               │
         ▼                               ▼
┌──────────────────┐          ┌──────────────────────┐
│   CrewAI Agents  │          │   FastAPI MCP Server  │
│  ┌──────────────┐│          │  POST /employee_stats │
│  │ Data Cleaner ││          │  POST /ingest_hr_data │
│  ├──────────────┤│          └──────────────────────┘
│  │Trend Analyst ││
│  ├──────────────┤│
│  │ HR Reporter  ││
│  └──────────────┘│
│  (Google Gemini) │
└──────────────────┘
```

### Multi-Agent Pipeline

| Agent | Role | Responsibility |
|---|---|---|
| 🧹 **Data Cleaner** | Data Hygiene Expert | Cleans, validates, and prepares HR data for analysis |
| 📊 **Trend Analyst** | Data Scientist | Analyzes department-wise metrics and detects patterns |
| 📝 **HR Reporter** | HR Professional | Generates clear, actionable insights & recommendations |

---

## 🚀 Features

- **📂 File Upload** — Drag-and-drop CSV or Excel HR data files
- **🧹 Automated Data Cleaning** — AI-driven cleansing and validation
- **📈 Department Analytics** — Per-department joinings, exits, promotions, attrition rates, and training counts
- **🤖 AI-Generated Insights** — Natural language analysis and recommendations powered by Gemini
- **📥 Export Reports** — One-click download of insights as `.txt`
- **🔌 REST API Backend** — FastAPI server for data ingestion and statistical computation

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **[CrewAI](https://crewai.com)** | Multi-agent orchestration framework |
| **[Google Gemini](https://ai.google.dev/)** | Large Language Model for analysis & generation |
| **[Streamlit](https://streamlit.io)** | Interactive web dashboard |
| **[FastAPI](https://fastapi.tiangolo.com)** | High-performance REST API backend |
| **[Pandas](https://pandas.pydata.org)** | Data manipulation & analysis |
| **[Uvicorn](https://www.uvicorn.org)** | ASGI server |

---

## ⚙️ Getting Started

### Prerequisites

- Python 3.11+
- Google Gemini API key

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/crewai-hr.git
cd crewai-hr

# Create and activate virtual environment
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
MODEL="gemini/gemini-2.0-flash"
```

### Running the App

```bash
# Terminal 1 — Start the API server
python mcp_server.py

# Terminal 2 — Start the dashboard
streamlit run dashboard.py
```

Open your browser to `http://localhost:8501` (Streamlit default).

---

## 📁 Project Structure

```
crewai-hr/
├── .env                    # API keys & configuration (gitignored)
├── .gitignore
├── .python-version         # Python 3.12
├── README.md
├── pyproject.toml          # Project metadata & dependencies
├── requirements.txt        # Pinned dependencies
├── main.py                 # Placeholder entry point
├── crew_agents.py          # CrewAI agent definitions & workflow runner
├── dashboard.py            # Streamlit UI
├── mcp_server.py           # FastAPI backend server
└── sample_employee_data.csv  # Sample test dataset
```

---

## 🔌 API Endpoints

### `POST /ingest_hr_data`
Upload and ingest a CSV/Excel file. Returns deduplicated, cleaned data.

### `POST /employee_stats`
Accepts a JSON payload with employee records and returns department-wise statistics:
- Joinings, Exits, Promotions, Attrition Rate, Trainings

---

## 🧪 Sample Data

A sample dataset (`sample_employee_data.csv`) is included with records spanning Engineering, HR, and Sales departments for quick testing.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to open a PR or issue.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

<div align="center">
  <sub>Built with ❤️ using CrewAI, Gemini & Streamlit</sub>
</div>
