# -*- coding: utf-8 -*-
"""
Main Entry Point
نقطة الدخول الرئيسية لنظام كشف السرقة
"""
import tkinter as tk
from gui import TheftDetectionApp
from config import validate_telegram_config

if __name__ == "__main__":
    print("=" * 50)
    print("Real-Time Theft Detection System")
    print("نظام كشف السرقة بالوقت الفعلي")
    print("=" * 50)
    
    # Check Telegram configuration
    validate_telegram_config()
    
    # Create and run application
    root = tk.Tk()
    app = TheftDetectionApp(root)
    root.mainloop()
