import os

import numpy as np

from PySide6.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QFileDialog,
                               QVBoxLayout, QHBoxLayout)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure
from About import AboutWindow


class IceCreamWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.temperatures = []
        self.revenues = []

        self.about_window = AboutWindow()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Ice Cream Sales")
        self.setGeometry(100, 100, 800, 620)

        self.title = QLabel("Ice Cream Revenue vs Temperature")
        self.title.setObjectName("title")

        self.load_button = QPushButton("Load File")
        self.load_button.clicked.connect(self.load_clicked)

        self.file_label = QLabel("No file selected")
        self.file_label.setObjectName("fileLabel")

        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.ax = self.figure.add_subplot(1, 1, 1)
        self.toolbar = NavigationToolbar2QT(self.canvas, self)

        self.about_button = QPushButton("About")
        self.about_button.setObjectName("aboutButton")
        self.about_button.clicked.connect(self.about_clicked)

        top_layout = QHBoxLayout()
        top_layout.addWidget(self.load_button)
        top_layout.addWidget(self.file_label, 1)
        top_layout.addWidget(self.about_button)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title)
        main_layout.addLayout(top_layout)
        main_layout.addWidget(self.toolbar)
        main_layout.addWidget(self.canvas)
        self.setLayout(main_layout)

    def load_clicked(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Select data file", "", "CSV files (*.csv)")
        if file_name == "":
            return
        self.file_label.setText(os.path.basename(file_name))

        with open(file_name, 'r') as f:
            next(f)
            for line in f:
                temperature, revenue = line.strip().split(',')
                self.temperatures.append(float(temperature))
                self.revenues.append(int(revenue))
        self.draw_graph()

    def draw_graph(self):
        self.ax.clear()

        self.ax.scatter(self.temperatures, self.revenues, s=1)
        self.ax.spines['top'].set_visible(False)
        self.ax.spines['right'].set_visible(False)
        self.ax.set_title('Ice Cream Revenue vs Temperature')
        self.ax.set_xlabel('Temperature (°C)')
        self.ax.set_ylabel('Revenue ($)')

        coefficients = np.polyfit(self.temperatures, self.revenues, 1)

        line_function = np.poly1d(coefficients)
        line_x = np.linspace(min(self.temperatures), max(self.temperatures), 100)
        line_y = line_function(line_x)
        self.ax.plot(line_x, line_y, color='red', label='Trend Line')
        self.ax.text(0.05, 0.92,
                     f'y = {coefficients[0]:.2f}x + {coefficients[1]:.2f}',
                     transform=self.ax.transAxes, color='red', fontsize=12)
        self.ax.legend(loc='lower right')

        self.figure.tight_layout()
        self.canvas.draw()

    def about_clicked(self):
        self.about_window.show()

    def closeEvent(self, event):
        self.about_window.close()


if __name__ == "__main__":
    app = QApplication()

    with open("style.qss") as f:
        app.setStyleSheet(f.read())

    window = IceCreamWindow()
    window.show()
    app.exec()