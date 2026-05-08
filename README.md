# AI Social Behavior Prediction System

Production-ready full-stack project that predicts user churn and classifies engagement.

Overview
--------
- FastAPI backend serving ML predictions and analytics
- HTML5 + Vanilla JavaScript dashboard with Chart.js visualizations
- Scikit-learn models (churn & engagement) with a graceful fallback if models fail to load
- All files, environments, logs, models and data kept on D drive (D:\AI-Social-Behavior-System)

Architecture
------------
Frontend (Static) → FastAPI REST API → ML models / Data

Key Features
------------
- /health endpoint for uptime checks
- /predict POST endpoint for single-user predictions
- /analytics-summary endpoint for system stats
- CORS enabled via CORSMiddleware
- Graceful fallback to safe default predictions if models fail to load

Quick Setup (Local, D: only)
----------------------------
1. Clone repository into D:\AI-Social-Behavior-System
2. Create virtual env on D: and activate it:
   - python -m venv D:\AI-Social-Behavior-System\.venv
   - D:\AI-Social-Behavior-System\.venv\Scripts\activate
3. Install dependencies:
   - pip install -r requirements.txt
4. Run backend locally:
   - uvicorn api.app:app --host 0.0.0.0 --port 10000
5. Open dashboard (serve static content) on your local server or Netlify

Deployment
----------
We recommend splitting frontend (Netlify) and backend (Render). See `render.yaml` for a Render template.

Security & Production Notes
---------------------------
- Do not store secrets in repo. Use environment variables.
- Keep models and large datasets on D drive and out of source control (models/ is gitignored).
- Use HTTPS in production and set a proper CORS policy instead of `allow_origins=["*"]`.

Files added for deployment
-------------------------
- requirements.txt — pinned minimal dependencies
- render.yaml — Render deployment template (replace repo URL)
- .gitignore — Python, venv, logs, models and data ignored
- dashboard/js/api_config.js — central API URL for frontend

API Endpoints (summary)
-----------------------
- GET /health — returns {"status":"online"}
- POST /predict — accepts user features JSON and returns prediction
- GET /analytics-summary — returns total_users, features, model status

Next Steps for Production Hardening
----------------------------------
1. Move model storage to a persistent object store or mount (S3, volumes)
2. Retrain or export models with compatible scikit-learn versions (or use ONNX)
3. Add request timeouts & circuit breakers
4. Add monitoring (Prometheus, Grafana) and structured logging

Screenshots
-----------
Add screenshots of dashboard and API responses here.
# AI Social Behavior System

## Production-Grade User Behavior Prediction Platform

A comprehensive machine learning system for predicting user churn, engagement drops, and behavioral classification with REST API and interactive Streamlit dashboard.

### 🎯 Key Features

- **Churn Prediction**: Predict user churn probability with 73.32% accuracy
- **Engagement Analysis**: Identify engagement drops (99.73% accuracy)
- **5-State Behavior Classification**: 
  - HIGHLY_ENGAGED
  - ACTIVE
  - DECLINING
  - AT_RISK
  - CHURNED
- **Risk Scoring & Recommendations**: Actionable insights for user retention
- **Batch Processing**: Analyze thousands of users in one request
- **Production REST API**: FastAPI with OpenAPI documentation
- **Interactive Dashboard**: Streamlit web interface for visualization

### 📊 System Architecture

```
D:\AI-Social-Behavior-System\
├── .venv/                    # Python virtual environment (D drive)
├── models/                   # ML models (D drive)
│   ├── churn_model.pkl       # Churn prediction model
│   └── engagement_model.pkl  # Engagement drop model
├── data/                     # Datasets (D drive)
│   └── synthetic_user_behavior.csv  # 7,534 user records
├── api/                      # FastAPI backend
│   └── main.py              # REST API application
├── dashboard/               # Streamlit frontend
│   └── app.py               # Interactive dashboard
├── logs/                    # Application logs (D drive)
├── run.ps1                  # Startup script
├── requirements.txt         # Python dependencies
└── .env                     # Configuration (D drive only)
```

### 🚀 Quick Start

#### 1. Activate Virtual Environment

```powershell
cd D:\AI-Social-Behavior-System
& .\.venv\Scripts\Activate.ps1
```

#### 2. Start Both Services (Recommended)

```powershell
.\run.ps1 -Mode both
```

This will:
- Start FastAPI backend on `http://localhost:8000`
- Start Streamlit dashboard on `http://localhost:8501`
- Create separate terminal windows for each service

#### 3. Access the Services

**API Documentation:**
- OpenAPI Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

**Dashboard:**
- Web Interface: http://localhost:8501

### 🔧 Individual Service Startup

**Start Only API:**
```powershell
.\run.ps1 -Mode api
```

**Start Only Dashboard:**
```powershell
.\run.ps1 -Mode dashboard
```

### 📡 REST API Endpoints

#### Health Check
```
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "models_loaded": true,
  "version": "1.0.0"
}
```

#### Single User Prediction
```
POST /predict
```

**Request:**
```json
{
  "user_id": 1,
  "watch_time": 120.5,
  "scroll_count": 450,
  "likes": 15,
  "dislikes": 2,
  "session_duration": 25.3,
  "days_active": 45,
  "engagement_score": 0.75,
  "content_category": "tech",
  "time_gap_between_sessions": 1.5
}
```

