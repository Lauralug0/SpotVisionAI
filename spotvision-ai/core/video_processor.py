import cv2

class VideoProcessor:
    def __init__(self, video_path: str):
        self.video_path = video_path

    def frames(self):
        cap = cv2.VideoCapture(self.video_path)

        frame_id = 0
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame_id += 1
            yield frame_id, frame

        cap.release()