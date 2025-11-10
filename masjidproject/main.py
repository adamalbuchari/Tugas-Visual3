# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from jamaah import Jamaah
from mubaligh import Mubaligh
from kegiatan import Kegiatan
from keuangan import Keuangan


class Main(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Muat file form utama (form.ui)
        file_ui = QFile("form.ui")
        if not file_ui.exists():
            print("form.ui tidak ditemukan di folder project.")
        file_ui.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.formUtama = loader.load(file_ui, self)
        file_ui.close()

        # Gunakan menubar dari form utama
        self.setMenuBar(self.formUtama.menuBar())
        self.resize(self.formUtama.size())

        # Hubungkan menu
        self.formUtama.actionJamaah.triggered.connect(self.bukaJamaah)
        self.formUtama.actionMubaligh.triggered.connect(self.bukaMubaligh)
        self.formUtama.actionKegiatan.triggered.connect(self.bukaKegiatan)
        self.formUtama.actionKeuangan.triggered.connect(self.bukaKeuangan)

    def bukaJamaah(self):
        self.form_jamaah = Jamaah()
        self.form_jamaah.show()

    def bukaMubaligh(self):
        self.form_mubaligh = Mubaligh()
        self.form_mubaligh.show()

    def bukaKegiatan(self):
        self.form_kegiatan = Kegiatan()
        self.form_kegiatan.show()


    def bukaKeuangan(self):
        self.form_keuangan = Keuangan()
        self.form_keuangan.show()



if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = Main()
    widget.show()
    sys.exit(app.exec())
