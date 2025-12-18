from textual.containers import Vertical, Horizontal
from textual.widgets import Input, Button, Static


class DashboardView(Vertical):
    """Dashboard view for the sensor analysis panel."""

    def __init__(self) -> None:
        super().__init__()

    def compose(self):
        yield Static("Sensor Analysis Dashboard", classes="header")

        with Horizontal():
            yield Input(placeholder="Enter sensor ID...", id="sensor_id_input")
            yield Button("Load Data", id="load_data_button")

        yield Static("Sensor Data Visualization Area", classes="data_area")