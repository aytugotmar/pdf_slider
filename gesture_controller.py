import cv2
import mediapipe as mp
import pyautogui
import numpy as np
from collections import deque
import time

class GestureController:
    def __init__(self):

        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.6,
            min_tracking_confidence=0.6
        )

        self.mp_draw = mp.solutions.drawing_utils

        self.finger_positions = deque(maxlen=15)

        self.last_scroll_time = 0
        self.scroll_cooldown = 0.08

        self.last_swipe_time = 0
        self.swipe_cooldown = 0.6

        self.last_message = ""
        self.message_time = 0
        self.message_duration = 1.2

        # Kamera
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        pyautogui.FAILSAFE = True

    def is_only_index_finger_up(self, hand_landmarks):

        index_up = hand_landmarks.landmark[8].y < hand_landmarks.landmark[6].y
        middle_down = hand_landmarks.landmark[12].y > hand_landmarks.landmark[10].y
        ring_down = hand_landmarks.landmark[16].y > hand_landmarks.landmark[14].y
        pinky_down = hand_landmarks.landmark[20].y > hand_landmarks.landmark[18].y

        return index_up and middle_down and ring_down and pinky_down

    def get_index_position(self, hand_landmarks, frame_shape):
        h, w, _ = frame_shape
        index_tip = hand_landmarks.landmark[8]
        return int(index_tip.x * w), int(index_tip.y * h)

    def detect_vertical_scroll(self, positions):

        if len(positions) < 8:
            return None

        delta_y = positions[-1][1] - positions[0][1]
        delta_x = abs(positions[-1][0] - positions[0][0])

        if abs(delta_y) > 25 and abs(delta_y) > delta_x * 1.5:
            return "up" if delta_y < 0 else "down"

        return None

    def detect_horizontal_swipe(self, positions):

        if len(positions) < 8:
            return None

        delta_x = positions[-1][0] - positions[0][0]
        delta_y = abs(positions[-1][1] - positions[0][1])

        if abs(delta_x) > 80 and abs(delta_x) > delta_y * 1.8:
            return "right" if delta_x > 0 else "left"

        return None

    def run(self):

        print("🎮 Gesture Controller Başladı")

        screen_w, screen_h = pyautogui.size()

        window_name = "Gesture Controller"
        cv2.namedWindow(window_name, cv2.WINDOW_AUTOSIZE)

        moved = False

        while True:
            success, frame = self.cap.read()
            if not success:
                continue

            frame = cv2.flip(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            results = self.hands.process(rgb)
            current_time = time.time()

            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:

                    self.mp_draw.draw_landmarks(
                        frame,
                        hand_landmarks,
                        self.mp_hands.HAND_CONNECTIONS
                    )

                    if self.is_only_index_finger_up(hand_landmarks):

                        pos = self.get_index_position(hand_landmarks, frame.shape)
                        self.finger_positions.append(pos)

                        cv2.circle(frame, pos, 8, (0,255,255), -1)
                        cv2.putText(frame, "ACTIVE", (10,30),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

                        swipe = self.detect_horizontal_swipe(self.finger_positions)

                        if swipe and (current_time - self.last_swipe_time) > self.swipe_cooldown:

                            if swipe == "right":
                                pyautogui.press("right")
                                print("➡️ Sonraki")
                            else:
                                pyautogui.press("left")
                                print("⬅️ Önceki")

                            self.last_swipe_time = current_time
                            self.finger_positions.clear()

                        scroll = self.detect_vertical_scroll(self.finger_positions)

                        if scroll and (current_time - self.last_scroll_time) > self.scroll_cooldown:

                            if scroll == "up":
                                pyautogui.scroll(5)
                                print("⬆️ Scroll Up")
                            else:
                                pyautogui.scroll(-5)
                                print("⬇️ Scroll Down")

                            self.last_scroll_time = current_time

                    else:
                        self.finger_positions.clear()
                        cv2.putText(frame, "Waiting", (10,30),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,165,255), 2)

            else:
                cv2.putText(frame, "No Hand", (10,30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)

            # Küçük pencere için preview oluştur
            preview = cv2.resize(frame, (280, 210))

            cv2.imshow(window_name, preview)

            # Pencere ilk frame’den sonra sağ üste taşınır
            if not moved:
                cv2.moveWindow(window_name, screen_w - 300, 50)
                moved = True

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        self.cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    GestureController().run()
