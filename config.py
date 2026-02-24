# -*- coding: utf-8 -*-
"""
Configuration Settings
إعدادات نظام كشف السرقة
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ===================== Project Paths =====================
BASE_DIR = Path(__file__).parent.absolute()
MODEL_PATH = os.getenv('MODEL_PATH', str(BASE_DIR / 'yolo11m-pose.pt'))
SAVE_DIR = str(BASE_DIR / 'robbery_clips')

# Create directories
os.makedirs(SAVE_DIR, exist_ok=True)

# ===================== Telegram Settings =====================
BOT_TOKEN = os.getenv('BOT_TOKEN', '')
CHAT_ID = os.getenv('CHAT_ID', '')

# ===================== Detection Settings =====================
CONFIDENCE_THRESHOLD = 0.55
TELEGRAM_COOLDOWN = 30  # seconds between alerts
RECORD_FRAMES = 60  # frames to record after detection

# ===================== Video Settings =====================
VIDEO_WIDTH = 480
VIDEO_HEIGHT = 360
VIDEO_FPS = 20.0

# ===================== UI Colors =====================
BG_COLOR = "#1e1e1e"
FG_COLOR = "#ffffff"
ACCENT_COLOR = "#007bff"
SUCCESS_COLOR = "#28a745"
WARNING_COLOR = "#ffc107"
DANGER_COLOR = "#dc3545"

# ===================== Validation =====================
def validate_telegram_config():
    """Validate Telegram configuration"""
    if not BOT_TOKEN or BOT_TOKEN == 'your_bot_token_here':
        print("Warning: BOT_TOKEN not configured!")
        return False
    if not CHAT_ID or CHAT_ID == 'your_chat_id_here':
        print("Warning: CHAT_ID not configured!")
        return False
    return True
