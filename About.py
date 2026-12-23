from PySide6.QtWidgets import QWidget, QLabel
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt


class AboutWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("About")
        self.setGeometry(550, 100, 480, 480)
        self.setFixedSize(480, 480)

        self.image_label = QLabel(self)
        self.image_label.setGeometry(0, 0, 480, 480)
        self.image_label.setScaledContents(True)
        pixmap = QPixmap("me.png")
        if pixmap.isNull():
            self.image_label.setText("No image")
        else:
            self.image_label.setPixmap(pixmap)

        title_label = QLabel("Files and Graphs Exercise", self.image_label)
        title_label.setGeometry(0, 0, 480, 60)
        title_label.setStyleSheet("color: white; font-size: 24px; font-weight: bold; background-color: #15233F;")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        info_panel = QLabel(self.image_label)
        info_panel.setGeometry(0, 345, 480, 135)
        info_panel.setStyleSheet("background-color: #0E1A30;")

        name_label = QLabel("Matan Chacham", info_panel)
        name_label.setGeometry(0, 10, 480, 30)
        name_label.setStyleSheet("color: white; font-size: 18px; font-weight: bold; background-color: #0E1A30;")
        name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        email_label = QLabel("matanchacham@gmail.com", info_panel)
        email_label.setGeometry(0, 42, 480, 25)
        email_label.setStyleSheet("color: white; font-size: 14px; background-color: #0E1A30;")
        email_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.linkedin_label = QLabel('<a href="https://www.linkedin.com/in/matan-chacham-249816457/" style="color: #FFD54F;">My LinkedIn page</a>', info_panel)
        self.linkedin_label.setGeometry(0, 70, 480, 25)
        self.linkedin_label.setStyleSheet("font-size: 14px; background-color: #0E1A30;")
        self.linkedin_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.linkedin_label.setOpenExternalLinks(True)

        self.github_label = QLabel('<a href="https://github.com/matanchacham/exe4-files-and-graphs" style="color: #FFD54F;">GitHub repository</a>', info_panel)
        self.github_label.setGeometry(0, 98, 480, 25)
        self.github_label.setStyleSheet("font-size: 14px; background-color: #0E1A30;")
        self.github_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.github_label.setOpenExternalLinks(True)