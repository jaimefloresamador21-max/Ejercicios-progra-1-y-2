from PyQt5 import uic
from PyQt5.QtWidgets import QMainWindow
from load.load_ventana_psp1 import VentanaPSP1
from load.load_ventana_psp2 import VentanaPSP2 

class MenuPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_menu.ui", self)

        self.actionPSP1.triggered.connect(self.abrir_psp1)
        self.actionSalir.triggered.connect(self.close)
        self.actionPSP2.triggered.connect(self.abrir_psp2) 

    def abrir_psp1(self):
        self.ventana = VentanaPSP1()
        self.ventana.show()

    def abrir_psp2(self): 
        self.ventana = VentanaPSP2()
        self.ventana.exec_()

    def salir(self):
        self.close()