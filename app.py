import cv2
from flask import Flask, Response

app = Flask(__name__)

# 카메라 열기 (1번 장치 사용)
cap = cv2.VideoCapture(1)

def generate_frames():
    while True:
        success, frame = cap.read()
        if not success:
            break

        # 프레임 크기 조정
        frame = cv2.resize(frame, (320, 240))

        # JPEG 인코딩
        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            continue
        frame_bytes = buffer.tobytes()

        # multipart/x-mixed-replace 형식으로 스트리밍
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/video')
def video():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    # 0.0.0.0 → 같은 네트워크의 다른 기기에서도 접속 가능
    app.run(host="0.0.0.0", port=5000, debug=False)