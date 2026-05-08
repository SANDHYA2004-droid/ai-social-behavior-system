"""
AI Social Behavior System - Lightweight API using http.server
No external dependencies required beyond scikit-learn, pandas, numpy
"""

import http.server
import json
import logging
import pathlib
import pickle
import sys
import traceback
from urllib.parse import urlparse, parse_qs
import io

# Print startup message
print("[STARTUP] API starting up with CORS support", file=sys.stderr)

# Add parent to path for imports
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))

# Configure logging
LOG_DIR = pathlib.Path(r"D:\AI-Social-Behavior-System\logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_DIR / "api.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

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
                logger.info("[OK] Churn model loaded")
            except Exception as e:
                logger.warning(f"[WARN] Could not load churn model: {e}")
                MODELS['churn'] = None
        
        if engagement_path.exists():
            try:
                with open(engagement_path, 'rb') as f:
                    MODELS['engagement'] = pickle.load(f)
                logger.info("[OK] Engagement model loaded")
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

class APIHandler(http.server.BaseHTTPRequestHandler):
    """HTTP request handler for REST API"""
    
    def send_json_response(self, status_code, data):
        """Helper to send JSON response with CORS headers"""
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
    
    def do_OPTIONS(self):
        """Handle CORS preflight requests"""
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.send_header('Access-Control-Max-Age', '3600')
        self.end_headers()
    
    def do_GET(self):
        """Handle GET requests"""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/health':
            response = {
                "status": "healthy" if MODELS['churn'] and MODELS['engagement'] else "degraded",
                "models_loaded": bool(MODELS['churn'] and MODELS['engagement']),
                "version": "1.0.0"
            }
            response_body = json.dumps(response).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(response_body)))
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            self.wfile.write(response_body)
            logger.info(f"[OK] Health check: {response['status']}")
        
        elif parsed_path.path == '/stats':
            response = {
                "total_users": 7534,
                "total_features": 13,
                "models_available": {
                    "churn_model": MODELS['churn'] is not None,
                    "engagement_model": MODELS['engagement'] is not None
                }
            }
            response_body = json.dumps(response).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(response_body)))
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            self.wfile.write(response_body)
            logger.info("[OK] Stats retrieved")
        
        else:
            response_body = b'{"error": "Not found"}'
            self.send_response(404)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(response_body)))
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            self.wfile.write(response_body)
    
    def do_POST(self):
        """Handle POST requests"""
        parsed_path = urlparse(self.path)
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length).decode()
        
        if parsed_path.path == '/predict':
            try:
                data = json.loads(body)
                
                # Prepare features for prediction
                features = [
                    [data['watch_time'], data['scroll_count'], data['likes'],
                     data['dislikes'], data['session_duration'], data['days_active'],
                     data['engagement_score']]
                ]
                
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
                activity_freq = min(data['scroll_count'] / 500, 1.0)
                engagement_trend = -0.1 if churn_prob > 0.5 else 0.1
                inactivity_gap = data['time_gap_between_sessions']
                
                state_code, state_name, risk_score = BehaviorClassifier.classify(
                    data['engagement_score'], activity_freq, engagement_trend, inactivity_gap
                )
                
                # Determine risk level
                if churn_prob > 0.6:
                    risk_level = "HIGH"
                elif churn_prob > 0.4:
                    risk_level = "MEDIUM"
                else:
                    risk_level = "LOW"
                
                recommendation = BehaviorClassifier.get_recommendation(state_code, risk_score)
                
                response = {
                    "user_id": data['user_id'],
                    "churn_probability": round(churn_prob, 4),
                    "engagement_drop_probability": round(engagement_prob, 4),
                    "behavior_state": state_name,
                    "risk_score": round(risk_score, 3),
                    "risk_level": risk_level,
                    "recommendation": recommendation
                }
                
                response_body = json.dumps(response).encode()
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(response_body)))
                self.send_header('Access-Control-Allow-Origin', '*')
                self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
                self.send_header('Access-Control-Allow-Headers', 'Content-Type')
                self.end_headers()
                self.wfile.write(response_body)
                logger.info(f"[OK] Prediction for user {data['user_id']}: {state_name} ({risk_level})")
            
            except Exception as e:
                logger.error(f"[ERROR] Prediction error: {e}")
                error_response = json.dumps({"error": str(e)}).encode()
                self.send_response(400)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(error_response)))
                self.send_header('Access-Control-Allow-Origin', '*')
                self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
                self.send_header('Access-Control-Allow-Headers', 'Content-Type')
                self.end_headers()
                self.wfile.write(error_response)
        
        else:
            response_body = b'{"error": "Not found"}'
            self.send_response(404)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(response_body)))
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            self.wfile.write(response_body)
    
    def log_message(self, format, *args):
        """Suppress default logging"""
        pass

def run_server(host='0.0.0.0', port=8000):
    """Start the API server"""
    server = http.server.HTTPServer((host, port), APIHandler)
    logger.info(f"[START] Server starting on {host}:{port}")
    logger.info(f"        Health check: http://localhost:{port}/health")
    logger.info(f"        Predictions: POST http://localhost:{port}/predict")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        logger.info("[STOP] Server stopped")
        server.shutdown()

if __name__ == "__main__":
    run_server()

