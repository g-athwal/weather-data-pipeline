# Multi-City Weather Telemetry Pipeline & Dashboard

Automated end-to-end data pipeline running on a self-hosted **Ubuntu Server**. The system extracts live meteorological data points across custom U.S. locations, stores records in **SQLite**, and serves a visualization dashboard over the local network using **Streamlit**.

## Architecture & Workflow

1. **Configuration (`cities.json`):** Decouples target locations and geographic coordinates from the application so new cities can be added without modifying source code.
2. **Ingestion & ETL (`pipeline.py`):** Queries the Open-Meteo REST API, normalizes temperature and wind metrics to imperial units, and appends timestamped records into a local `SQLite` database (`us_weather.db`).
3. **Scheduled Automation (`cron`):** Executes the pipeline hourly in the background on Ubuntu Server.
4. **Visualization (`dashboard.py`):** Queries stored SQLite telemetry using `pandas` and renders an interactive geospatial map, temperature comparisons, and historical trend charts via `Streamlit`.

## Setup & Usage

### 1. Install Dependencies
```bash
sudo apt update && sudo apt install -y python3-pip python3-pandas
pip install streamlit
```

### 2. Run Data Ingestion
```bash
python3 pipeline.py
```

### 3. Launch Web Dashboard
```bash
python3 -m streamlit run dashboard.py --server.address=0.0.0.0
```
Access the dashboard from any device on the local network at `http://<SERVER_IP>:8501`.

### 4. Automate Hourly Collection (`cron`)
```bash
0 * * * * cd /home/gurtejvir && /usr/bin/python3 pipeline.py >> /home/gurtejvir/cron.log 2>&1
```
