#!/usr/bin/env python3
"""
XERAUDITRON Form Validation Backend Server
A comprehensive form validation and website analysis tool
"""

import os
import sys
import logging
from datetime import datetime

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('xerauditron_backend.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

def check_dependencies():
    """Check if all required dependencies are installed"""
    required_packages = [
        'flask',
        'flask_cors', 
        'requests',
        'bs4',
        'lxml'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        logger.error(f"Missing required packages: {', '.join(missing_packages)}")
        logger.info("Please install missing packages using:")
        logger.info("pip install -r requirements_backend.txt")
        return False
    
    return True

def main():
    """Main function to start the backend server"""
    logger.info("=" * 60)
    logger.info("🚀 XERAUDITRON Form Validation Backend Server")
    logger.info("=" * 60)
    logger.info(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Check dependencies
    if not check_dependencies():
        logger.error("❌ Dependency check failed. Exiting.")
        sys.exit(1)
    
    logger.info("✅ All dependencies are installed")
    
    try:
        # Import and start the Flask app
        from app import app
        
        logger.info("📍 Available API Endpoints:")
        logger.info("  POST /api/form-validation - Enhanced form validation")
        logger.info("  POST /api/analyze - Main analysis")
        logger.info("  POST /api/quick-links - Quick links extraction")
        logger.info("  POST /api/analyze-all-links - Deep analysis")
        logger.info("  POST /api/export/<format> - Export results")
        logger.info("  GET  /api/health - Health check")
        logger.info("")
        logger.info("🌐 Server will be available at: http://localhost:5000")
        logger.info("📊 API documentation: http://localhost:5000/api/health")
        logger.info("")
        logger.info("Press Ctrl+C to stop the server")
        logger.info("=" * 60)
        
        # Start the Flask development server
        app.run(
            debug=True,
            host='0.0.0.0',
            port=5000,
            threaded=True
        )
        
    except KeyboardInterrupt:
        logger.info("")
        logger.info("🛑 Server stopped by user")
    except Exception as e:
        logger.error(f"❌ Failed to start server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 