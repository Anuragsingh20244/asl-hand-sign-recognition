"""
Configuration File for ASL Hand Sign Recognition System
Customize settings here
"""

# Application Settings
APP_CONFIG = {
    'window_title': 'ASL Hand Sign Recognition System',
    'window_width': 1200,
    'window_height': 800,
    'theme': 'default'  # Options: 'default', 'dark', 'light'
}

# Camera Settings
CAMERA_CONFIG = {
    'camera_index': 0,  # 0 for default webcam, 1 for external camera
    'frame_width': 640,
    'frame_height': 480,
    'fps': 30
}

# Hand Detection Settings
DETECTION_CONFIG = {
    'max_num_hands': 2,  # Maximum number of hands to detect
    'min_detection_confidence': 0.7,  # Higher = more accurate but slower (0.0 - 1.0)
    'min_tracking_confidence': 0.5,   # Higher = smoother tracking (0.0 - 1.0)
    'static_image_mode': False  # True for images, False for video
}

# Text-to-Speech Settings
TTS_CONFIG = {
    'rate': 150,  # Speed of speech (words per minute)
    'volume': 1.0,  # Volume level (0.0 - 1.0)
    'voice_index': 0  # Voice selection (0, 1, 2, etc.)
}

# Logging Settings
LOG_CONFIG = {
    'enable_text_logs': True,
    'enable_json_logs': True,
    'enable_video_recording': False,  # Set to True to record sessions
    'log_directory': 'logs',
    'recording_directory': 'recordings',
    'uploads_directory': 'uploaded_images'
}

# Sign Recognition Settings
SIGN_CONFIG = {
    'recognition_delay': 0.5,  # Seconds to wait before recognizing same sign again
    'confidence_threshold': 0.7,  # Minimum confidence for sign recognition
    'smoothing_frames': 3  # Number of frames to smooth recognition
}

# UI Customization
UI_CONFIG = {
    'show_hand_landmarks': True,  # Draw hand skeleton on video
    'show_fps': True,  # Show frames per second
    'show_confidence': True,  # Show detection confidence
    'notification_duration': 3000  # Duration of notifications in milliseconds
}

# Advanced Features
ADVANCED_CONFIG = {
    'enable_gesture_history': True,  # Keep history of recent gestures
    'history_size': 10,  # Number of recent gestures to remember
    'auto_save_interval': 300,  # Auto-save logs every N seconds (0 to disable)
    'multi_hand_mode': True  # Detect signs from multiple hands simultaneously
}

# File Upload Settings
UPLOAD_CONFIG = {
    'allowed_extensions': ['.jpg', '.jpeg', '.png', '.bmp', '.gif'],
    'max_file_size_mb': 10,  # Maximum file size for uploads in MB
    'image_processing_quality': 'high'  # Options: 'low', 'medium', 'high'
}

# Performance Settings
PERFORMANCE_CONFIG = {
    'enable_gpu': False,  # Use GPU acceleration if available
    'processing_threads': 2,  # Number of threads for processing
    'frame_skip': 0  # Skip N frames for faster processing (0 = no skip)
}

# Custom Sign Database
# Add your own custom signs here
CUSTOM_SIGNS = {
    # 'GESTURE_NAME': 'Display Text',
    # Example:
    # 'WAVE': 'Hello Wave',
    # 'POINT': 'Pointing',
}

# Color Themes (RGB values)
COLORS = {
    'default': {
        'background': (240, 240, 240),
        'text': (0, 0, 0),
        'accent': (0, 120, 215),
        'success': (0, 200, 83),
        'warning': (255, 185, 0),
        'error': (232, 17, 35)
    },
    'dark': {
        'background': (30, 30, 30),
        'text': (255, 255, 255),
        'accent': (0, 120, 215),
        'success': (0, 200, 83),
        'warning': (255, 185, 0),
        'error': (232, 17, 35)
    }
}

# Language Settings (for future multi-language support)
LANGUAGE_CONFIG = {
    'default_language': 'en-US',  # English (US)
    'available_languages': ['en-US', 'en-GB']
}

# Notification Messages
MESSAGES = {
    'welcome': 'Welcome to ASL Hand Sign Recognition System!',
    'camera_started': 'Webcam started successfully',
    'camera_stopped': 'Webcam stopped',
    'sign_detected': 'Sign detected: {}',
    'sentence_complete': 'Sentence complete!',
    'logs_saved': 'Logs saved successfully',
    'error_camera': 'Cannot access webcam',
    'error_file': 'Cannot read file'
}

# Keyboard Shortcuts (for future implementation)
SHORTCUTS = {
    'start_webcam': 'F1',
    'stop_webcam': 'F2',
    'add_to_sentence': 'Space',
    'clear_sentence': 'Ctrl+C',
    'speak_sentence': 'Ctrl+S',
    'upload_image': 'Ctrl+O'
}

# Export settings for web deployment
WEB_DEPLOYMENT = {
    'enable_api': False,
    'api_port': 5000,
    'api_host': '0.0.0.0',
    'cors_enabled': True,
    'max_requests_per_hour': 100
}

# Debug Settings
DEBUG_CONFIG = {
    'debug_mode': False,  # Enable detailed logging
    'show_processing_time': False,  # Show processing time for each frame
    'save_debug_images': False,  # Save processed images for debugging
    'verbose_logging': False  # Enable verbose console output
}

# Model Settings (for future ML model integration)
MODEL_CONFIG = {
    'model_type': 'mediapipe',  # Options: 'mediapipe', 'custom', 'tensorflow'
    'model_path': None,  # Path to custom model (if using custom model)
    'use_pretrained': True,
    'cache_models': True
}

"""
HOW TO USE THIS CONFIG FILE:

1. Import in your code:
   from config import CAMERA_CONFIG, DETECTION_CONFIG

2. Use settings:
   camera_index = CAMERA_CONFIG['camera_index']
   confidence = DETECTION_CONFIG['min_detection_confidence']

3. Modify settings:
   - Change values directly in this file
   - Or override in your code:
     CAMERA_CONFIG['camera_index'] = 1

4. Add custom signs:
   CUSTOM_SIGNS['MY_SIGN'] = 'My Custom Sign'
"""
