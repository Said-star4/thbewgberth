import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QMessageBox, QLineEdit
)

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()


        self.setWindowTitle("ПОСТАВЬТЕ 10 БАЛЛОВ")
        self.resize(400, 300)

        self.label = QLabel("Здесь появится текст                                              !!!! 10 BALL  !!!!")
        self.input_field = QLineEdit()
        self.button_show = QPushButton("Покозать текст")
        self.button_exit = QPushButton("Закрыть")



        layout = QVBoxLayout()

        layout.addWidget(self.input_field)
        layout.addWidget(self.button_show)        
        layout.addWidget(self.label)
        layout.addWidget(self.button_exit)

        self.setLayout(layout)
        
        self.button_show.clicked.connect(self.show_text)
        self.button_exit.clicked.connect(self.close)

        self.input_field.returnPressed.connect(self.show_text)

        
    def show_text(self):
        text = self.input_field.text()
        self.label.setText(text)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())

        

























































