# -*- coding: utf-8 -*-
"""
GUI Module
واجهة المستخدم الرسومية
"""
import cv2
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import os
import time

from config import (
    BG_COLOR, FG_COLOR, ACCENT_COLOR, SUCCESS_COLOR, 
    WARNING_COLOR, DANGER_COLOR, VIDEO_WIDTH, VIDEO_HEIGHT,
    TELEGRAM_COOLDOWN
)
from detection import TheftDetector
from telegram_bot import TelegramNotifier
from video_utils import VideoRecorder, VideoFrameConverter


class TheftDetectionApp:
    """Main Application GUI for Theft Detection System"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("نظام كشف السرقة - Theft Detection System")
        self.root.geometry(f"{VIDEO_WIDTH + 40}x750")
        self.root.configure(bg=BG_COLOR)
        
        # Initialize components
        self.detector = TheftDetector()
        self.notifier = TelegramNotifier()
        self.recorder = VideoRecorder()
        self.converter = VideoFrameConverter()
        
        # State variables
        self.video_path = None
        self.cap = None
        self.current_polygon = []
        self.last_telegram_alert_time = 0
        
        # Setup UI
        self._setup_styles()
        self._create_welcome_screen()
        self._create_selection_screen()
        self._create_roi_screen()
        self._create_monitor_screen()
    
    def _setup_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TFrame", background=BG_COLOR)
        style.configure("TLabel", background=BG_COLOR, foreground=FG_COLOR, font=("Arial", 11))
        style.configure("Header.TLabel", font=("Helvetica", 24, "bold"), foreground=ACCENT_COLOR)
        style.configure("SubHeader.TLabel", font=("Arial", 12), foreground=FG_COLOR)
        style.configure("TButton", font=("Arial", 11, "bold"), borderwidth=0)
        style.configure("Start.TButton", background=SUCCESS_COLOR, foreground="white")
        style.configure("Browse.TButton", background=ACCENT_COLOR, foreground="white")
        style.configure("Next.TButton", background=WARNING_COLOR, foreground="black")
        style.configure("Analyze.TButton", background=SUCCESS_COLOR, foreground="white", font=("Arial", 12, "bold"))
    
    def _create_welcome_screen(self):
        """Create welcome/landing screen"""
        self.frame_welcome = ttk.Frame(self.root)
        self.frame_welcome.pack(fill="both", expand=True, padx=20, pady=20)
        
        ttk.Label(
            self.frame_welcome, 
            text="نظام كشف السرقة الذكي", 
            style="Header.TLabel"
        ).pack(pady=(40, 10))
        
        ttk.Label(
            self.frame_welcome,
            text="Real-Time Theft Detection System",
            style="SubHeader.TLabel"
        ).pack(pady=(0, 30))
        
        ttk.Button(
            self.frame_welcome, 
            text="ابدأ النظام", 
            style="Start.TButton",
            command=self._show_selection_screen
        ).pack(pady=30, ipadx=20, ipady=8)
    
    def _create_selection_screen(self):
        """Create video selection screen"""
        self.frame_selection = ttk.Frame(self.root)
        
        ttk.Label(
            self.frame_selection, 
            text="الخطوة 1: اختر فيديو المراقبة", 
            style="Header.TLabel"
        ).pack(pady=(30, 20))
        
        # File display
        file_frame = tk.Frame(self.frame_selection, bg="#333", bd=2, relief="sunken")
        file_frame.pack(pady=10, ipadx=10, ipady=5)
        
        self.lbl_video_name = tk.Label(
            file_frame, 
            text="لم يتم اختيار فيديو بعد", 
            bg="#333", fg="white", 
            font=("Arial", 10), 
            width=35
        )
        self.lbl_video_name.pack(pady=5)
        
        # Buttons
        ttk.Button(
            self.frame_selection, 
            text="اختيار من الجهاز", 
            style="Browse.TButton",
            command=self._browse_video
        ).pack(pady=10, ipadx=10, ipady=5)
        
        self.btn_next_roi = ttk.Button(
            self.frame_selection, 
            text="التالي: تحديد المنطقة", 
            state="disabled", 
            style="Next.TButton",
            command=self._load_roi_screen
        )
        self.btn_next_roi.pack(pady=10, ipadx=10, ipady=5)
    
    def _create_roi_screen(self):
        """Create ROI selection screen"""
        self.frame_roi = tk.Frame(self.root, bg=BG_COLOR)
        
        ttk.Label(
            self.frame_roi, 
            text="الخطوة 2: تحديد منطقة الدرج", 
            style="Header.TLabel"
        ).pack(pady=(15, 5))
        
        ttk.Label(
            self.frame_roi, 
            text="ارسم النقاط ثم اضغط 'تأكيد المنطقة'", 
            style="SubHeader.TLabel"
        ).pack(pady=2)
        
        self.lbl_points_count = tk.Label(
            self.frame_roi, 
            text="عدد النقاط المحددة: 0", 
            bg=BG_COLOR, 
            fg=WARNING_COLOR, 
            font=("Arial", 11, "bold")
        )
        self.lbl_points_count.pack(pady=2)
        
        # Canvas for ROI
        canvas_frame = tk.Frame(self.frame_roi, bg="black", bd=2, relief="ridge")
        canvas_frame.pack(pady=5)
        
        self.canvas_roi = tk.Canvas(
            canvas_frame, 
            width=VIDEO_WIDTH, 
            height=VIDEO_HEIGHT, 
            bg="black", 
            cursor="cross", 
            highlightthickness=0
        )
        self.canvas_roi.pack()
        self.canvas_roi.bind("<Button-1>", self._on_canvas_click)
        
        self.btn_confirm_roi = tk.Button(
            self.frame_roi, 
            text="تأكيد تحديد المنطقة", 
            state="disabled",
            bg=WARNING_COLOR, 
            fg="black", 
            font=("Arial", 11, "bold"),
            command=self._finish_drawing, 
            relief="flat", 
            padx=15, 
            pady=3
        )
        self.btn_confirm_roi.pack(pady=8)
        
        self.btn_analyze = ttk.Button(
            self.frame_roi, 
            text="بدء التحليل والمراقبة", 
            state="hidden", 
            style="Analyze.TButton",
            command=self._start_analysis
        )
        self.btn_analyze.pack(pady=5, ipadx=15, ipady=8)
    
    def _create_monitor_screen(self):
        """Create monitoring screen"""
        self.frame_monitor = tk.Frame(self.root, bg=BG_COLOR)
        
        # Video display
        video_container = tk.Frame(self.frame_monitor, bg="black", bd=4, relief="flat")
        video_container.pack(pady=10)
        
        self.canvas_monitor = tk.Canvas(
            video_container, 
            width=VIDEO_WIDTH, 
            height=VIDEO_HEIGHT, 
            bg="black", 
            highlightthickness=0
        )
        self.canvas_monitor.pack()
        
        # Dashboard
        self.dashboard_frame = tk.Frame(self.frame_monitor, bg="#2b2b2b", bd=1, relief="raised")
        self.dashboard_frame.pack(fill="x", padx=10, pady=5, ipady=5)
        
        # Seller status
        seller_frame = tk.Frame(self.dashboard_frame, bg="#2b2b2b")
        seller_frame.pack(side="left", padx=10)
        tk.Label(
            seller_frame, 
            text="حالة البائع:", 
            font=("Arial", 10, "bold"), 
            bg="#2b2b2b", 
            fg="#aaa"
        ).pack(anchor="w")
        self.lbl_seller_status = tk.Label(
            seller_frame, 
            text="جاري البحث...", 
            font=("Arial", 13, "bold"), 
            bg="#2b2b2b", 
            fg="white"
        )
        self.lbl_seller_status.pack(anchor="w")
        
        # Drawer status
        drawer_frame = tk.Frame(self.dashboard_frame, bg="#2b2b2b")
        drawer_frame.pack(side="left", padx=10)
        tk.Label(
            drawer_frame, 
            text="نشاط الدرج:", 
            font=("Arial", 10, "bold"), 
            bg="#2b2b2b", 
            fg="#aaa"
        ).pack(anchor="w")
        self.lbl_drawer_status = tk.Label(
            drawer_frame, 
            text="آمن", 
            font=("
