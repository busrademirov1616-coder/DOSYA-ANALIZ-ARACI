import sys
import os
import hashlib
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QPushButton, QTableWidget, QTableWidgetItem, QFileDialog, QLabel)

class Adliarac(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DOSYA ANALİZ ARACI")
        self.resize(800, 900)

        # Ana Yerleşim (Layout)
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)
        self.central_widget.setStyleSheet("background-color: #f5f5f5;")

        # Buton ve Bilgi Etiketi
        self.info_label = QLabel("Analiz etmek için bir klasör seçin.")
        self.layout.addWidget(self.info_label)

        self.btn_open = QPushButton("Klasör Tara / İncele")
        self.btn_open.clicked.connect(self.dosyatarama)
        self.layout.addWidget(self.btn_open)

        # Tablo Yapısı
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Dosya Adı", "Boyut (KB)", "SHA-256 Hash"])
        self.layout.addWidget(self.table)
       

    def hashhesapla(self, filepath):
        sha256_hash = hashlib.sha256()
        try:
            with open(filepath, "rb") as f:
                for byte_block in iter(lambda: f.read(4096), b""):
                    sha256_hash.update(byte_block)
            return sha256_hash.hexdigest()
        except:
            return "erişim yok"

    def dosyatarama(self):
        folder_path = QFileDialog.getExistingDirectory(self, "Klasör Seç")
        if folder_path:
            self.info_label.setText(f"İncelenen Dizin: {folder_path}")
            files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
            
            self.table.setRowCount(len(files))
            
            for row, file_name in enumerate(files):
                full_path = os.path.join(folder_path, file_name)
                size = os.path.getsize(full_path) // 1024 
                file_hash = self.hashhesapla(full_path)

                self.table.setItem(row, 0, QTableWidgetItem(file_name))
                self.table.setItem(row, 1, QTableWidgetItem(str(size)))
                self.table.setItem(row, 2, QTableWidgetItem(file_hash))
                self.table.setWordWrap(False)
                self.table.setColumnWidth(0, 250)
                self.table.setColumnWidth(1, 120)
                self.table.setColumnWidth(2, 520)
                



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Adliarac()
    window.show()
    sys.exit(app.exec())