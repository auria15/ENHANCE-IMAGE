
import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QFileDialog
)
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt


class EnhanceImage(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("ENHANCE IMAGE")
        self.resize(1200, 750)

        self.setStyleSheet("""
            QMainWindow {
                background: #17191f;
                color: white;
            }
            QLabel {
                color: white;
                font-size: 15px;
            }
            QPushButton {
                background: #303541;
                color: white;
                border: none;
                padding: 12px;
                border-radius: 7px;
            }
            QPushButton:hover {
                background: #46536a;
            }
        """)

        main = QWidget()
        self.setCentralWidget(main)

        layout = QVBoxLayout(main)

        title = QLabel("ENHANCE IMAGE")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 28px; font-weight: bold;")

        self.preview = QLabel("IMPORT IMAGE")
        self.preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview.setMinimumSize(700, 450)
        self.preview.setStyleSheet(
            "background: #222630; border-radius: 12px;"
        )

        buttons = QHBoxLayout()

        import_btn = QPushButton("Import Image")
        import_btn.clicked.connect(self.import_image)

        export_btn = QPushButton("Export Image")
        export_btn.clicked.connect(self.export_image)

        buttons.addWidget(import_btn)
        buttons.addWidget(export_btn)

        layout.addWidget(title)
        layout.addWidget(self.preview)
        layout.addLayout(buttons)

        self.image_path = ""

    def import_image(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Open Image", "",
            "Images (*.png *.jpg *.jpeg *.bmp *.webp)"
        )
        if path:
            self.image_path = path
            pixmap = QPixmap(path)
            self.preview.setPixmap(
                pixmap.scaled(
                    self.preview.size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

    def export_image(self):
        if not self.image_path:
            return

        path, _ = QFileDialog.getSaveFileName(
            self, "Save Image", "enhanced.png",
            "PNG (*.png);;JPEG (*.jpg)"
        )
        if path:
            QPixmap(self.image_path).save(path)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = EnhanceImage()
    window.show()
    sys.exit(app.exec())
