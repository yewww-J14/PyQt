import sys
from PyQt5.QtWidgets import *
from gui import Ui_MainWindow

#QMainWindow : 창, Ui_MainWindow : 창 안의 화면 설계
class Form(QMainWindow, Ui_MainWindow): 
    def __init__(self):
        super().__init__()
        self.setupUi(self)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
