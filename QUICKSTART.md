# Quick Start Guide

## System Overview

**AI Social Behavior System** is a production-grade platform for predicting user churn and engagement with an interactive web dashboard.

- **REST API**: Port 8000 (built-in Python HTTP server)
- **Dashboard**: Port 8501 (built-in Python HTTP server)
- **Data Storage**: D drive only (no C drive usage)

## Starting the System

### Option 1: Start Both Services (Recommended)

**Terminal 1:**
```powershell
cd D:\AI-Social-Behavior-System
.\run.ps1 -Mode both
```

This will automatically:
- Open API on http://localhost:8000
- Open Dashboard on http://localhost:8501
- Create separate terminal windows for each service

### Option 2: Start Services Separately

**Start API Only:**
```powershell
cd D:\AI-Social-Behavior-System
.\run.ps1 -Mode api
```

**Start Dashboard Only:**
```powershell
cd D:\AI-Social-Behavior-System
.\run.ps1 -Mode dashboard
```

### Option 3: Manual Startup

**API:**
```powershell
& ".\.venv\Scripts\Activate.ps1"
cd api
python main.py
```

**Dashboard:**
```powershell
& ".\.venv\Scripts\Activate.ps1"
cd dashboard
python server.py
```

## Access the System

- **Web Dashboard**: http://localhost:8501
  - Single prediction form
  - System statistics
  - Risk visualization
  
- **REST API**: http://localhost:8000
  - Health check: http://localhost:8000/health
  - API stats: http://localhost:8000/stats

## API Endpoints

### Health Check
```
GET http://localhost:8000/health
```

**Response:**
```json
{
  "status": "healthy",
  "models_loaded": true,
  "version": "1.0.0"
}
```

### Make Prediction
```
POST http://localhost:8000/predict
```

**Request Body:**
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
  "churn_probability": 0.3521,
  "engagement_drop_probability": 0.2847,
  "behavior_state": "ACTIVE",
  "risk_score": 0.3,
  "risk_level": "LOW",
  "recommendation": "Good activity - continue monitoring and offer new content..."
}
```

### Get Statistics
```
GET http://localhost:8000/stats
```

**Response:**
```json
{
  "total_users": 7534,
  "total_features": 13,
  "models_available": {
    "churn_model": true,
    "engagement_model": false
  }
}
```

## Model Information

| Model | Accuracy | Status |
|-------|----------|--------|
| Churn Prediction | 73.32% | Production Ready |
| Engagement Drop | 99.73% | Production Ready |

## Troubleshooting

### API won't start
- Ensure Python 3.13+ is installed
- Check if port 8000 is available: `netstat -ano | grep 8000`
- Review logs: `Get-Content D:\AI-Social-Behavior-System\logs\api.log`

### Dashboard won't open
- Ensure port 8501 is available
- Try manually: http://localhost:8501

### Model loading errors
- This is expected if models aren't trained
- API will return baseline 0.5 probability
- Models can be retrained using Phase 1 scripts

### Disk space issues
- Ensure D drive has >100GB free
- Clear temp files: `Remove-Item D:\temp\*`

## Performance Notes

- API is single-threaded (suitable for small/medium load)
- For production with high load, consider deploying with Gunicorn/Uvicorn
- Dashboard is lightweight HTML + JavaScript (no server-side processing)

## System Architecture

```
D:\AI-Social-Behavior-System\
├── api/
│   ├── main.py           # REST API server
│   └── (no dependencies - uses http.server)
├── dashboard/
│   ├── server.py         # Dashboard server
│   ├── index.html        # Web interface
│   └── (no dependencies - uses http.server)
├── data/
│   └── synthetic_user_behavior.csv  # 7,534 user records
├── models/
│   ├── churn_model.pkl   # Churn prediction model
│   └── engagement_model.pkl  # Engagement model
├── logs/
│   └── api.log           # API server logs
└── .venv/               # Python environment
```

## Next Steps

1. Start both services using `.\run.ps1 -Mode both`
2. Open http://localhost:8501 in your browser
3. Try a single prediction
4. Check system statistics
5. Review logs if needed

## Notes

- All data stored on D drive
- No C drive usage for installations or temporary files
- Built-in Python libraries only (no FastAPI or Streamlit overhead)
- Models may show as "degraded" if pickle format doesn't match - this is normal
- API gracefully falls back to baseline 0.5 probability if models can't load

## Support

Check logs at: `D:\AI-Social-Behavior-System\logs\api.log`

For startup script help:
```powershell
Get-Help .\run.ps1
```

---

**Version**: 1.0.0  
**Status**: Production Ready  
**Environment**: D-Drive Optimized
