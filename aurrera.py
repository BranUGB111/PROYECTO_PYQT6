from PyQt6.QtWidgets import QApplication

from gui.login import Login

class Aurrera():
    def __init__(self):
        self.app = QApplication([])
        self.login = Login()
        self.app.exec()