**Response:**
```json
{
  "user_id": 1,
  "churn_probability": 0.35,
  "engagement_drop_probability": 0.28,
  "behavior_state": "ACTIVE",
  "risk_score": 0.3,
  "risk_level": "LOW",
  "recommendation": "Good activity - continue monitoring and offer new content"
}
```

#### Batch Prediction
```
POST /batch-predict
```

**Request:** Upload CSV file with user features

**Response:** 
```json
{
  "status": "success",
  "records_processed": 100,
  "predictions": [...],
  "saved_to": "D:\\AI-Social-Behavior-System\\logs\\batch_predictions.csv"
}
```

#### System Statistics
```
GET /stats
```

### 📊 Dashboard Pages

1. **Dashboard** - Overview statistics and visualizations
2. **Single Prediction** - Predict for individual users
3. **Batch Analysis** - Upload CSV for bulk predictions
4. **Statistics** - System information and model status

### 🔒 D Drive Only Configuration

All components use D drive exclusively to avoid C drive space issues:

```powershell
# Configuration
PIP_CACHE_DIR = D:\.pip-cache
TEMP = D:\temp
TMP = D:\temp
PROJECT_ROOT = D:\AI-Social-Behavior-System

# Data Storage
MODELS: D:\AI-Social-Behavior-System\models\
DATA: D:\AI-Social-Behavior-System\data\
LOGS: D:\AI-Social-Behavior-System\logs\
CACHE: D:\.pip-cache\
```

### 📈 Model Performance

| Model | Accuracy | F1 Score | AUC-ROC |
|-------|----------|----------|---------|
| Churn Prediction | 73.32% | 0.6398 | 0.82 |
| Engagement Drop | 99.73% | 0.9969 | 0.98 |

### 🧠 Behavior Classification Rules

- **HIGHLY_ENGAGED**: High engagement score (>0.7) + High activity frequency (>0.8)
- **ACTIVE**: Standard engagement and activity levels
- **DECLINING**: Negative engagement trend + Inactivity >3 days
- **AT_RISK**: Low engagement (<0.2) + Declining trend
- **CHURNED**: Very high inactivity (>7 days) OR Low engagement + Low activity

### 📝 Logging

All logs are saved to `D:\AI-Social-Behavior-System\logs\`:

- `api.log` - FastAPI application logs
- `batch_predictions.csv` - Latest batch prediction results

### 🛠️ Troubleshooting

#### API Connection Error
**Problem**: Dashboard can't connect to API
**Solution**:
1. Ensure API is running on port 8000
2. Check firewall allows localhost:8000
3. Wait 5 seconds for API to fully initialize

#### Disk Space Error
**Problem**: "No space left on device"
**Solution**: 
- All operations use D drive only
- Check D drive has >50GB free space
- `Get-PSDrive D` to verify space

#### Model Loading Error
**Problem**: Models fail to load
**Solution**:
1. Verify model files exist in `D:\AI-Social-Behavior-System\models\`
2. Check file permissions
3. Review logs in `D:\AI-Social-Behavior-System\logs\api.log`

### 📦 Dependencies

- **fastapi==0.104.1** - Web framework
- **uvicorn==0.24.0** - ASGI server
- **streamlit==1.28.1** - Dashboard framework
- **pandas==2.1.1** - Data processing
- **scikit-learn==1.3.2** - ML models
- **plotly** - Visualizations

### 🔄 API Integration Example

```python
import requests

# Single prediction
response = requests.post('http://localhost:8000/predict', json={
    "user_id": 1,
    "watch_time": 120.5,
    "scroll_count": 450,
    "likes": 15,
    "dislikes": 2,
    "session_duration": 25.3,
    "days_active": 45,
    "engagement_score": 0.75,
    "content_category": "tech",
    "time_gap_between_sessions": 1.5
})

result = response.json()
print(f"Churn Risk: {result['churn_probability']:.1%}")
print(f"Behavior: {result['behavior_state']}")
print(f"Recommendation: {result['recommendation']}")
```

### 📊 Dataset Statistics

- **Total Records**: 7,534
- **Total Users**: 750
- **Sessions per User**: ~10
- **Features**: 13 original + 7 engineered
- **Time Period**: Synthetic data spanning behavioral patterns

### 🚀 Production Deployment

For production deployment:

1. **Configure Security**:
   - Add authentication (JWT tokens)
   - Enable HTTPS/SSL
   - Set CORS policies

2. **Scale API**:
   - Use Gunicorn with multiple workers
   - Deploy behind Nginx reverse proxy
   - Set up load balancing

3. **Monitor**:
   - Implement health checks
   - Set up metrics collection (Prometheus)
   - Configure alerting

4. **Logging**:
   - Centralize logs (ELK stack)
   - Enable request tracing

### 📞 Support

For issues, check:
1. `D:\AI-Social-Behavior-System\logs\api.log` - API logs
2. Streamlit console output - Dashboard logs
3. System disk space - `Get-PSDrive`

---

**Version**: 1.0.0  
**Last Updated**: May 7, 2026  
**Environment**: D Drive Only (Production-Grade)
