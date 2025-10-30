from PyQt6 import QtWidgets
users = []
app = QtWidgets.QApplication([])
window = QtWidgets.QWidget()

window.resize(900,500)
window.setMinimumSize(400,200)
window.setMaximumSize(1000,1000)

inputlabel = QtWidgets.QLabel("Criador de personagens!", window)
inputlabel.move(10, 7)
inputlabel.setStyleSheet("""
                          font-size: 20px;
                          font-weight: bold;
                          color: purple;
                          """)

input_text = QtWidgets.QLineEdit(window)
input_text.move(10, 35)
input_text.setPlaceholderText("Digite seu nome")

input_text2 = QtWidgets.QLineEdit(window)
input_text2.move(10, 90)
input_text2.setPlaceholderText("Digite sua idade")

input_text3 = QtWidgets.QLineEdit(window)
input_text3.move(10, 120)
input_text3.setPlaceholderText("Digite seu sexo")

combobox = QtWidgets.QComboBox(window)
combobox.move(10, 60)
combobox.addItems(["Artifice", "Bardo", "Clérigo", "Druida", "Guerreiro", "Monge", "Paladino", "Patrulheiro", "ladino", "Feiticeiro", "Bruxo", "Mago", "Bárbaro"])

combobox2 = QtWidgets.QComboBox(window)
combobox2.move(100, 60)
combobox2.addItems(["Humano", "Elfo", "Anão", "Orc", "Gnomo", "Halfling", "Tiefling", "Draconato"])

table = QtWidgets.QTableWidget(window)
table.setColumnCount(5)
table.setRowCount(0)
table.setHorizontalHeaderLabels(["Nome", "Classe", "Raça", "Idade", "Sexo"])
table.move(10, 210)
table.resize(520, 160)


    
def onClick():
    texto = input_text.text()
    classe = combobox.currentText()
    raca = combobox2.currentText()
    idade = input_text2.text()
    sexo = input_text3.text()
    novo_user = {"name": texto, "classe": classe, "raca": raca, "idade": idade, "sexo": sexo}
    table.insertRow(table.rowCount())
    last_Row = table.rowCount() - 1
    table.setItem(last_Row, 0, QtWidgets.QTableWidgetItem(novo_user["name"]))
    table.setItem(last_Row, 1, QtWidgets.QTableWidgetItem(novo_user["classe"]))
    table.setItem(last_Row, 2, QtWidgets.QTableWidgetItem(novo_user["raca"]))
    table.setItem(last_Row, 3, QtWidgets.QTableWidgetItem(novo_user["idade"]))
    table.setItem(last_Row, 4, QtWidgets.QTableWidgetItem(novo_user["sexo"]))

    users.append(novo_user)
    print(novo_user)

button = QtWidgets.QPushButton("Clique para enviar", window)
button.clicked.connect(onClick)
button.move(10, 150)




window.show()
app.exec()