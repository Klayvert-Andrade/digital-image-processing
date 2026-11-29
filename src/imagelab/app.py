"""Application bootstrap kept separate from the window implementation."""

from __future__ import annotations

import sys

from PySide6.QtWidgets import QApplication

from imagelab.ui.main_window import MainWindow

_APPLICATION_STYLE = """
QWidget { font-family: "Segoe UI", Arial, sans-serif; font-size: 10pt; color: #17233d; }
QMainWindow, QDialog { background: #f4f7fb; }
QWidget { background: transparent; }
QMainWindow > QWidget { background: #f4f7fb; }
QLabel { border: none; }
QFrame#appHeader, QFrame#imagePanel, QGroupBox {
    background: #ffffff; border: 1px solid #dce3ed; border-radius: 14px;
}
QFrame#appHeader {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
        stop:0 #ffffff, stop:0.7 #f0f6ff, stop:1 #fff7e1);
}
QLabel#appTitle { font-size: 25pt; font-weight: 800; color: #17233d; }
QLabel#appSubtitle { font-size: 11pt; color: #61708b; }
QLabel#panelTitle { font-size: 15pt; font-weight: 700;
    border-left: 5px solid #2684ff; padding-left: 12px; }
QLabel#sourceHint, QLabel#compatibilityHint { background: #edf4ff; padding: 7px;
    border-radius: 6px; }
QLabel#compatibilityHint { color: #187243; }
QLabel#metadataChip, QLabel#durationLabel {
    background: #f1f5fa; color: #53627b; border-radius: 6px; padding: 4px 8px;
}
QLabel#zoomLabel { background: #f1f5fa; padding: 4px; border-radius: 6px; }
QGroupBox { padding: 42px 16px 14px 16px; font-size: 14pt; font-weight: 700; }
QGroupBox::title { subcontrol-origin: margin; subcontrol-position: top left;
    left: 18px; top: 14px; padding-left: 10px; border-left: 5px solid #ffc447; }
QPushButton, QToolButton {
    background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px;
    padding: 6px 12px; min-height: 24px;
}
QPushButton:hover, QToolButton:hover { background: #edf4ff; border-color: #75aaff; }
QPushButton#primaryButton, QToolButton#primaryAction {
    background: qlineargradient(x1:0,y1:0,x2:0,y2:1,stop:0 #2684ff,stop:1 #0060e7);
    color: white; border: 1px solid #096be8; font-weight: 600;
}
QPushButton:disabled, QToolButton:disabled { color: #8995a8; background: #edf1f7; }
QPushButton:focus, QToolButton:focus, QComboBox:focus,
QSpinBox:focus, QDoubleSpinBox:focus { border: 2px solid #2684ff; }
QComboBox, QSpinBox, QDoubleSpinBox {
    background: #ffffff; border: 1px solid #c6d0df; border-radius: 8px;
    min-height: 26px; padding: 4px 10px;
}
QComboBox QAbstractItemView { background: white; color: #17233d;
    selection-background-color: #dceaff; }
QComboBox QAbstractItemView::item { padding: 5px; }
QComboBox QAbstractItemView::item:disabled { color: #8a96a7; }
QSlider::groove:horizontal { background: #d1dbea; height: 6px; border-radius: 3px; }
QSlider::sub-page:horizontal { background: #1478f5; border-radius: 3px; }
QSlider::handle:horizontal { background: white; border: 2px solid #1478f5;
    width: 16px; margin: -6px 0; border-radius: 9px; }
QTabWidget::pane { background: #f7f9fd; border: 1px solid #d3dce8; border-radius: 10px; }
QTabBar::tab { background: #f0f4fa; border: 1px solid #d3dce8; border-radius: 7px;
    padding: 8px 16px; margin-right: 5px; margin-bottom: 8px; }
QTabBar::tab:selected { background: #1478f5; color: white; border-color: #1478f5; }
QTabBar::tab:disabled { color: #8995a8; }
QFrame#metricCard { background: white; border: 1px solid #dce3ed; border-radius: 9px; }
QStatusBar { background: #f4f7fb; color: #61708b; }
QLabel#noticeLabel[severity="error"] {
    background: #fff0f1; color: #b42332; padding: 8px; border-radius: 8px;
}
"""


def run() -> int:
    """Start the Qt event loop and return its exit status."""
    existing = QApplication.instance()
    app = existing if isinstance(existing, QApplication) else QApplication(sys.argv)
    app.setStyleSheet(_APPLICATION_STYLE)
    window = MainWindow()
    window.show()
    return app.exec()
