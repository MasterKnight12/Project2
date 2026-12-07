import csv
import os


class RepairModel:
    """Stores repair and closed tickets and saves them to  their CSV files."""
    def __init__(self, filename: str = "repairs.csv", closed_filename: str = "closed_repairs.csv") -> None:
        """Set up the filenames and load any saved tickets."""
        self.__filename: str = filename
        self.__closed_filename: str = closed_filename
        self.__tickets: list[list[str]] = []
        self.load_tickets()

    def get_tickets(self) -> list[list[str]]:
        """Return the list of all repair tickets."""
        return self.__tickets

    def add_ticket(self, device: str, issue: str, cost: float) -> None:
        """Add a new ticket to the list and save it to the CSV file."""
        new_ticket: list[str] = [device, issue, f"{cost:.2f}"]
        self.__tickets.append(new_ticket)
        self.save_ticket(new_ticket)

    def save_ticket(self, ticket: list[str]) -> None:
        """Append one ticket as a new row in the CSV file."""
        with open(self.__filename, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(ticket)

    def load_tickets(self) -> None:
        """Read saved tickets from the CSV file if it exists."""
        if not os.path.isfile(self.__filename):
            return

        with open(self.__filename, mode="r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) == 3:
                    self.__tickets.append(row)

    def close_ticket(self, index: int, resolution: str) -> None:
        """Remove a ticket from open tickets and save it to the closed CSV file."""
        closed_ticket: list[str] = self.__tickets.pop(index)

        with open(self.__filename, mode="w", newline="") as file:
            writer = csv.writer(file)
            for ticket in self.__tickets:
                writer.writerow(ticket)

        archived_row: list[str] = [
            closed_ticket[0],
            closed_ticket[1],
            closed_ticket[2],
            resolution
        ]
        with open(self.__closed_filename, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(archived_row)