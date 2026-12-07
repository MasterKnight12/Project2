# I used YouTube: https://youtu.be/zM-swJsJS1Y, class materials YT videos and Links from Week 11

import PyQt6.QtWidgets
import gui
import model


class RepairController(PyQt6.QtWidgets.QMainWindow, gui.Ui_MainWindow):
    """Connects the GUI buttons to the RepairModel."""
    def __init__(self) -> None:
        """Sets the window, model and button click events."""
        super().__init__()
        self.setupUi(self)
        self.__model: model.RepairModel = model.RepairModel()

        self.button_add.clicked.connect(self.handle_add_ticket)
        self.button_close.clicked.connect(self.handle_close_ticket)
        self.update_ticket_list()

    def handle_add_ticket(self) -> None:
        """Checks user input, save the ticket and updates the list."""
        device: str = self.input_device.text().strip()
        issue: str = self.input_issue.text().strip()
        cost_text: str = self.input_cost.text().strip()

        if device == "" or issue == "" or cost_text == "":
            self.label_message.setText("Error: Please fill out all fields.")
            return

        try:
            cost: float = float(cost_text)
        except ValueError:
            self.label_message.setText("Error: Cost must be a number.")
            return

        if cost < 0:
            self.label_message.setText("Error: Cost cannot be negative number/s.")
            return

        self.__model.add_ticket(device, issue, cost)
        self.input_device.clear()
        self.input_issue.clear()
        self.input_cost.clear()
        self.label_message.setText("Ticket saved!")
        self.update_ticket_list()

    def handle_close_ticket(self) -> None:
        """Checks the selected ticket, the resolution and then it saves it to closed_repairs.csv"""
        selected_row: int = self.list_tickets.currentRow()
 # Checks if ticket was selected.
        if selected_row == -1:
            self.label_message.setText("Error: Please select a ticket to close.")
            return

        resolution: str = self.input_resolution.text().strip()

        if resolution == "":
            self.label_message.setText("Error: Please enter a resolution.")
            return

        self.__model.close_ticket(selected_row, resolution)
        self.input_resolution.clear()
        self.label_message.setText("Ticket closed succesfully!")
        self.update_ticket_list()

    def update_ticket_list(self) -> None:
        """Refill the box with saved tickets updating the ticket list."""
        self.list_tickets.clear()
        for ticket in self.__model.get_tickets():
            line: str = f"{ticket[0]} - {ticket[1]} (${ticket[2]})"
            self.list_tickets.addItem(line)