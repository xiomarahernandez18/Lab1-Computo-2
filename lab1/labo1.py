# --------------------------------------------------------------
# Aplicación: Registro de Notas Escolares
# Objetivo: Crear una interfaz gráfica con PyQt5 que permita
# ingresar las notas de un estudiante, calcular su promedio
# y determinar si aprueba o reprueba.
# --------------------------------------------------------------

from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QTextEdit, QVBoxLayout, QHBoxLayout, QComboBox
)
import sys

class VentanaNotas(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Registro de Notas Escolares")
        self.setGeometry(200, 200, 400, 350)
        
        # --- Widgets básicos ---
        # Nombre del estudiante
        self.lbl_nombre = QLabel("Nombre del estudiante:")
        self.txt_nombre = QLineEdit()
        self.txt_nombre.setPlaceholderText("Ejemplo: Juan Pérez")

        # Grado o nivel
        self.lbl_grado = QLabel("Seleccione el grado:")
        self.cmb_grado = QComboBox()
        self.cmb_grado.addItems(["7° Grado", "8° Grado", "9° Grado", "1° Año", "2° Año", "3° Año"])

        # Notas
        self.lbl_nota1 = QLabel("Nota 1:")
        self.txt_nota1 = QLineEdit()
        self.txt_nota1.setPlaceholderText("Ejemplo: 7.5")

        self.lbl_nota2 = QLabel("Nota 2:")
        self.txt_nota2 = QLineEdit()
        self.txt_nota2.setPlaceholderText("Ejemplo: 8.0")

        self.lbl_nota3 = QLabel("Nota 3:")
        self.txt_nota3 = QLineEdit()
        self.txt_nota3.setPlaceholderText("Ejemplo: 6.9")

        # Botón para calcular
        self.btn_calcular = QPushButton("Calcular Promedio")
        self.btn_calcular.clicked.connect(self.calcular_promedio)

        # Área de texto para mostrar el resultado
        self.lbl_resultado = QLabel("Resultado:")
        self.txt_resultado = QTextEdit()
        self.txt_resultado.setReadOnly(True)

        # --- Diseño de la ventana (Layouts) ---
        layout = QVBoxLayout()

        # Fila de nombre
        fila_nombre = QHBoxLayout()
        fila_nombre.addWidget(self.lbl_nombre)
        fila_nombre.addWidget(self.txt_nombre)
        layout.addLayout(fila_nombre)

        # Fila de grado
        fila_grado = QHBoxLayout()
        fila_grado.addWidget(self.lbl_grado)
        fila_grado.addWidget(self.cmb_grado)
        layout.addLayout(fila_grado)

        # Fila de notas
        fila_nota1 = QHBoxLayout()
        fila_nota1.addWidget(self.lbl_nota1)
        fila_nota1.addWidget(self.txt_nota1)
        layout.addLayout(fila_nota1)

        fila_nota2 = QHBoxLayout()
        fila_nota2.addWidget(self.lbl_nota2)
        fila_nota2.addWidget(self.txt_nota2)
        layout.addLayout(fila_nota2)

        fila_nota3 = QHBoxLayout()
        fila_nota3.addWidget(self.lbl_nota3)
        fila_nota3.addWidget(self.txt_nota3)
        layout.addLayout(fila_nota3)

        # Botón y resultado
        layout.addWidget(self.btn_calcular)
        layout.addWidget(self.lbl_resultado)
        layout.addWidget(self.txt_resultado)

        self.setLayout(layout)

    # --- Función que calcula el promedio ---
    def calcular_promedio(self):
        try:
            # Obtener los valores ingresados
            nombre = self.txt_nombre.text()
            grado = self.cmb_grado.currentText()
            n1 = float(self.txt_nota1.text())
            n2 = float(self.txt_nota2.text())
            n3 = float(self.txt_nota3.text())

            # Calcular promedio
            promedio = (n1 + n2 + n3) / 3

            # Determinar si aprueba o reprueba
            if promedio >= 6.0:
                estado = "APROBADO ✅"
            else:
                estado = "REPROBADO ❌"

            # Mostrar resultado
            self.txt_resultado.setText(
                f"Estudiante: {nombre}\n"
                f"Grado: {grado}\n"
                f"Notas: {n1}, {n2}, {n3}\n"
                f"Promedio: {promedio:.2f}\n"
                f"Estado: {estado}"
            )

        except ValueError:
            # En caso de que se ingrese texto en lugar de números
            self.txt_resultado.setText("Por favor ingresa valores numéricos válidos para las notas.")

# --- Ejecución principal ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaNotas()
    ventana.show()
    sys.exit(app.exec_())
