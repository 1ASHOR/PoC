from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QPushButton, QLineEdit, QLabel, QWidget, QTextEdit


# Subclass of QMainwWindow to customize application's main window
class Homepage(QMainWindow):
    def __init__(self, pipeline):
        super().__init__()
        # Define window name & size
        self.setWindowTitle("Homepage")
        self.setFixedSize(QSize(600, 300))
        # Widgets
        layout = QVBoxLayout()
        label = QLabel("Please enter text you would like to analyze for hatespeech")
        user_input = QTextEdit()
        button = QPushButton("Analyze text")
        # Add widgets to layout
        layout.addWidget(label)
        layout.addWidget(user_input)
        layout.addWidget(button)

        # Styling of individual widgets
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        user_input.setFixedHeight(200)

        # Alignment + spacing of the layout
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(25)

        # Set central widget to expand and take up all space of the window
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        # Pass user input into the pipeline's first stage
        button.clicked.connect(lambda: pipeline.run(user_input))