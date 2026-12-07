# I used https://www.pythonguis.com/tutorials/pyqt6-widgets/ to help me creating the gui using "PyQt6.QtWidgets"

import PyQt6.QtWidgets
import controller

def main() -> None:
    """Start the App."""
    # I used Google Search AI to find out that I need [] to fix not enough arguments
    app = PyQt6.QtWidgets.QApplication([])
    window = controller.RepairController()
    window.show()
    app.exec()

if __name__ == "__main__":
    main()