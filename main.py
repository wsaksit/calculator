#importing necessary modules
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout

#app Initialization
app = QApplication([])
main_window = QWidget()
main_window.setWindowTitle("Taomee's Calculator")
main_window.resize(300, 500)
main_window.setStyleSheet("color: white; font-size: 20px;")


#craete all app widgets
calc_display = QLabel("0")
calc_display.setMinimumWidth(400)
calc_display.setMinimumHeight(100)
calc_display.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
calc_display.setStyleSheet("font-size: 50px; border: 1px solid black;")


btn_0 = QPushButton("0", minimumWidth=100, minimumHeight=100)
btn_1 = QPushButton("1", minimumWidth=100, minimumHeight=100)
btn_2 = QPushButton("2", minimumWidth=100, minimumHeight=100)
btn_3 = QPushButton("3", minimumWidth=100, minimumHeight=100)
btn_4 = QPushButton("4", minimumWidth=100, minimumHeight=100)
btn_5 = QPushButton("5", minimumWidth=100, minimumHeight=100)
btn_6 = QPushButton("6", minimumWidth=100, minimumHeight=100)
btn_7 = QPushButton("7", minimumWidth=100, minimumHeight=100)
btn_8 = QPushButton("8", minimumWidth=100, minimumHeight=100)
btn_9 = QPushButton("9", minimumWidth=100, minimumHeight=100)

btn_add = QPushButton("+", minimumWidth=100, minimumHeight=100)
btn_sub = QPushButton("-", minimumWidth=100, minimumHeight=100)
btn_mul = QPushButton("*", minimumWidth=100, minimumHeight=100)
btn_div = QPushButton("/", minimumWidth=100, minimumHeight=100)

btn_eq = QPushButton("=", minimumWidth=100, minimumHeight=100)

btn_clear = QPushButton("C", minimumWidth=100, minimumHeight=100)

#all designs/layouts
master_layout = QVBoxLayout()
row1_layout = QHBoxLayout()
row2_layout = QHBoxLayout() 
row3_layout = QHBoxLayout()
row4_layout = QHBoxLayout()
row5_layout = QHBoxLayout()

#add widgets to layouts
row1_layout.addWidget(calc_display)

row2_layout.addWidget(btn_7)
row2_layout.addWidget(btn_8)
row2_layout.addWidget(btn_9)
row2_layout.addWidget(btn_div)
row3_layout.addWidget(btn_4)
row3_layout.addWidget(btn_5)
row3_layout.addWidget(btn_6)
row3_layout.addWidget(btn_mul)
row4_layout.addWidget(btn_1)
row4_layout.addWidget(btn_2)
row4_layout.addWidget(btn_3)
row4_layout.addWidget(btn_sub)
row5_layout.addWidget(btn_0)
row5_layout.addWidget(btn_clear)
row5_layout.addWidget(btn_eq)
row5_layout.addWidget(btn_add)

#add row layouts to master layout
master_layout.addLayout(row1_layout)
master_layout.addLayout(row2_layout)
master_layout.addLayout(row3_layout)
master_layout.addLayout(row4_layout)
master_layout.addLayout(row5_layout)

#apply master layout to main window
main_window.setLayout(master_layout)

#functions
def append_to_display(value):
    current_txt = calc_display.text()
    if current_txt == "0" or current_txt == "Error":
        calc_display.setText(value)
    else:
        calc_display.setText(current_txt + value)

def calculate():
    try:
        expression = calc_display.text()
        result = str(eval(expression))
        calc_display.setText(result)
    except Exception:
        calc_display.setText("Error")

def clear_display():
    calc_display.setText("0")

#events
btn_0.clicked.connect(lambda: append_to_display("0"))
btn_1.clicked.connect(lambda: append_to_display("1"))
btn_2.clicked.connect(lambda: append_to_display("2"))
btn_3.clicked.connect(lambda: append_to_display("3"))
btn_4.clicked.connect(lambda: append_to_display("4"))
btn_5.clicked.connect(lambda: append_to_display("5"))
btn_6.clicked.connect(lambda: append_to_display("6"))
btn_7.clicked.connect(lambda: append_to_display("7"))
btn_8.clicked.connect(lambda: append_to_display("8"))
btn_9.clicked.connect(lambda: append_to_display("9"))
btn_add.clicked.connect(lambda: append_to_display("+"))
btn_sub.clicked.connect(lambda: append_to_display("-"))
btn_mul.clicked.connect(lambda: append_to_display("*"))
btn_div.clicked.connect(lambda: append_to_display("/"))
btn_eq.clicked.connect(calculate)
btn_clear.clicked.connect(clear_display)

#show/run app
main_window.show()
app.exec()