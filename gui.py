# I used YT video to guide me into making a GUI: https://youtu.be/s72xCnaidso

import PyQt6.QtWidgets


class Ui_MainWindow:
    """This makes how the app looks like."""
    def setupUi(self, MainWindow: PyQt6.QtWidgets.QMainWindow) -> None:
        """Builds and organizes all widgets on the screen including the title of the app."""
        MainWindow.setWindowTitle("Repair Tickets App")
        MainWindow.resize(400, 520)

        self.centralwidget = PyQt6.QtWidgets.QWidget(parent=MainWindow)
        self.layout = PyQt6.QtWidgets.QVBoxLayout(self.centralwidget)

        self.label_device = PyQt6.QtWidgets.QLabel("Device Name:")
        self.input_device = PyQt6.QtWidgets.QLineEdit()
        self.layout.addWidget(self.label_device)
        self.layout.addWidget(self.input_device)

        self.label_issue = PyQt6.QtWidgets.QLabel("Issue:")
        self.input_issue = PyQt6.QtWidgets.QLineEdit()
        self.layout.addWidget(self.label_issue)
        self.layout.addWidget(self.input_issue)

        self.label_cost = PyQt6.QtWidgets.QLabel("Cost ($):")
        self.input_cost = PyQt6.QtWidgets.QLineEdit()
        self.layout.addWidget(self.label_cost)
        self.layout.addWidget(self.input_cost)

        self.button_add = PyQt6.QtWidgets.QPushButton("Add the Ticket")
        self.layout.addWidget(self.button_add)

        # Message if it was succesful or had an error
        self.label_message = PyQt6.QtWidgets.QLabel("")
        self.layout.addWidget(self.label_message)

        # Displays saved tickets
        self.list_tickets = PyQt6.QtWidgets.QListWidget()
        self.layout.addWidget(self.list_tickets)

        # Close ticket controls
        self.label_resolution = PyQt6.QtWidgets.QLabel("Resolution:")
        self.input_resolution = PyQt6.QtWidgets.QLineEdit()
        self.button_close = PyQt6.QtWidgets.QPushButton("Close Ticket")
        self.layout.addWidget(self.label_resolution)
        self.layout.addWidget(self.input_resolution)
        self.layout.addWidget(self.button_close)

        MainWindow.setCentralWidget(self.centralwidget)