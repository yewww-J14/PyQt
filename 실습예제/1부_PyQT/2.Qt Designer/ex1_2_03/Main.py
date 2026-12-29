import sys
from PyQt5.QtWidgets import *

from PyQt5 import uic

form_class, base_class = uic.loadUiType('gui.ui')

print(form_class)
print(base_class)


class Form(base_class, form_class):
    def __init__(self): # 디자인 수정하는 부분
        super().__init__() 
        self.setupUi(self)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
