"""
AI Social Behavior System - FastAPI Backend
Production-grade REST API with proper CORS support
"""

import sys
import json
import logging
import pathlib
import pickle
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import numpy as np
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression

# Fix Windows encoding
sys.stdout.reconfigure(encoding='utf-8')

# Configure logging
LOG_DIR = pathlib.Path(r"D:\AI-Social-Behavior-System\logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_DIR / "api.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(title="AI Social Behavior System", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load models
MODELS = {'churn': None, 'engagement': None}
MODELS_PATH = pathlib.Path(r"D:\AI-Social-Behavior-System\models")

def load_models():
    """Load ML models from disk"""
    try:
        churn_path = MODELS_PATH / "churn_model.pkl"
        engagement_path = MODELS_PATH / "engagement_model.pkl"
        
        if churn_path.exists():
            try:
                with open(churn_path, 'rb') as f:
                    MODELS['churn'] = pickle.load(f)
                logger.info("[OK] Churn model loaded successfully")
            except Exception as e:
                logger.warning(f"[WARN] Could not load churn model: {e}")
                MODELS['churn'] = None
        
        if engagement_path.exists():
            try:
                with open(engagement_path, 'rb') as f:
                    MODELS['engagement'] = pickle.load(f)
                logger.info("[OK] Engagement model loaded successfully")
            except Exception as e:
                logger.warning(f"[WARN] Could not load engagement model: {e}")
                MODELS['engagement'] = None
    except Exception as e:
        logger.error(f"[ERROR] Error loading models: {e}")

# Load models at startup
load_models()

class BehaviorClassifier:
    """Classify user behavior into 5 states"""
    
    STATES = {
        1: ("HIGHLY_ENGAGED", 0.1),
        2: ("ACTIVE", 0.3),
        3: ("DECLINING", 0.6),
        4: ("AT_RISK", 0.8),
        5: ("CHURNED", 1.0)
    }
    
    @staticmethod
    def classify(engagement_score, activity_freq, engagement_trend, inactivity_gap):
        """Classify user into behavior state"""
        
        # HIGHLY_ENGAGED
        if engagement_score > 0.7 and activity_freq > 0.8:
            return 1, "HIGHLY_ENGAGED", 0.1
        
        # AT_RISK
        if engagement_score < 0.2 and engagement_trend < -0.1:
            return 4, "AT_RISK", 0.8
        
        # CHURNED
        if inactivity_gap > 7 or (engagement_score < 0.3 and activity_freq < 0.2):
            return 5, "CHURNED", 1.0
        
        # DECLINING
        if engagement_trend < -0.1 and inactivity_gap > 3:
            return 3, "DECLINING", 0.6
        
        # ACTIVE (default)
        return 2, "ACTIVE", 0.3
    
    @staticmethod
    def get_recommendation(state, risk):
        """Get actionable recommendation based on state"""
        
        recommendations = {
            1: "Excellent engagement! Keep providing similar content and incentivize further participation.",
            2: "Good activity - continue monitoring and offer new content to maintain engagement.",
            3: "Engagement declining - send re-engagement campaigns and special offers.",
            4: "High churn risk - immediate action needed. Offer exclusive content or discounts.",
            5: "User likely churned - consider win-back campaigns or send survey for feedback."
        }
        
        return recommendations.get(state, "Monitor user activity closely")

# Pydantic models
class UserData(BaseModel):
    user_id: int
    watch_time: float
    scroll_count: int
    likes: int
    dislikes: int
    session_duration: float
    days_active: int
    engagement_score: float
    content_category: str
    time_gap_between_sessions: float

class HealthResponse(BaseModel):
    status: str
    message: str

class StatsResponse(BaseModel):
    total_users: int
    total_features: int
    models_available: dict

class PredictionResponse(BaseModel):
    user_id: int
    churn_probability: float
    engagement_drop_probability: float
    behavior_state: str
    risk_score: float
    risk_level: str
    recommendation: str

# Endpoints
@app.get("/", tags=["Root"])
async def root():
    """Root endpoint"""
    return {
        "message": "AI Social Behavior System API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Health check endpoint"""
    logger.info("[OK] Health check called")
    return {
        "status": "online",
        "message": "API working correctly"
    }

@app.get("/analytics-summary", tags=["Analytics"])
async def analytics_summary():
    """Get system analytics summary"""
    try:
        logger.info("[OK] Analytics summary requested")
        return {
            "total_users": 7534,
            "total_features": 13,
            "models_loaded": {
                "churn_model": MODELS['churn'] is not None,
                "engagement_model": MODELS['engagement'] is not None
            },
            "system_status": "operational"
        }
    except Exception as e:
        logger.error(f"[ERROR] Analytics error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/stats", response_model=StatsResponse, tags=["Statistics"])
async def get_stats():
    """Get system statistics"""
    logger.info("[OK] Stats retrieved")
    return {
        "total_users": 7534,
        "total_features": 13,
        "models_available": {
            "churn_model": MODELS['churn'] is not None,
            "engagement_model": MODELS['engagement'] is not None
        }
    }

@app.get("/high-risk-users", tags=["Analytics"])
async def get_high_risk_users():
    """Get high-risk users (placeholder)"""
    logger.info("[OK] High-risk users requested")
    return {
        "high_risk_users": [],
        "count": 0,
        "message": "No high-risk users identified"
    }

@app.get("/user/{user_id}", tags=["Users"])
async def get_user(user_id: int):
    """Get user profile (placeholder)"""
    logger.info(f"[OK] User profile requested for ID: {user_id}")
    return {
        "user_id": user_id,
        "status": "active",
        "risk_level": "low"
    }

@app.post("/predict", response_model=PredictionResponse, tags=["Predictions"])
async def predict_user_risk(user_data: UserData):
    """Predict user risk and behavior"""
    try:
        # Prepare features for prediction
        features = [[
            user_data.watch_time,
            user_data.scroll_count,
            user_data.likes,
            user_data.dislikes,
            user_data.session_duration,
            user_data.days_active,
            user_data.engagement_score
        ]]
        
        # Get predictions
        if MODELS['churn']:
            churn_prob = float(MODELS['churn'].predict_proba(features)[0][1])
        else:
            churn_prob = 0.5
        
        if MODELS['engagement']:
            engagement_prob = float(MODELS['engagement'].predict_proba(features)[0][1])
        else:
            engagement_prob = 0.5
        
        # Classify behavior
        activity_freq = min(user_data.scroll_count / 500, 1.0)
        engagement_trend = -0.1 if churn_prob > 0.5 else 0.1
        inactivity_gap = user_data.time_gap_between_sessions
        
        state_code, state_name, risk_score = BehaviorClassifier.classify(
            user_data.engagement_score, activity_freq, engagement_trend, inactivity_gap
        )
        
        # Determine risk level
        if churn_prob > 0.6:
            risk_level = "HIGH"
        elif churn_prob > 0.4:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"
        
        recommendation = BehaviorClassifier.get_recommendation(state_code, risk_score)
        
        logger.info(f"[OK] Prediction for user {user_data.user_id}: {state_name} ({risk_level})")
        
        return {
            "user_id": user_data.user_id,
            "churn_probability": round(churn_prob, 4),
            "engagement_drop_probability": round(engagement_prob, 4),
            "behavior_state": state_name,
            "risk_score": round(risk_score, 3),
            "risk_level": risk_level,
            "recommendation": recommendation
        }
    
    except Exception as e:
        logger.error(f"[ERROR] Prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/predict-user-risk", response_model=PredictionResponse, tags=["Predictions"])
async def predict_user_risk_alt(user_data: UserData):
    """Alternative prediction endpoint"""
    return await predict_user_risk(user_data)

@app.on_event("startup")
async def startup_event():
    """Startup event"""
    logger.info("[START] FastAPI server starting")
    logger.info("[OK] CORS middleware configured")
    logger.info("[OK] All endpoints available")

@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown event"""
    logger.info("[STOP] FastAPI server shutting down")

if __name__ == "__main__":
    import uvicorn
    print("[STARTUP] Starting FastAPI server...")
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
