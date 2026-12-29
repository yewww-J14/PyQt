import sys, subprocess
from PyQt5.QtWidgets import *

GUI_FILE_NAME = 'gui'
subprocess.run([
    sys.executable,          
    '-m', 'PyQt5.uic.pyuic', 
    '-x', f'{GUI_FILE_NAME}.ui', 
    '-o', f'{GUI_FILE_NAME}.py'
])
from gui import Ui_MainWindow


class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

    def Confirm_Password(self) :
        if not self.Check_Validation(): return

        if self.linID.text() not in self.idpass:
            self.lblMsg.setText('없는 아이디 입니다')
        elif self.idpass[self.linID.text()] != self.linPass.text():
            self.lblMsg.setText('비밀번호가 틀렸습니다')
        else:
            self.lblMsg.setText('인증되었습니다')        
    
    def Change_Password(self) :
        if not self.Check_Validation() : return
        if self.btn_changed() not in self.linpass:
            selg.iblMsg.setText('비밀번호가 변경되었습니다.')

        elif self.btn
    def Check_Validation(self) :
        if not wid.hasAcceptableInput() :
            item = self.formLayout.lableForFiled(wid).text()
            self.lnlMsg.setText(f'{item}를 입력해주세요')
            return False

        else : self.lblMsg.setText('유효한 데이터입니다')

        return True    
    def 
        

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
