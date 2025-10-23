#!/usr/bin/env python3
"""
WSGI entry point for production deployment
"""
import os
import sys
import logging

sys.path.insert(0, os.path.dirname(__file__))

from backend.app import app
from backend.database import init_db
from backend.scheduler import start_refresh_system

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info("Initializing application...")
engine = init_db()
logger.info("Database initialized")

scheduler = None
if os.environ.get('WERKZEUG_RUN_MAIN') != 'true':
    scheduler = start_refresh_system(engine)
    logger.info("Scheduler started")

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False, threaded=True)
