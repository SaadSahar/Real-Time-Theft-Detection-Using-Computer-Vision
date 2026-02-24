# -*- coding: utf-8 -*-
"""
Video Utilities Module
وحدة أدوات الفيديو
"""
import cv2
import os
from datetime import datetime
from config import SAVE_DIR, VIDEO_WIDTH, VIDEO_HEIGHT, VIDEO_FPS, RECORD_FRAMES

class VideoRecorder:
    """Handles video recording for incidents"""
    
    def __init__(self, save_dir: str = None):
        """
        Initialize video recorder
        
        Args:
            save_dir: Directory to save recordings
        """
        self.save_dir = save_dir or SAVE_DIR
        self.is_recording = False
        self.out_writer = None
        self.frames_left = 0
        
        # Ensure save directory exists
        os.makedirs(self.save_dir, exist_ok=True)
    
    def start_recording(self, prefix: str = "theft") -> str:
        """
        Start recording video
        
        Args:
            prefix: Filename prefix
        
        Returns:
            Output file path
        """
        if self.is_recording:
            return None
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{prefix}_{timestamp}.avi"
        output_path = os.path.join(self.save_dir, filename)
        
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        self.out_writer = cv2.VideoWriter(
            output_path, fourcc, VIDEO_FPS, 
            (VIDEO_WIDTH, VIDEO_HEIGHT)
        )
        
        self.frames_left = RECORD_FRAMES
        self.is_recording = True
        print(f"Started recording: {output_path}")
        
        return output_path
    
    def write_frame(self, frame):
        """
        Write frame to video
        
        Args:
            frame: OpenCV image frame
        """
        if self.is_recording and self.out_writer:
            self.out_writer.write(frame)
            self.frames_left -= 1
            
            if self.frames_left <= 0:
                self.stop_recording()
    
    def stop_recording(self):
        """Stop recording and save video"""
        if self.out_writer:
            self.out_writer.release()
            self.out_writer = None
        self.is_recording = False
        print("Recording stopped")


class VideoFrameConverter:
    """Handles frame conversion for display"""
    
    @staticmethod
    def cv_to_tk(frame):
        """
        Convert OpenCV frame to Tkinter PhotoImage
        
        Args:
            frame: OpenCV BGR image
        
        Returns:
            PIL ImageTk.PhotoImage
        """
        from PIL import Image, ImageTk
        
        rgb_image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(rgb_image)
        return ImageTk.PhotoImage(image=img)
    
    @staticmethod
    def resize_frame(frame, width: int = None, height: int = None):
        """
        Resize frame to specified dimensions
        
        Args:
            frame: OpenCV image frame
            width: Target width
            height: Target height
        
        Returns:
            Resized frame
        """
        width = width or VIDEO_WIDTH
        height = height or VIDEO_HEIGHT
        return cv2.resize(frame, (width, height))
