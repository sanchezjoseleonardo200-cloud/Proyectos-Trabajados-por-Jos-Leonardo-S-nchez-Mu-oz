import sys
# Importamos los componentes necesarios de PyQt5
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QGridLayout, QPushButton, QLineEdit
from PyQt5.QtCore import Qt

class MiCalculadora(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # 1. Configuración de la ventana principal
        self.setWindowTitle('Calculadora Pro')
        self.setFixedSize(300, 400) # Tamaño fijo para que no se deforme

        # 2. Creamos el layout principal (Vertical)
        self.layout_principal = QVBoxLayout()

        # 3. Creamos la pantalla (Donde se ven los números)
        self.pantalla = QLineEdit()
        self.pantalla.setFixedHeight(50) # Altura de la pantalla
        self.pantalla.setAlignment(Qt.AlignRight) # Texto a la derecha
        self.pantalla.setReadOnly(True) # El usuario no escribe con teclado físico
        self.pantalla.setStyleSheet("font-size: 20px; border: 2px solid gray;")
        self.layout_principal.addWidget(self.pantalla)

        # 4. Creamos la cuadrícula para los botones
        self.grid = QGridLayout()
        self.layout_principal.addLayout(self.grid)

        # 5. Definimos los botones y sus posiciones (Texto: (Fila, Columna))
        botones = {
            '7': (0, 0), '8': (0, 1), '9': (0, 2), '/': (0, 3),
            '4': (1, 0), '5': (1, 1), '6': (1, 2), '*': (1, 3),
            '1': (2, 0), '2': (2, 1), '3': (2, 2), '-': (2, 3),
            '0': (3, 0), 'C': (3, 1), '=': (3, 2), '+': (3, 3),
        }

        # 6. Creamos y agregamos los botones al grid automáticamente
        for texto, pos in botones.items():
            boton = QPushButton(texto)
            boton.setFixedSize(60, 60) # Botones cuadrados
            # Conectamos el clic del botón a nuestra función lógica
            boton.clicked.connect(self.al_hacer_clic)
            self.grid.addWidget(boton, pos[0], pos[1])

        self.setLayout(self.layout_principal)

    # --- PASO 4: LA LÓGICA (Funcionalidad) ---
    def al_hacer_clic(self):
        # Identificamos qué botón se presionó
        boton = self.sender()
        texto_boton = boton.text()

        if texto_boton == '=':
            try:
                # eval() toma el texto "2+2" y lo resuelve matemáticamente
                resultado = str(eval(self.pantalla.text()))
                self.pantalla.setText(resultado)
            except Exception:
                self.pantalla.setText("Error")
                
        elif texto_boton == 'C':
            self.pantalla.clear() # Limpiar pantalla
            
        else:
            # Si es un número o signo, lo acumulamos en la pantalla
            texto_actual = self.pantalla.text()
            self.pantalla.setText(texto_actual + texto_boton)

# Ejecución del programa
if __name__ == '__main__':
    app = QApplication(sys.argv)
    calc = MiCalculadora()
    calc.show()
    sys.exit(app.exec_())