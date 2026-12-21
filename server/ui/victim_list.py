from PyQt6.QtWidgets import QWidget, QVBoxLayout, QListWidget, QListWidgetItem, QLabel
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QIcon
import os

ICON_PATH = os.path.join(os.path.dirname(__file__), "icons", "victim.png")

class VictimList(QWidget):
    selected = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)
        lay.addWidget(QLabel("Victims"))
        self.list = QListWidget()
        self.list.currentItemChanged.connect(self._on_change)
        lay.addWidget(self.list)

    def add_victim(self, hwid: str, ip: str):
        icon = QIcon(ICON_PATH) if os.path.isfile(ICON_PATH) else QIcon()
        item = QListWidgetItem(icon, f"{hwid} — {ip}")
        item.setData(Qt.ItemDataRole.UserRole, hwid)
        self.list.addItem(item)

    def _on_change(self, current, _prev):
        if current:
            self.selected.emit(current.data(Qt.ItemDataRole.UserRole))

    def current_hwid(self) -> str | None:
        it = self.list.currentItem()
        return it.data(Qt.ItemDataRole.UserRole) if it else None
