#Nama: Azizah Indriani Putri
#Nim: F1D02310041
#Kelas: D

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QComboBox, QPushButton, QVBoxLayout,
    QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QShortcut, QKeySequence


class Calculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("🧮 Kalkulator")
        self.setFixedWidth(350)

        layout = QVBoxLayout()
        layout.setSpacing(10)

        # INPUT 1
        self.label1 = QLabel("Angka Pertama")
        self.input1 = QLineEdit()
        self.input1.setPlaceholderText("Masukkan angka")
        self.input1.textChanged.connect(self.validate_input)

        # OPERASI
        self.label_op = QLabel("Operasi")
        self.combo = QComboBox()
        self.combo.addItems(["+ Tambah", "- Kurang", "× Kali", "÷ Bagi"])

        # INPUT 2
        self.label2 = QLabel("Angka Kedua")
        self.input2 = QLineEdit()
        self.input2.setPlaceholderText("Masukkan angka")
        self.input2.textChanged.connect(self.validate_input)

        # ERROR
        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: red; font-size:12px;")

        # BUTTON HITUNG
        self.btn_hitung = QPushButton("Hitung (Enter)")
        self.btn_hitung.setEnabled(False)
        self.btn_hitung.clicked.connect(self.hitung)

        # BUTTON CLEAR
        self.btn_clear = QPushButton("Clear (Esc)")
        self.btn_clear.clicked.connect(self.clear)

        # OUTPUT
        self.output = QLabel("Hasil: —")
        self.output.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.label1)
        layout.addWidget(self.input1)

        layout.addWidget(self.label_op)
        layout.addWidget(self.combo)

        layout.addWidget(self.label2)
        layout.addWidget(self.input2)

        layout.addWidget(self.error_label)
        layout.addWidget(self.btn_hitung)
        layout.addWidget(self.btn_clear)
        layout.addWidget(self.output)

        self.setLayout(layout)

        # STYLE SHEET
        self.setStyleSheet("""
        QWidget{
            background-color:#f2f2f2;
            font-family:Segoe UI;
            font-size:14px;
        }

        QLineEdit{
            padding:6px;
            border:2px solid #bfbfbf;
            border-radius:5px;
            background:white;
        }

        QLineEdit:focus{
            border:2px solid #4a90e2;
        }

        QComboBox{
            padding:6px;
            border:2px solid #bfbfbf;
            border-radius:5px;
            background:white;
        }

        QPushButton{
            padding:8px;
            border-radius:6px;
            font-weight:bold;
        }

        QPushButton:disabled{
            background-color:#bfbfbf;
            color:white;
        }

        QPushButton#clearBtn{
            background-color:#e74c3c;
            color:white;
        }

        QLabel#hasil{
            background:#e6e6e6;
            padding:10px;
            border-radius:6px;
        }
        """)

        self.btn_clear.setObjectName("clearBtn")
        self.output.setObjectName("hasil")

        # SHORTCUT
        QShortcut(QKeySequence("Return"), self, self.hitung)
        QShortcut(QKeySequence("Escape"), self, self.clear)

    # VALIDASI
    def validate_input(self):
        valid = True
        self.error_label.setText("")

        try:
            float(self.input1.text())
            self.input1.setStyleSheet("")
        except:
            if self.input1.text() != "":
                self.input1.setStyleSheet("border:2px solid red")
                self.error_label.setText("⚠ Input harus berupa angka")
                valid = False

        try:
            float(self.input2.text())
            self.input2.setStyleSheet("")
        except:
            if self.input2.text() != "":
                self.input2.setStyleSheet("border:2px solid red")
                self.error_label.setText("⚠ Input harus berupa angka")
                valid = False

        if self.input1.text() == "" or self.input2.text() == "":
            valid = False

        self.btn_hitung.setEnabled(valid)

    # HITUNG
    def hitung(self):
        try:
            a = float(self.input1.text())
            b = float(self.input2.text())
        except:
            return

        op = self.combo.currentText()

        if "+ Tambah" in op:
            hasil = a + b
        elif "- Kurang" in op:
            hasil = a - b
        elif "× Kali" in op:
            hasil = a * b
        elif "÷ Bagi" in op:
            if b == 0:
                self.output.setText("Tidak bisa dibagi 0")
                return
            hasil = a / b

        self.output.setText(f"Hasil: {hasil}")

    # CLEAR
    def clear(self):
        self.input1.clear()
        self.input2.clear()
        self.output.setText("Hasil: —")
        self.btn_hitung.setEnabled(False)
        self.error_label.setText("")

    # KONFIRMASI KELUAR
    def closeEvent(self, event):
        reply = QMessageBox.question(
            self,
            "Konfirmasi",
            "Yakin ingin keluar?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


app = QApplication(sys.argv)
window = Calculator()
window.show()
sys.exit(app.exec())