import cv2
import mediapipe as mp
import numpy as np
import pyttsx3
import json
import os
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import threading
import queue
import math

class HandSignRecognizer:
    def __init__(self):
        
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5
        )
        self.mp_draw = mp.solutions.drawing_utils
        
        
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)
        
        
        self.recognized_signs = []
        self.current_sentence = []
        
        
        self.base_dir = Path(__file__).parent
        self.logs_dir = self.base_dir / "logs"
        self.recordings_dir = self.base_dir / "recordings"
        self.uploads_dir = self.base_dir / "uploaded_images"
        
        for directory in [self.logs_dir, self.recordings_dir, self.uploads_dir]:
            directory.mkdir(exist_ok=True)
        
        
        self.last_sign = None
        self.sign_confidence = 0
        
    def calculate_distance(self, point1, point2):
        """Calculate Euclidean distance between two points"""
        return math.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)
    
    def is_finger_extended(self, landmarks, finger_tip_id, finger_pip_id):
        """Check if a finger is extended"""
        tip = landmarks[finger_tip_id]
        pip = landmarks[finger_pip_id]
        return tip[1] < pip[1]
    
    def recognize_sign_from_landmarks(self, hand_landmarks):
        """Enhanced sign recognition with better algorithms"""
        
        
        landmarks = []
        for landmark in hand_landmarks.landmark:
            landmarks.append([landmark.x, landmark.y, landmark.z])
        
        landmarks = np.array(landmarks)
        
        
        wrist = landmarks[0]
        thumb_tip = landmarks[4]
        thumb_ip = landmarks[3]
        thumb_mcp = landmarks[2]
        index_tip = landmarks[8]
        index_pip = landmarks[6]
        index_mcp = landmarks[5]
        middle_tip = landmarks[12]
        middle_pip = landmarks[10]
        ring_tip = landmarks[16]
        ring_pip = landmarks[14]
        pinky_tip = landmarks[20]
        pinky_pip = landmarks[18]
        
        
        thumb_extended = thumb_tip[0] > thumb_ip[0] if wrist[0] < 0.5 else thumb_tip[0] < thumb_ip[0]
        index_extended = self.is_finger_extended(landmarks, 8, 6)
        middle_extended = self.is_finger_extended(landmarks, 12, 10)
        ring_extended = self.is_finger_extended(landmarks, 16, 14)
        pinky_extended = self.is_finger_extended(landmarks, 20, 18)
        
        
        fingers_up = sum([thumb_extended, index_extended, middle_extended, ring_extended, pinky_extended])
        
       
        thumb_index_dist = self.calculate_distance(thumb_tip, index_tip)
        index_middle_dist = self.calculate_distance(index_tip, middle_tip)
        thumb_middle_dist = self.calculate_distance(thumb_tip, middle_tip)
        
        
        
        
        if not index_extended and not middle_extended and not ring_extended and not pinky_extended and thumb_extended:
            if thumb_tip[1] > index_mcp[1]:
                return "A"
        
        
        if index_extended and middle_extended and ring_extended and pinky_extended and not thumb_extended:
            if index_middle_dist < 0.1:
                return "B"
        
        
        if not index_extended and not middle_extended and not ring_extended and not pinky_extended:
            if thumb_index_dist > 0.15 and thumb_index_dist < 0.35:
                return "C"
        
        
        if index_extended and not middle_extended and not ring_extended and not pinky_extended:
            if thumb_middle_dist < 0.1:
                return "D"
        
        
        if fingers_up == 0 or (fingers_up == 1 and thumb_extended and thumb_tip[1] > wrist[1]):
            return "E"
        
        
        if middle_extended and ring_extended and pinky_extended:
            if thumb_index_dist < 0.08:
                return "F"
        
        
        if index_extended and not middle_extended and not ring_extended and not pinky_extended:
            if abs(index_tip[0] - thumb_tip[0]) > 0.15:
                return "G"
        
       
        if index_extended and middle_extended and not ring_extended and not pinky_extended:
            if abs(index_tip[1] - middle_tip[1]) < 0.05 and index_middle_dist < 0.08:
                return "H"
        
        
        if pinky_extended and not index_extended and not middle_extended and not ring_extended:
            return "I"
        
        
        if index_extended and middle_extended and not ring_extended and not pinky_extended:
            if thumb_tip[1] < index_mcp[1] and index_middle_dist > 0.08:
                return "K"
        
        
        if thumb_extended and index_extended and not middle_extended and not ring_extended and not pinky_extended:
            if abs(thumb_tip[1] - index_tip[1]) > 0.15:
                return "L"
        
        
        if not index_extended and not middle_extended and not ring_extended:
            if pinky_extended and thumb_tip[1] > index_mcp[1]:
                return "M"
        
        
        if not index_extended and not middle_extended:
            if ring_extended and pinky_extended and thumb_tip[1] > index_mcp[1]:
                return "N"
        
        
        if thumb_index_dist < 0.08 and fingers_up <= 2:
            return "O"
        

        if index_extended and not middle_extended and not ring_extended and not pinky_extended:
            if index_tip[1] > wrist[1] and thumb_extended:
                return "P"
        
        
        if thumb_extended and index_extended and fingers_up == 2:
            if index_tip[1] > wrist[1]:
                return "Q"
        
        
        if index_extended and middle_extended and not ring_extended and not pinky_extended:
            if index_middle_dist < 0.04:
                return "R"
        
        
        if not index_extended and not middle_extended and not ring_extended and not pinky_extended:
            if thumb_tip[1] < index_mcp[1]:
                return "S"
        
        
        if not index_extended and not middle_extended and not ring_extended and not pinky_extended:
            if thumb_tip[0] > index_mcp[0] and thumb_tip[1] > wrist[1]:
                return "T"
        
        
        if index_extended and middle_extended and not ring_extended and not pinky_extended:
            if index_middle_dist < 0.08 and not thumb_extended:
                return "U"
        
        
        if index_extended and middle_extended and not ring_extended and not pinky_extended:
            if index_middle_dist > 0.1 and index_middle_dist < 0.2:
                return "V"
        
        
        if index_extended and middle_extended and ring_extended and not pinky_extended:
            if not thumb_extended:
                return "W"
        
        
        if not middle_extended and not ring_extended and not pinky_extended:
            if index_tip[1] > index_pip[1] and index_tip[1] < wrist[1]:
                return "X"
        
        
        if thumb_extended and pinky_extended and not index_extended and not middle_extended and not ring_extended:
            return "Y"
        
        
        if index_extended and not middle_extended and fingers_up == 1:
            if index_tip[1] < wrist[1]:
                return "Z"
        
    
    def detect_hand_sign(self, image):
        
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = self.hands.process(image_rgb)
        
        detected_sign = None
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
            
                self.mp_draw.draw_landmarks(
                    image, 
                    hand_landmarks, 
                    self.mp_hands.HAND_CONNECTIONS,
                    self.mp_draw.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2),
                    self.mp_draw.DrawingSpec(color=(255, 0, 255), thickness=2)
                )
                
                
                detected_sign = self.recognize_sign_from_landmarks(hand_landmarks)
                
                
                if detected_sign:
                    cv2.putText(image, f"Sign: {detected_sign}", (10, 30), 
                              cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        return image, detected_sign
    
    def speak_sentence(self, sentence):
        
        if sentence:
            text = ' '.join(sentence)
            print(f"Speaking: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
    
    def save_log(self, recognized_signs, sentence):
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        date_str = datetime.now().strftime("%Y-%m-%d")
        
        log_file = self.logs_dir / f"recognized_signs_{date_str}.txt"
        
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"\n{'='*60}\n")
            f.write(f"Timestamp: {timestamp}\n")
            f.write(f"Recognized Signs: {', '.join(recognized_signs)}\n")
            f.write(f"Complete Sentence: {' '.join(sentence)}\n")
            f.write(f"{'='*60}\n")
        
        json_log = self.logs_dir / "session_history.json"
        
        session_data = {
            'timestamp': timestamp,
            'recognized_signs': recognized_signs,
            'sentence': ' '.join(sentence)
        }
        
        if json_log.exists():
            with open(json_log, 'r') as f:
                history = json.load(f)
        else:
            history = []
        
        history.append(session_data)
        
        with open(json_log, 'w') as f:
            json.dump(history, f, indent=2)
        
        print(f"✓ Logs saved")


class HandSignGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("ASL Hand Sign Recognition - Dark Theme")
        self.root.geometry("1400x900")
        
        
        self.bg_color = "#1e1e1e"
        self.fg_color = "#ffffff"
        self.accent_color = "#007acc"
        self.button_bg = "#2d2d2d"
        self.button_active = "#3e3e3e"
        self.text_bg = "#252526"
        
        self.root.configure(bg=self.bg_color)
        
        
        self.recognizer = HandSignRecognizer()
        
        
        self.cap = None
        self.is_recording = False
        
        
        self.current_sentence = []
        
        
        self.setup_gui()
        
    def setup_gui(self):
        
        
        
        title_frame = tk.Frame(self.root, bg=self.bg_color)
        title_frame.pack(pady=15)
        
        tk.Label(
            title_frame, 
            text="ASL Hand Sign Recognition",
            font=("Arial", 24, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        ).pack()
        
        tk.Label(
            title_frame,
            text="Enhanced Recognition • Dark Theme",
            font=("Arial", 10),
            bg=self.bg_color,
            fg="#888888"
        ).pack()
        
       
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        
        left_frame = tk.Frame(main_frame, bg=self.bg_color)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
       
        video_border = tk.Frame(left_frame, bg="#3e3e3e", bd=2)
        video_border.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.video_label = tk.Label(
            video_border,
            text="Camera Feed\n\nClick 'Start Webcam'",
            bg=self.text_bg,
            fg="#888888",
            font=("Arial", 14)
        )
        self.video_label.pack(fill=tk.BOTH, expand=True)
        
        
        control_frame = tk.Frame(left_frame, bg=self.bg_color)
        control_frame.pack(pady=15)
        
        btn_style = {
            'font': ("Arial", 10, "bold"),
            'bg': self.button_bg,
            'fg': self.fg_color,
            'activebackground': self.button_active,
            'activeforeground': self.fg_color,
            'bd': 0,
            'padx': 20,
            'pady': 10,
            'cursor': 'hand2'
        }
        
        self.start_btn = tk.Button(
            control_frame,
            text="▶ Start Webcam",
            command=self.start_webcam,
            **btn_style
        )
        self.start_btn.pack(side=tk.LEFT, padx=5)
        
        self.stop_btn = tk.Button(
            control_frame,
            text="⏹ Stop",
            command=self.stop_webcam,
            state=tk.DISABLED,
            **btn_style
        )
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            control_frame,
            text="📁 Upload",
            command=self.upload_single_image,
            **btn_style
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            control_frame,
            text="📂 Batch",
            command=self.upload_batch_images,
            **btn_style
        ).pack(side=tk.LEFT, padx=5)
        
    
        right_frame = tk.Frame(main_frame, bg=self.bg_color, width=350)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(20, 0))
        right_frame.pack_propagate(False)
        
        
        sign_frame = tk.Frame(right_frame, bg=self.text_bg)
        sign_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(
            sign_frame,
            text="Current Sign:",
            font=("Arial", 11, "bold"),
            bg=self.text_bg,
            fg=self.fg_color
        ).pack(pady=(10, 5))
        
        self.current_sign_label = tk.Label(
            sign_frame,
            text="None",
            font=("Arial", 28, "bold"),
            bg=self.text_bg,
            fg=self.accent_color
        )
        self.current_sign_label.pack(pady=(5, 15))
        
        
        sentence_frame = tk.Frame(right_frame, bg=self.text_bg)
        sentence_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        tk.Label(
            sentence_frame,
            text="Sentence:",
            font=("Arial", 11, "bold"),
            bg=self.text_bg,
            fg=self.fg_color
        ).pack(pady=(10, 5))
        
        self.sentence_text = tk.Text(
            sentence_frame,
            height=6,
            width=35,
            wrap=tk.WORD,
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Arial", 12),
            bd=0
        )
        self.sentence_text.pack(pady=5, padx=10, fill=tk.BOTH, expand=True)
        
        
        btn_frame = tk.Frame(sentence_frame, bg=self.text_bg)
        btn_frame.pack(pady=10)
        
        small_btn = btn_style.copy()
        small_btn['font'] = ("Arial", 9, "bold")
        small_btn['padx'] = 15
        small_btn['pady'] = 8
        
        tk.Button(
            btn_frame,
            text="➕ Add",
            command=self.add_to_sentence,
            **small_btn
        ).pack(side=tk.LEFT, padx=3)
        
        tk.Button(
            btn_frame,
            text="🗑 Clear",
            command=self.clear_sentence,
            **small_btn
        ).pack(side=tk.LEFT, padx=3)
        
        tk.Button(
            btn_frame,
            text="🔊 Speak",
            command=self.speak_sentence,
            **small_btn
        ).pack(side=tk.LEFT, padx=3)
        
        # Reference
        ref_frame = tk.Frame(right_frame, bg=self.text_bg)
        ref_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        tk.Label(
            ref_frame,
            text="Quick Reference:",
            font=("Arial", 11, "bold"),
            bg=self.text_bg,
            fg=self.fg_color
        ).pack(pady=(10, 5))
        
        ref_text = tk.Text(
            ref_frame,
            height=12,
            wrap=tk.WORD,
            bg=self.bg_color,
            fg="#888888",
            font=("Arial", 9),
            bd=0
        )
        ref_text.pack(pady=5, padx=10, fill=tk.BOTH, expand=True)
                
        ref_text.insert('1.0', """ASL ALPHABET: A-Z
        Fingerspelling & Signs
        """)
        ref_text.config(state=tk.DISABLED)
        
        
        self.status_label = tk.Label(
            self.root,
            text="Ready",
            bg=self.button_bg,
            fg=self.fg_color,
            anchor=tk.W,
            font=("Arial", 9),
            padx=10,
            pady=5
        )
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)
        
    def start_webcam(self):
        """Start webcam"""
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            messagebox.showerror("Error", "Cannot access webcam!")
            return
        
        self.is_recording = True
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.status_label.config(text="Webcam Active")
        
        self.video_thread = threading.Thread(target=self.video_loop, daemon=True)
        self.video_thread.start()
        
    def video_loop(self):
        
        while self.is_recording:
            ret, frame = self.cap.read()
            if ret:
                frame = cv2.flip(frame, 1)
                frame, detected_sign = self.recognizer.detect_hand_sign(frame)
                
                if detected_sign:
                    self.root.after(0, self.update_current_sign, detected_sign)
                
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame = cv2.resize(frame, (800, 600))
                
                img = Image.fromarray(frame)
                imgtk = ImageTk.PhotoImage(image=img)
                
                self.root.after(0, self.update_video_label, imgtk)
    
    def update_video_label(self, imgtk):
        
        self.video_label.imgtk = imgtk
        self.video_label.configure(image=imgtk)
    
    def update_current_sign(self, sign):
        
        self.current_sign_label.config(text=sign)
    
    def stop_webcam(self):
        
        self.is_recording = False
        if self.cap:
            self.cap.release()
        
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.status_label.config(text="Stopped")
        self.video_label.config(image='', text="Camera Feed\n\nClick 'Start Webcam'")
    
    def upload_single_image(self):
        
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
        )
        
        if file_path:
            self.process_image(file_path)
    
    def upload_batch_images(self):
        
        
        file_paths = filedialog.askopenfilenames(
            title="Select Images",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
        )
        
        if file_paths:
            detected_signs = []
            for file_path in file_paths:
                sign = self.process_image(file_path, show=False)
                if sign:
                    detected_signs.append(sign)
            
            self.current_sentence.extend(detected_signs)
            self.update_sentence_display()
            
            messagebox.showinfo(
                "Complete",
                f"Processed {len(file_paths)} images"
            )
    
    def process_image(self, file_path, show=True):
        
        image = cv2.imread(file_path)
        if image is None:
            messagebox.showerror("Error", "Cannot read image!")
            return None
        
        processed_image, detected_sign = self.recognizer.detect_hand_sign(image)
        
        if show:
            processed_image = cv2.cvtColor(processed_image, cv2.COLOR_BGR2RGB)
            processed_image = cv2.resize(processed_image, (800, 600))
            
            img = Image.fromarray(processed_image)
            imgtk = ImageTk.PhotoImage(image=img)
            
            self.video_label.imgtk = imgtk
            self.video_label.configure(image=imgtk)
            
            if detected_sign:
                self.current_sign_label.config(text=detected_sign)
        
        return detected_sign
    
    def add_to_sentence(self):
        
        current_sign = self.current_sign_label.cget("text")
        if current_sign and current_sign != "None":
            self.current_sentence.append(current_sign)
            self.update_sentence_display()
    
    def clear_sentence(self):
       
        self.current_sentence = []
        self.update_sentence_display()
    
    def update_sentence_display(self):
        
        self.sentence_text.config(state=tk.NORMAL)
        self.sentence_text.delete('1.0', tk.END)
        self.sentence_text.insert('1.0', ' '.join(self.current_sentence))
        self.sentence_text.config(state=tk.DISABLED)
    
    def speak_sentence(self):
        
        
        if self.current_sentence:
            self.recognizer.save_log(self.current_sentence, self.current_sentence)
            
            speak_thread = threading.Thread(
                target=self.recognizer.speak_sentence,
                args=(self.current_sentence,),
                daemon=True
            )
            speak_thread.start()
            
            self.status_label.config(text="Speaking...")
        else:
            messagebox.showwarning("Warning", "No sentence!")
    
    def on_closing(self):
        
        self.stop_webcam()
        self.root.destroy()


def main():
    root = tk.Tk()
    app = HandSignGUI(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()