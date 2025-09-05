
from PyQt5.QtWidgets import QLabel, QWidget, QPushButton, QFileDialog, QVBoxLayout, QApplication, QComboBox, QInputDialog, QHBoxLayout
from PyQt5.QtGui import QImage, QPixmap, QColor
from PyQt5.QtCore import Qt
import sys
import math

def get_pixel_color(img, x, y):
    x = max(0, min(x, img.width() - 1))
    y = max(0, min(y, img.height() - 1))
    color = QColor(img.pixel(x, y))
    return color.red(), color.green(), color.blue()

def cubic_kernel(t, a=-0.5):
    t = abs(t)
    if t <= 1:
        return (a + 2) * t**3 - (a + 3) * t**2 + 1
    elif t < 2:
        return a * t**3 - 5*a * t**2 + 8*a * t - 4*a
    else:
        return 0

class InterpolationApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Interpolasyon ve Görüntü İşlemleri")
        self.setGeometry(100, 100, 700, 500)
        layout = QVBoxLayout()
        self.setStyleSheet("background-color: #F0F8FF;")

        self.label = QLabel("Görüntü Yüklenmedi.")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("border: 2px solid gray; background-color: white;")
        layout.addWidget(self.label)

        self.interpolation_box = QComboBox()
        self.interpolation_box.addItems(["Average", "Bilinear", "Bicubic"])
        layout.addWidget(self.interpolation_box)

        btn_layout = QHBoxLayout()

        self.load_btn = QPushButton("Görüntü Yükle")
        self.load_btn.clicked.connect(self.load_image)
        self.load_btn.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold;")
        btn_layout.addWidget(self.load_btn)

        self.enlarge_btn = QPushButton("Büyüt")
        self.enlarge_btn.clicked.connect(lambda: self.scale_image("enlarge"))
        self.enlarge_btn.setStyleSheet("background-color: #2196F3; color: white;")
        btn_layout.addWidget(self.enlarge_btn)

        self.shrink_btn = QPushButton("Küçült")
        self.shrink_btn.clicked.connect(lambda: self.scale_image("shrink"))
        self.shrink_btn.setStyleSheet("background-color: #FF9800; color: white;")
        btn_layout.addWidget(self.shrink_btn)

        self.zoom_in_btn = QPushButton("Zoom In")
        self.zoom_in_btn.clicked.connect(lambda: self.scale_image("zoom_in"))
        self.zoom_in_btn.setStyleSheet("background-color: #9C27B0; color: white;")
        btn_layout.addWidget(self.zoom_in_btn)

        self.zoom_out_btn = QPushButton("Zoom Out")
        self.zoom_out_btn.clicked.connect(lambda: self.scale_image("zoom_out"))
        self.zoom_out_btn.setStyleSheet("background-color: #673AB7; color: white;")
        btn_layout.addWidget(self.zoom_out_btn)

        self.rotate_btn = QPushButton("Döndür")
        self.rotate_btn.clicked.connect(self.rotate_image)
        self.rotate_btn.setStyleSheet("background-color: #f44336; color: white;")
        btn_layout.addWidget(self.rotate_btn)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

    def load_image(self):
        path, _ = QFileDialog.getOpenFileName(self, "Görüntü Seç", "", "Görüntü (*.png *.jpg *.bmp *.jpeg)")
        if path:
            self.image = QImage(path)
            self.show_image(self.image)

    def show_image(self, img):
        self.label.setPixmap(QPixmap.fromImage(img).scaled(600, 400, Qt.KeepAspectRatio))

    def scale_image(self, mode):
        if hasattr(self, 'image'):
            if mode in ["enlarge", "shrink"]:
                factor, ok = QInputDialog.getDouble(self, "Faktör", "Faktör girin:", 2.0 if mode=="enlarge" else 0.5, 0.1, 10.0, 2)
                if not ok:
                    return
            elif mode == "zoom_in":
                factor = 1.5
            elif mode == "zoom_out":
                factor = 0.7
            else:
                factor = 1.0

            method = self.interpolation_box.currentText()
            if method == "Average":
                result = self.average(self.image, factor)
            elif method == "Bilinear":
                result = self.bilinear(self.image, factor)
            else:
                result = self.bicubic(self.image, factor)
            self.image = result
            self.show_image(result)

    def rotate_image(self):
        if hasattr(self, 'image'):
            angle, ok = QInputDialog.getDouble(self, "Döndürme Açısı", "Açı girin:", 45.0, -360.0, 360.0, 1)
            if not ok:
                return

            angle_rad = math.radians(angle)
            sin_a = math.sin(angle_rad)
            cos_a = math.cos(angle_rad)

            w, h = self.image.width(), self.image.height()
            new_img = QImage(w, h, QImage.Format_RGB32)
            cx, cy = w // 2, h // 2

            for i in range(w):
                for j in range(h):
                    x = i - cx
                    y = j - cy
                    src_x = int(cos_a * x + sin_a * y + cx)
                    src_y = int(-sin_a * x + cos_a * y + cy)

                    if 0 <= src_x < w and 0 <= src_y < h:
                        r, g, b = get_pixel_color(self.image, src_x, src_y)
                        new_img.setPixel(i, j, QColor(r, g, b).rgb())
                    else:
                        new_img.setPixel(i, j, QColor(0, 0, 0).rgb())

            self.image = new_img
            self.show_image(new_img)

    def average(self, img, scale):
        w, h = img.width(), img.height()
        new_w, new_h = int(w * scale), int(h * scale)
        result = QImage(new_w, new_h, QImage.Format_RGB32)
        for i in range(new_w):
            for j in range(new_h):
                src_x = int(i / scale)
                src_y = int(j / scale)
                r, g, b = get_pixel_color(img, src_x, src_y)
                result.setPixel(i, j, QColor(r, g, b).rgb())
        return result

    def bilinear(self, img, scale):
        w, h = img.width(), img.height()
        new_w, new_h = int(w * scale), int(h * scale)
        result = QImage(new_w, new_h, QImage.Format_RGB32)
        for i in range(new_w):
            for j in range(new_h):
                x = i / scale
                y = j / scale
                x0, y0 = int(x), int(y)
                x1, y1 = min(x0 + 1, w - 1), min(y0 + 1, h - 1)
                dx, dy = x - x0, y - y0

                color = []
                for c in range(3):
                    c00 = get_pixel_color(img, x0, y0)[c]
                    c10 = get_pixel_color(img, x1, y0)[c]
                    c01 = get_pixel_color(img, x0, y1)[c]
                    c11 = get_pixel_color(img, x1, y1)[c]
                    top = c00 * (1 - dx) + c10 * dx
                    bottom = c01 * (1 - dx) + c11 * dx
                    value = top * (1 - dy) + bottom * dy
                    color.append(int(min(max(value, 0), 255)))
                result.setPixel(i, j, QColor(*color).rgb())
        return result

    def bicubic(self, img, scale):
        w, h = img.width(), img.height()
        new_w, new_h = int(w * scale), int(h * scale)
        result = QImage(new_w, new_h, QImage.Format_RGB32)
        for i in range(new_w):
            for j in range(new_h):
                x = i / scale
                y = j / scale
                x_int = int(x)
                y_int = int(y)

                color = [0.0, 0.0, 0.0]
                for m in range(-1, 3):
                    for n in range(-1, 3):
                        xm = min(max(x_int + m, 0), w - 1)
                        yn = min(max(y_int + n, 0), h - 1)
                        w_m = cubic_kernel(x - (x_int + m))
                        w_n = cubic_kernel(y - (y_int + n))
                        r, g, b = get_pixel_color(img, xm, yn)
                        color[0] += r * w_m * w_n
                        color[1] += g * w_m * w_n
                        color[2] += b * w_m * w_n

                final_color = [int(min(max(c, 0), 255)) for c in color]
                result.setPixel(i, j, QColor(*final_color).rgb())
        return result

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = InterpolationApp()
    win.show()
    sys.exit(app.exec_())
