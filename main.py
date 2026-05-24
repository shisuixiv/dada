import sys
from PyQt6.QtWidgets import (QMainWindow, QApplication, QWidget, QTableWidget, 
                            QMessageBox, QHBoxLayout, QVBoxLayout, QPushButton,
                            QLineEdit,QSpinBox, QComboBox, QTableWidgetItem, QLabel)

from PyQt6.QtCore import Qt
from db import PDb

class P(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Список покупок")
        self.resize(600,400)
        self.db = PDb()
        self.init_ui()
        self.load_table()

    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)
        layout.setContentsMargins(4, 4, 4, 4)
        layout.setSpacing(5)
        

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Название", "Категория", "Количество","Куплено"])
        layout.addWidget(self.table)
        
        self.lineadd = QLineEdit()
        self.lineadd.setPlaceholderText("Введите текст")
        
        self.linedelete = QLineEdit()
        self.linedelete.setPlaceholderText("Введите Айди")

        self.spin = QSpinBox()
        self.combo = QComboBox()
        self.combo.addItems(["Овощи", "Молочные", "Другое"])
        
        self.add_button = QPushButton("Добавить")
        self.delete_button = QPushButton("Удалить")

        self.add_button.clicked.connect(self.add)
        self.delete_button.clicked.connect(self.delete)
        
        add = QHBoxLayout()
        add.addWidget(self.lineadd)
        add.addWidget(self.combo)
        add.addWidget(self.spin)
        add.addWidget(self.add_button)

        delete = QHBoxLayout()
        delete.addWidget(self.linedelete)
        delete.addWidget(self.delete_button)
        
        layout.addLayout(add)
        layout.addLayout(delete)
        self.table.cellDoubleClicked.connect(self.on_click_table)

    def load_table(self):
        rows = self.db.get_all()
        self.table.setRowCount(len(rows))
        for i,row in enumerate(rows):
            status = "да" if row["bought"] == 1 else "Нет"
            data = [row["id"], row["name"], row["quantity"], row["category"],status ]
            for j,val in enumerate(data):
               item = QTableWidgetItem(str(val))
               item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)   
               self.table.setItem(i, j, item)

    def add(self):
        name = self.lineadd.text().strip()
        if not name:
            return
        category = self.combo.currentText()
        quantity = self.spin.value()

        self.db.add(name, category, quantity)
        self.lineadd.clear()
        self.load_table()

    def delete(self):
        id = self.linedelete.text().strip()
        if not id:
            return
        
        self.db.delete(id)
        self.linedelete.clear()
        self.load_table()

    def on_click_table(self, row, column):
        id = self.table.item(row, 0)
        if id:
            product_id = id.text()
            self.db.bought(product_id) 
            self.load_table() 

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = P()
    w.show()
    sys.exit(app.exec())