# CST1510_CW2

**This project provides an interactive Streamlit application for exploring earthquake data, managing records, and asking questions about the data using an AI assistant.**

CST1510_CW2/
```text
CST1510_CW2/
  app_model/
    ai.py
    db.py
    records.py
    schema.py
    session.py
    users.py
  pages/
    4_Ask_AI.py
  DATA/
    raw.csv
    app.db                  (local database, not uploaded)
  .streamlit/
    secrets.toml            (private, never uploaded)
  tests/
    test_project.py
  main.py
  auth.py
  fetch_data.py
  load_data.py
  requirements.txt
  README.md
```

---

## Features

| Feature | Description |
|---|---|
| **Earthquake data** | Retrieves earthquake information using the USGS API. |
| **Data storage** | Stores earthquake records in an SQLite database. |
| **Streamlit interface** | Provides an interactive interface to explore the data. |
| **User authentication** | Allows users to register and log in securely. |
| **Ask AI** | Allows users to ask questions about the earthquake data using an AI assistant. |
| **Data visualisation** | Uses Pandas and Matplotlib to analyse and display data. |

## Setup

| Step | Command |
|---|---|
| 1. Clone the repository | `git clone https://github.com/fzn29vw9yt-bot/CST1510_CW2.git` |
| 2. Open the project folder | `cd CST1510_CW2` |
| 3. Create a virtual environment | `python3 -m venv .venv` |
| 4. Activate the environment | `source .venv/bin/activate` |
| 5. Install dependencies | `python -m pip install -r requirements.txt` |

## Running the application

| Step | Command |
|---|---|
| Fetch earthquake data | `python fetch_data.py` |
| Load data into the database | `python load_data.py` |
| Run the Streamlit application | `python -m streamlit run main.py` |

## AI Configuration

The Ask AI page requires an API key.

Create a `secrets.toml` file inside the `.streamlit/` folder.

```toml
AI_API_KEY = "your-api-key"
```

**Important:** Keep your API key private. Never upload `secrets.toml` to GitHub.

## Testing

| Command | Description |
|---|---|
| `python -m pytest` | Runs the automated tests. |

## Folder

| Folder / File | Purpose |
|---|---|
| `app_model/` | Contains the application's database, AI, authentication and data-management logic. |
| `pages/` | Contains the Streamlit application pages. |
| `DATA/` | Stores the earthquake dataset and local database. |
| `.streamlit/` | Stores private Streamlit configuration and API keys. |
| `tests/` | Contains automated tests. |
| `main.py` | Main entry point of the Streamlit application. |
| `requirements.txt` | Lists the Python dependencies. |

