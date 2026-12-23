import os
import sys
import subprocess

import numpy as np

from PySide6.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QSpinBox,
                               QTableWidget, QTableWidgetItem, QFileDialog,
                               QVBoxLayout, QHBoxLayout)
from About import AboutWindow


class GradesWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.student_ids = []
        self.original_grades = []
        self.corrected_grades = []
        self.selected_file = ''
        self.about_window = AboutWindow()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Grades Correction")
        self.setGeometry(100, 100, 520, 640)

        self.title = QLabel("Grades Correction")
        self.title.setObjectName("title")

        self.load_button = QPushButton("Load Students File")
        self.load_button.clicked.connect(self.load_clicked)

        self.file_label = QLabel("No file selected")
        self.file_label.setObjectName("fileLabel")

        self.table = QTableWidget(50, 3)
        self.table.setHorizontalHeaderLabels(["ID", "Original Grades", "Corrected Grades"])
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setColumnWidth(0, 160)
        self.table.setColumnWidth(1, 150)

        self.stats_label = QLabel("Load a file to see the statistics")
        self.stats_label.setObjectName("statsLabel")

        self.bonus_label = QLabel("Correction points (press Enter):")
        self.bonus_input = QSpinBox()
        self.bonus_input.setRange(0, 100)
        self.bonus_input.lineEdit().returnPressed.connect(self.bonus_entered)

        self.update_button = QPushButton("File Update")
        self.update_button.clicked.connect(self.update_file_clicked)

        self.about_button = QPushButton("About")
        self.about_button.setObjectName("aboutButton")
        self.about_button.clicked.connect(self.about_clicked)

        top_layout = QHBoxLayout()
        top_layout.addWidget(self.load_button)
        top_layout.addWidget(self.file_label, 1)

        bonus_layout = QHBoxLayout()
        bonus_layout.addWidget(self.bonus_label)
        bonus_layout.addWidget(self.bonus_input)
        bonus_layout.addStretch()

        bottom_layout = QHBoxLayout()
        bottom_layout.addWidget(self.update_button)
        bottom_layout.addStretch()
        bottom_layout.addWidget(self.about_button)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title)
        main_layout.addLayout(top_layout)
        main_layout.addWidget(self.table)
        main_layout.addWidget(self.stats_label)
        main_layout.addLayout(bonus_layout)
        main_layout.addLayout(bottom_layout)
        self.setLayout(main_layout)

    def load_clicked(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Select students file", "", "CSV files (*.csv)")
        if file_name == "":
            return
        self.file_label.setText(os.path.basename(file_name))

        self.selected_file = file_name
        with open(self.selected_file, 'r') as f:
            next(f)
            for line in f:
                student_id, grade = line.strip().split(',')
                self.student_ids.append(student_id)
                self.original_grades.append(int(grade))
                self.corrected_grades.append(int(grade))
        self.update_table()

    def update_table(self):
        self.table.clearContents()
        for row in range(len(self.student_ids)):
            self.table.setItem(row, 0, QTableWidgetItem(str(self.student_ids[row])))
            self.table.setItem(row, 1, QTableWidgetItem(str(self.original_grades[row])))
            self.table.setItem(row, 2, QTableWidgetItem(str(self.corrected_grades[row])))
        self.update_stats()

    def update_stats(self):
        if len(self.original_grades) == 0:
            return

        original_mean = np.mean(self.original_grades)
        original_median = np.median(self.original_grades)
        original_std = np.std(self.original_grades)

        corrected_mean = np.mean(self.corrected_grades)
        corrected_median = np.median(self.corrected_grades)
        corrected_std = np.std(self.corrected_grades)

        self.stats_label.setText(
            f"Original:   mean {original_mean:.1f} | median {original_median:.1f} | std {original_std:.1f}\n"
            f"Corrected: mean {corrected_mean:.1f} | median {corrected_median:.1f} | std {corrected_std:.1f}")

    def bonus_entered(self):
        bonus = self.bonus_input.value()

        for row in range(len(self.original_grades)):
            new_grade = self.original_grades[row] + bonus
            if new_grade > 100:
                self.corrected_grades[row] = 100
            else:
                self.corrected_grades[row] = new_grade
        self.update_table()

    def update_file_clicked(self):
        with open(self.selected_file, 'r') as f:
            header = next(f)

        with open(self.selected_file, 'w') as f:
            f.write(header)
            for row in range(len(self.student_ids)):
                f.write(f"{self.student_ids[row]},{self.corrected_grades[row]}\n")

        self.open_file(self.selected_file)

    def open_file(self, path):
        if sys.platform.startswith("win"):
            os.startfile(path)
        elif sys.platform == "darwin":
            subprocess.call(["open", path])
        else:
            subprocess.call(["xdg-open", path])

    def about_clicked(self):
        self.about_window.show()

    def closeEvent(self, event):
        self.about_window.close()


if __name__ == "__main__":
    app = QApplication()

    with open("style.qss") as f:
        app.setStyleSheet(f.read())

    window = GradesWindow()
    window.show()
    app.exec()