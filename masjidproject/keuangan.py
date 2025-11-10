# keuangan.py
from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from database import connect_db

class Keuangan(QWidget):
    def __init__(self):
        super().__init__()

        # Muat file UI
        ui_file = QFile("keuangan.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        form = loader.load(ui_file)
        ui_file.close()

        # Set layout dan properti
        self.setLayout(form.layout())
        self.setWindowTitle("Form Data Keuangan")
        self.resize(form.size())
        self.setMinimumSize(800, 500)

        # Ambil widget dari UI
        self.editTanggal = form.editTanggal
        self.comboJenis = form.comboJenis
        self.editKeterangan = form.editKeterangan
        self.editJumlah = form.editJumlah
        self.btnSimpan = form.btnSimpan
        self.btnEdit = form.btnEdit
        self.btnHapus = form.btnHapus
        self.btnReset = form.btnReset
        self.tableKeuangan = form.tableKeuangan

        # Hubungkan tombol ke fungsi
        self.btnSimpan.clicked.connect(self.simpan_data)
        self.btnEdit.clicked.connect(self.edit_data)
        self.btnHapus.clicked.connect(self.hapus_data)
        self.btnReset.clicked.connect(self.reset_form)
        self.tableKeuangan.cellClicked.connect(self.pilih_data)

        # Tampilkan data awal
        self.tampil_data()

    # =======================================================
    # CREATE (SIMPAN)
    # =======================================================
    def simpan_data(self):
        try:
            tanggal = self.editTanggal.date().toString("yyyy-MM-dd")
            jenis = self.comboJenis.currentText()
            keterangan = self.editKeterangan.text()
            jumlah = self.editJumlah.value()

            if not keterangan or jumlah <= 0:
                QMessageBox.warning(self, "Peringatan", "Keterangan dan jumlah harus diisi!")
                return

            conn = connect_db()
            cursor = conn.cursor()
            sql = "INSERT INTO keuangan (tanggal, jenis, keterangan, jumlah) VALUES (%s, %s, %s, %s)"
            val = (tanggal, jenis, keterangan, jumlah)
            cursor.execute(sql, val)
            conn.commit()
            cursor.close()
            conn.close()

            QMessageBox.information(self, "Berhasil", "Data keuangan berhasil disimpan!")
            self.reset_form()
            self.tampil_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan data:\n{e}")

    # =======================================================
    # READ (TAMPIL DATA)
    # =======================================================
    def tampil_data(self):
        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("SELECT id_keuangan, tanggal, jenis, keterangan, jumlah FROM keuangan")
            result = cursor.fetchall()

            self.tableKeuangan.setRowCount(0)
            self.tableKeuangan.setColumnCount(5)
            self.tableKeuangan.setHorizontalHeaderLabels(["ID", "Tanggal", "Jenis", "Keterangan", "Jumlah"])

            for row_num, row_data in enumerate(result):
                self.tableKeuangan.insertRow(row_num)
                for col_num, data in enumerate(row_data):
                    self.tableKeuangan.setItem(row_num, col_num, QTableWidgetItem(str(data)))

            self.tableKeuangan.resizeColumnsToContents()
            cursor.close()
            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menampilkan data:\n{e}")

    # =======================================================
    # UPDATE (EDIT)
    # =======================================================
    def edit_data(self):
        try:
            baris = self.tableKeuangan.currentRow()
            if baris < 0:
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diedit!")
                return

            id_data = self.tableKeuangan.item(baris, 0).text()
            tanggal = self.editTanggal.date().toString("yyyy-MM-dd")
            jenis = self.comboJenis.currentText()
            keterangan = self.editKeterangan.text()
            jumlah = self.editJumlah.value()

            conn = connect_db()
            cursor = conn.cursor()
            sql = "UPDATE keuangan SET tanggal=%s, jenis=%s, keterangan=%s, jumlah=%s WHERE id_keuangan=%s"
            val = (tanggal, jenis, keterangan, jumlah, id_data)
            cursor.execute(sql, val)
            conn.commit()
            cursor.close()
            conn.close()

            QMessageBox.information(self, "Berhasil", "Data keuangan berhasil diperbarui!")
            self.reset_form()
            self.tampil_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengedit data:\n{e}")

    # =======================================================
    # DELETE (HAPUS)
    # =======================================================
    def hapus_data(self):
        try:
            baris = self.tableKeuangan.currentRow()
            if baris < 0:
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
                return

            id_data = self.tableKeuangan.item(baris, 0).text()
            konfirmasi = QMessageBox.question(
                self, "Konfirmasi",
                f"Yakin ingin menghapus data dengan ID {id_data}?",
                QMessageBox.Yes | QMessageBox.No
            )

            if konfirmasi == QMessageBox.Yes:
                conn = connect_db()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM keuangan WHERE id_keuangan=%s", (id_data,))
                conn.commit()
                cursor.close()
                conn.close()

                QMessageBox.information(self, "Berhasil", "Data keuangan berhasil dihapus!")
                self.tampil_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menghapus data:\n{e}")

    # =======================================================
    # PILIH DATA DARI TABEL
    # =======================================================
    def pilih_data(self, row, column):
        try:
            self.editTanggal.setDate(self.tableKeuangan.item(row, 1).text())
            jenis = self.tableKeuangan.item(row, 2).text()
            index_jenis = self.comboJenis.findText(jenis)
            if index_jenis >= 0:
                self.comboJenis.setCurrentIndex(index_jenis)
            self.editKeterangan.setText(self.tableKeuangan.item(row, 3).text())
            self.editJumlah.setValue(float(self.tableKeuangan.item(row, 4).text()))
        except Exception:
            pass

    # =======================================================
    # RESET FORM
    # =======================================================
    def reset_form(self):
        self.editKeterangan.clear()
        self.editJumlah.setValue(0)
        self.comboJenis.setCurrentIndex(0)
        self.tableKeuangan.clearSelection()
# This Python file uses the following encoding: utf-8

# if __name__ == "__main__":
#     pass
