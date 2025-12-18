# src/sensor_panel/app.py

from textual.app import App
from textual.widgets import Header, Footer

# from sensor_analysis_panel.state import AppState
from sensor_analysis_panel.views import DashboardView


class SensorPanelApp(App):
    """Main Textual application for the sensor panel."""

    CSS_PATH = "app.css"

    KEYBINDINGS = [
        ("q", "quit", "Quit the application"),
    ]

    def __init__(self) -> None:
        super().__init__()
        # self.state = AppState()

    def compose(self):
        yield Header()
        yield DashboardView()
        yield Footer()

    def on_mount(self) -> None:
        """Actions to perform when the app is mounted."""
        for key, action, description in self.KEYBINDINGS:
            self.bind(key, action)


def main() -> None:
    app = SensorPanelApp()
    app.run()


if __name__ == "__main__":
    main()
