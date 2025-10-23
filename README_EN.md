# AI DataFlow Project

Author: Brisa Liu  
Email: holasoybrisa666@gmail.com  

## 1. Overview
AI DataFlow is an AI automation demo built with Flask, PostgreSQL, n8n, and Google Sheets.  
It automatically summarizes, classifies, and extracts keywords from customer messages,  
then stores results in a database and forwards them to Google Sheets.

## 2. Features
1. Summarize and classify customer messages automatically  
2. Use OpenAI API for NLP processing  
3. Store results in PostgreSQL via SQLAlchemy  
4. Send data to Google Sheets through n8n webhook  
5. Clean frontend for live analysis display  
6. Optional: Flask-Admin dashboard and CSV export

## 3. Project Structure
```
ai_dataflow_starter/
 ├─ app.py                # Main entry
 ├─ services/             # Database and AI service logic
 ├─ templates/            # HTML templates
 ├─ static/               # CSS / JS assets
 ├─ screenshots/          # Project screenshots
 ├─ requirements.txt      # Dependencies
 ├─ .env.example          # Example environment file
 ├─ README_CN.md          # Chinese documentation
 └─ README_EN.md          # English documentation
```

## 4. How to Run
1. Clone the repository
   ```bash
   git clone https://github.com/yourname/ai-dataflow-starter.git
   cd ai-dataflow-starter
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Create `.env` and configure:
   ```bash
   OPENAI_API_KEY=your_api_key
   DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/aidataflow
   N8N_WEBHOOK_URL=https://example.n8n.cloud/webhook/ai-data-incoming
   ```

4. Run Flask app
   ```bash
   python app.py
   ```

5. Visit in browser: http://127.0.0.1:5000

## 5. Screenshots

### Project structure
![Project structure](screenshots/project_structure.png)

### Flask backend running
![Flask backend running](screenshots/flask_backend_running.png)

### n8n workflow success
![n8n workflow success](screenshots/n8n_workflow_success.png)

### Google Sheets sync
![Google Sheets sync](screenshots/google_sheet_sync.png)

### Frontend analysis UI
![Frontend analysis UI](screenshots/frontend_analysis_ui.png)

### PostgreSQL dashboard
![PostgreSQL dashboard](screenshots/postgres_dashboard.png)


## 6. Tech Stack
- Flask  
- PostgreSQL + SQLAlchemy  
- OpenAI API  
- n8n + Google Sheets  
- HTML + CSS + JS  

## 7. Future Improvements
- Add Flask-Admin dashboard  
- Add Plotly visualization  
- Add Slack / Telegram alerting  
- Multi-environment deployment (Staging + Production)
