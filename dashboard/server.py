"""
Simple HTTP server for serving the dashboard
No external dependencies required
"""

import http.server
import socketserver
import logging
import pathlib
import webbrowser
import threading
import time

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(message)s'
)
logger = logging.getLogger(__name__)

DASHBOARD_DIR = pathlib.Path(__file__).parent
PORT = 8502

class DashboardHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DASHBOARD_DIR, **kwargs)
    
    def log_message(self, format, *args):
        """Override to use our logger"""
        logger.info(format % args)

def run_server():
    """Start the dashboard server"""
    with socketserver.TCPServer(("", PORT), DashboardHandler) as httpd:
        logger.info(f"[START] Dashboard server starting on port {PORT}")
        logger.info(f"        Open: http://localhost:{PORT}")
        
        # Auto-open browser
        def open_browser():
            time.sleep(2)  # Give server time to start
            try:
                webbrowser.open(f'http://localhost:{PORT}')
                logger.info("[OK] Browser opened")
            except:
                pass
        
        browser_thread = threading.Thread(target=open_browser, daemon=True)
        browser_thread.start()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            logger.info("[STOP] Dashboard stopped")

if __name__ == "__main__":
    run_server()
