"""Regression checks for Windows right-button cancellation on the capture overlay."""

import unittest

from PySide6.QtCore import QPoint, Qt
from PySide6.QtGui import QImage
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication

from quickshot.capture import CaptureOverlay


RIGHT = Qt.MouseButton.RightButton
LEFT = Qt.MouseButton.LeftButton


class CaptureRightClickTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication(["test", "-platform", "offscreen"])

    def setUp(self):
        self.overlay = CaptureOverlay()
        self.addCleanup(self.overlay.shutdown)
        self.overlay.resize(800, 600)
        self.overlay._frame = QImage(self.overlay.size(), QImage.Format.Format_RGB32)
        self.overlay._frame.fill(Qt.GlobalColor.white)
        self.overlay.show()

    def select_region(self):
        QTest.mousePress(self.overlay, LEFT, pos=QPoint(100, 100))
        QTest.mouseRelease(self.overlay, LEFT, pos=QPoint(500, 400))
        self.assertTrue(self.overlay._qr_button.isVisible())

    def test_exit_waits_for_button_up(self):
        QTest.mousePress(self.overlay, RIGHT)
        self.app.processEvents()
        self.assertTrue(self.overlay.isVisible())
        QTest.mouseRelease(self.overlay, RIGHT)
        self.assertFalse(self.overlay.isVisible())

    def test_quick_second_click_exits_only_on_release(self):
        self.select_region()
        QTest.mouseClick(self.overlay, RIGHT)
        self.assertTrue(self.overlay.isVisible())
        self.assertTrue(self.overlay._selection.isEmpty())
        QTest.mouseDClick(self.overlay, RIGHT)
        self.assertTrue(self.overlay.isVisible())
        QTest.mouseRelease(self.overlay, RIGHT)
        self.assertFalse(self.overlay.isVisible())

    def test_press_on_tool_and_release_on_canvas_only_clears_selection(self):
        self.select_region()
        QTest.mousePress(self.overlay._qr_button, RIGHT)
        QTest.mouseRelease(self.overlay, RIGHT)
        self.assertTrue(self.overlay._selection.isEmpty())
        self.assertTrue(self.overlay.isVisible())

    def test_unmatched_release_after_reopening_is_ignored(self):
        QTest.mousePress(self.overlay, RIGHT)
        self.overlay.close()
        self.overlay.show()
        QTest.mouseRelease(self.overlay, RIGHT)
        self.assertTrue(self.overlay.isVisible())
