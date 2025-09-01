import csv
import sys

from qtpy import QtWidgets

from ui.mainwindow import Ui_mainWindow

app = QtWidgets.QApplication(sys.argv)

class EigenerWindow(QtWidgets.QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Studierenden Verwaltung")
        self.ui = Ui_mainWindow()
        self.ui.setupUi(self)

        self.csv_einlesen("students.csv")
        self.ui.buttonNeuerStudent.clicked.connect(self.neuer_eintrag)
        self.ui.buttoSpeichern.clicked.connect(self.speichern_csv)

    def csv_einlesen(self, dateiname):
        with open(dateiname, "r", newline='') as file:
            reader = csv.reader(file, delimiter=',', quotechar='"')
            self.ui.studentenListe.setRowCount(0)
            row = self.ui.studentenListe.rowCount()
            for line in reader:

                self.ui.studentenListe.insertRow(row)

                self.ui.studentenListe.setItem(row, 0, QtWidgets.QTableWidgetItem(line[0]))
                self.ui.studentenListe.setItem(row, 1, QtWidgets.QTableWidgetItem(line[1]))
                self.ui.studentenListe.setItem(row, 2, QtWidgets.QTableWidgetItem(line[2]))

    def neuer_eintrag(self):
        row = self.ui.studentenListe.rowCount()
        self.ui.studentenListe.insertRow(row)
        for i in range(0, 3):
            self.ui.studentenListe.setItem(row, i, QtWidgets.QTableWidgetItem(""))

    def speichern_csv(self):
        with open("students.csv", 'w', newline='') as file:
            writer = csv.writer(file, delimiter=',', quotechar='"')

            rows = self.ui.studentenListe.rowCount()

            for row in range(0, rows):
                inhalt = [
                    self.ui.studentenListe.item(row, 0).text(),
                    self.ui.studentenListe.item(row, 1).text(),
                    self.ui.studentenListe.item(row, 2).text()
                ]
                writer.writerow(inhalt)








window = EigenerWindow()
window.show()
sys.exit(app.exec_())