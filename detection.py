# -*- coding: utf-8 -*-
"""
Detection Module
وحدة كشف السرقة والتحليل
"""
import cv2
import numpy as np
import shapely.geometry as geom
from ultralytics import YOLO
from config import MODEL_PATH, CONFIDENCE_THRESHOLD, VIDEO_WIDTH

class TheftDetector:
    """Handles person detection and theft analysis"""
    
    def __init__(self, model_path: str = None):
        """
        Initialize detector with YOLO model
        
        Args:
            model_path: Path to YOLO pose model
        """
        self.model = YOLO(model_path or MODEL_PATH)
        self.drawer_zone = None
        self.video_center = VIDEO_WIDTH // 2
    
    def set_drawer_zone(self, polygon: list):
        """
        Set the drawer/counter zone for monitoring
        
        Args:
            polygon: List of (x, y) points defining the zone
        """
        self.drawer_zone = polygon
    
    def point_in_polygon(self, point: tuple, polygon: list) -> bool:
        """
        Check if point is inside polygon
        
        Args:
            point: (x, y) coordinates
            polygon: List of (x, y) points
        
        Returns:
            True if point is inside polygon
        """
        if not polygon:
            return False
        poly = geom.Polygon(polygon)
        return poly.contains(geom.Point(point))
    
    def is_person_turned(self, keypoints) -> bool:
        """
        Check if person is turned around based on shoulder keypoints
        
        Args:
            keypoints: YOLO keypoints array
        
        Returns:
            True if person is turned
        """
        # Keypoint indices: 5=left_shoulder, 6=right_shoulder
        left_shoulder = keypoints[5]
        right_shoulder = keypoints[6]
        return (left_shoulder[0] - right_shoulder[0]) < 0
    
    def get_person_position(self, keypoints) -> str:
        """
        Determine if person is on left or right side
        
        Args:
            keypoints: YOLO keypoints array
        
        Returns:
            'seller' or 'customer'
        """
        left_shoulder = keypoints[5]
        right_shoulder = keypoints[6]
        center_x = (left_shoulder[0] + right_shoulder[0]) // 2
        return "seller" if center_x > self.video_center else "customer"
    
    def analyze_frame(self, frame):
        """
        Analyze a single frame for theft detection
        
        Args:
            frame: OpenCV image frame
        
        Returns:
            dict with detection results
        """
        results = {
            'seller_found': False,
            'seller_turned': False,
            'drawer_access': False,
            'alert': False,
            'persons': [],
            'keypoints_data': []
        }
        
        detections = self.model(frame, conf=CONFIDENCE_THRESHOLD, verbose=False)
        
        for detection in detections:
            if detection.keypoints is None:
                continue
            
            for kp in detection.keypoints.xy:
                # Get keypoints as integers
                left_shoulder = tuple(map(int, kp[5]))
                right_shoulder = tuple(map(int, kp[6]))
                left_wrist = tuple(map(int, kp[9]))
                right_wrist = tuple(map(int, kp[10]))
                
                # Determine person type
                person_type = self.get_person_position(kp)
                is_turned = self.is_person_turned(kp)
                
                person_data = {
                    'type': person_type,
                    'turned': is_turned,
                    'shoulders': (left_shoulder, right_shoulder),
                    'wrists': (left_wrist, right_wrist)
                }
                results['keypoints_data'].append(person_data)
                
                # Check seller status
                if person_type == "seller":
                    results['seller_found'] = True
                    results['seller_turned'] = is_turned
                
                # Check drawer access
                if person_type == "customer":
                    left_in_zone = self.point_in_polygon(left_wrist, self.drawer_zone)
                    right_in_zone = self.point_in_polygon(right_wrist, self.drawer_zone)
                    
                    if left_in_zone or right_in_zone:
                        results['drawer_access'] = True
        
        # Determine if alert needed
        results['alert'] = results['drawer_access'] and (
            results['seller_turned'] or not results['seller_found']
        )
        
        return results
    
    def draw_zone(self, frame, color=(0, 0, 255), thickness=2):
        """
        Draw the drawer zone on frame
        
        Args:
            frame: OpenCV image frame
            color: BGR color tuple
            thickness: Line thickness
        
        Returns:
            Frame with zone drawn
        """
        if self.drawer_zone:
            pts = np.array(self.drawer_zone, np.int32)
            cv2.polylines(frame, [pts], True, color, thickness)
        return frame
