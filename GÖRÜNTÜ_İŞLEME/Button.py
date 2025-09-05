from PyQt5.QtWidgets import QLabel, QMainWindow, QApplication, QVBoxLayout, QWidget, QMenuBar, QAction, QFileDialog
from PyQt5.QtGui import QPixmap, QImage
from PyQt5.QtWidgets import QPushButton

from PyQt5.QtCore import Qt
import sys
import cv2
import numpy as np
import os
print("Çalışma dizini:", os.getcwd())
import cv2
import os


dosya_yolu = r"C:\Users\Cennet Nur\PycharmProjects\test.jpg"

if os.path.exists(dosya_yolu):
    print("✅ Dosya bulundu:", dosya_yolu)
else:
    print("❌ Dosya bulunamadı! Yolu kontrol et.")

class Odev1Penceresi(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ödev 1 - Görüntü Yükleme")
        self.setGeometry(150, 150, 500, 400)
        layout = QVBoxLayout()

        self.image_label = QLabel("Görüntü yüklenmedi.")
        self.image_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.image_label)

        self.load_image_button = QPushButton("Görüntü Yükle")
        self.load_image_button.setStyleSheet("background-color: green; color: white; font-size: 14px; font-weight: bold;")
        self.load_image_button.clicked.connect(self.goruntu_yukle)
        layout.addWidget(self.load_image_button)

        self.setLayout(layout)

    def goruntu_yukle(self):
        self.dosya_yolu, _ = QFileDialog.getOpenFileName(self, "Görüntü Seç", "", "Resim Dosyaları (*.png *.jpg *.jpeg *.bmp)")
        if self.dosya_yolu:
            self.image = cv2.imread(self.dosya_yolu)
            self.show_image(self.image)

    def show_image(self, img):
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        qimg = QImage(img.data, img.shape[1], img.shape[0], img.shape[1] * 3, QImage.Format_RGB888)
        self.image_label.setPixmap(QPixmap.fromImage(qimg).scaled(400, 300, Qt.KeepAspectRatio))

class Odev2Penceresi(Odev1Penceresi):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ödev 2 - Filtre Uygulama")

        self.gray_button = QPushButton("Gri Tonlama")
        self.gray_button.setStyleSheet("background-color: blue; color: white; font-size: 14px; font-weight: bold;")
        self.gray_button.clicked.connect(self.gri_tonlama)
        self.layout().addWidget(self.gray_button)

    def gri_tonlama(self):
        if hasattr(self, 'image'):
            gray_image = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
            self.show_image(gray_image)

class Odev3Penceresi(Odev1Penceresi):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ödev 3 - Kenar Algılama")

        self.canny_button = QPushButton("Kenar Algılama (Canny)")
        self.canny_button.setStyleSheet("background-color: blue; color: white; font-size: 14px; font-weight: bold;")
        self.canny_button.clicked.connect(self.kenar_algilama)
        self.layout().addWidget(self.canny_button)

    def kenar_algilama(self):
        if hasattr(self, 'image'):
            edges = cv2.Canny(self.image, 100, 200)
            self.show_image(edges)

class Odev4Penceresi(Odev1Penceresi):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ödev 4 - Histogram Gösterme")

        self.histogram_button = QPushButton("Histogram Göster")
        self.histogram_button.setStyleSheet("background-color: blue; color: white; font-size: 14px; font-weight: bold;")
        self.histogram_button.clicked.connect(self.histogram_goster)
        self.layout().addWidget(self.histogram_button)

    def histogram_goster(self):
        if hasattr(self, 'image'):
            plt.figure("Histogram")
            plt.hist(self.image.ravel(), bins=256, range=[0,256], color='black')
            plt.xlabel("Piksel Değeri")
            plt.ylabel("Frekans")
            plt.title("Görüntü Histogramı")
            plt.show()

class Odev5Penceresi(Odev1Penceresi):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ödev 5 - Döndürme ve Aynalama")

        self.rotate_button = QPushButton("90° Döndür")
        self.rotate_button.setStyleSheet("background-color: blue; color: white; font-size: 14px; font-weight: bold;")
        self.rotate_button.clicked.connect(self.dondur)
        self.layout().addWidget(self.rotate_button)

        self.mirror_button = QPushButton("Aynalama")
        self.mirror_button.setStyleSheet("background-color: blue; color: white; font-size: 14px; font-weight: bold;")
        self.mirror_button.clicked.connect(self.ayna_yansit)
        self.layout().addWidget(self.mirror_button)

    def dondur(self):
        if hasattr(self, 'image'):
            self.image = cv2.rotate(self.image, cv2.ROTATE_90_CLOCKWISE)
            self.show_image(self.image)

    def ayna_yansit(self):
        if hasattr(self, 'image'):
            self.image = cv2.flip(self.image, 1)
            self.show_image(self.image)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dijital Görüntü İşleme Uygulaması")
        self.setGeometry(100, 100, 600, 400)

        central_widget = QWidget()
        layout = QVBoxLayout()

        central_widget.setStyleSheet("background-color: #B2DF8A;")

        menu_bar = self.menuBar()
        dosya_menu = menu_bar.addMenu("DOSYA")
        exit_action = QAction("Çıkış", self)
        exit_action.triggered.connect(self.close)
        dosya_menu.addAction(exit_action)

        odevler_menu = menu_bar.addMenu("MENÜ")
        odev1_action = QAction("Ödev 1: Görüntü Yükleme", self)
        odev1_action.triggered.connect(self.ac_odev1)
        odevler_menu.addAction(odev1_action)

        odev2_action = QAction("Ödev 2: Filtre Uygulama", self)
        odev2_action.triggered.connect(self.ac_odev2)
        odevler_menu.addAction(odev2_action)

        odev3_action = QAction("Ödev 3: Kenar Algılama", self)
        odev3_action.triggered.connect(self.ac_odev3)
        odevler_menu.addAction(odev3_action)

        odev4_action = QAction("Ödev 4: Histogram Gösterme", self)
        odev4_action.triggered.connect(self.ac_odev4)
        odevler_menu.addAction(odev4_action)

        odev5_action = QAction("Ödev 5: Döndürme ve Aynalama", self)
        odev5_action.triggered.connect(self.ac_odev5)
        odevler_menu.addAction(odev5_action)

        self.title1_label = QLabel("Dijital Görüntü İşleme")
        self.title1_label.setStyleSheet("font-size: 25px; font-weight: bold;")
        self.title1_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.title1_label)
        self.title_label = QLabel("Cennet Nur Bayar<br>Öğrenci No: 221229041")
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setStyleSheet("font-size: 15px; font-weight: bold;")

        layout.addWidget(self.title_label)

        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    def ac_odev1(self):
        self.odev1_penceresi = Odev1Penceresi()
        self.odev1_penceresi.show()

    def ac_odev2(self):
        self.odev2_penceresi = Odev2Penceresi()
        self.odev2_penceresi.show()

    def ac_odev3(self):
        self.odev3_penceresi = Odev3Penceresi()
        self.odev3_penceresi.show()

    def ac_odev4(self):
        self.odev4_penceresi = Odev4Penceresi()
        self.odev4_penceresi.show()

    def ac_odev5(self):
        self.odev5_penceresi = Odev5Penceresi()
        self.odev5_penceresi.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
