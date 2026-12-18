"""Noninteractive selection previews and recognition results on the capture screen."""

from PySide6.QtCore import QPointF, QRectF, QTimer, Qt
from PySide6.QtGui import (
    QColor,
    QFont,
    QFontMetrics,
    QGuiApplication,
    QPaintEvent,
    QPainter,
    QPainterPath,
    QPen,
    QScreen,
    QTextLayout,
    QTextOption,
)
from PySide6.QtWidgets import QWidget


_TEXT_LEFT = 52
_RIGHT_MARGIN = 16
_VERTICAL_MARGIN = 12
_SCREEN_MARGIN = 16


def _preview_lines(preview: str, font: QFont, width: int) -> tuple[str, ...]:
    if not preview:
        return ()

    layout = QTextLayout(preview, font)
    options = QTextOption()
    options.setWrapMode(QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)
    layout.setTextOption(options)
    layout.beginLayout()
    line = layout.createLine()
    line.setLineWidth(width)
    # Qt's offsets count UTF-16 units, while Python strings count code points.
    end = line.textLength() * 2
    layout.endLayout()
    encoded = preview.encode("utf-16-le")
    if end >= len(encoded):
        return (preview,)
    first = encoded[:end].decode("utf-16-le").rstrip()
    rest = encoded[end:].decode("utf-16-le").lstrip()
    return first, QFontMetrics(font).elidedText(rest, Qt.TextElideMode.ElideRight, width)


class CopyToast(QWidget):
    def __init__(self) -> None:
        super().__init__(None, (
            Qt.WindowType.Tool
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.NoDropShadowWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.WindowTransparentForInput
            | Qt.WindowType.WindowDoesNotAcceptFocus
        ))
        self.setObjectName("copyToast")
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self._title_font = QFont(self.font())
        self._title_font.setPixelSize(13)
        self._title_font.setWeight(QFont.Weight.DemiBold)
        self._body_font = QFont(self.font())
        self._body_font.setPixelSize(14)
        self._title = ""
        self._lines: tuple[str, ...] = ()
        self._failed = False
        self._timer = QTimer(self, singleShot=True, interval=2000)
        self._timer.timeout.connect(self.hide)

    def show_qr_preview(self, text: str, screen: QScreen | None = None) -> None:
        self._show_message(text, screen, "二维码自动识别", "二维码自动识别", persistent=True)

    def show_qr_copy(self, text: str, screen: QScreen | None = None) -> None:
        self._show_message(text, screen, "已复制", "二维码已复制")

    def show_text_copy(self, _text: str, screen: QScreen | None = None) -> None:
        self._show_message("", screen, "已复制文本", "已复制文本")

    def show_recognition_failure(self, message: str, screen: QScreen | None = None) -> None:
        self._show_message(message, screen, "识别失败", "识别失败", failed=True)

    def _show_message(
        self, text: str, screen: QScreen | None, title: str, accessible_title: str, *,
        failed: bool = False, persistent: bool = False,
    ) -> None:
        screen = screen or QGuiApplication.primaryScreen()
        if screen is None:
            return
        self._title = title
        self._failed = failed
        self.setAccessibleName(accessible_title)
        area = screen.availableGeometry()
        width_limit = max(1, min(440, area.width() - 2 * _SCREEN_MARGIN))
        preview = " ".join(text.split())
        metrics = QFontMetrics(self._body_font)
        desired_width = metrics.horizontalAdvance(preview) + _TEXT_LEFT + _RIGHT_MARGIN + 4
        width = min(width_limit, max(218, desired_width))
        self._lines = _preview_lines(preview, self._body_font, max(1, width - _TEXT_LEFT - _RIGHT_MARGIN))
        self.setAccessibleDescription("\n".join(self._lines))
        height = (2 * _VERTICAL_MARGIN + QFontMetrics(self._title_font).height()
                  + (4 if self._lines else 0) + len(self._lines) * metrics.height())

        if self.screen() != screen:
            self.setScreen(screen)
        left = area.x() + (area.width() - width) // 2
        top = max(area.y(), area.y() + area.height() - height - 36)
        self.setGeometry(left, top, width, height)
        self.show()
        self.update()
        if persistent:
            self._timer.stop()
            self.raise_()
        else:
            self._timer.start()

    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Source)
        painter.fillRect(event.rect(), Qt.GlobalColor.transparent)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(QPen(QColor(128, 180, 176, 148), 1))
        painter.setBrush(QColor(18, 37, 45, 219))
        painter.drawRoundedRect(QRectF(self.rect()).adjusted(0.5, 0.5, -0.5, -0.5), 12, 12)

        accent = QColor("#ffc891" if self._failed else "#9be9d4")
        icon_y = 25.0 if self._lines else self.height() / 2
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(247, 169, 97, 58) if self._failed else QColor(91, 212, 184, 53))
        painter.drawEllipse(QPointF(29, icon_y), 12, 12)
        icon_pen = QPen(accent, 1.8, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap)
        if self._failed:
            painter.setPen(icon_pen)
            painter.drawLine(QPointF(29, icon_y - 5), QPointF(29, icon_y + 1))
            painter.drawPoint(QPointF(29, icon_y + 5))
        else:
            check = QPainterPath(QPointF(24, icon_y))
            check.lineTo(27.5, icon_y + 3.5)
            check.lineTo(34, icon_y - 3.5)
            painter.strokePath(check, icon_pen)

        painter.setFont(self._title_font)
        painter.setPen(accent)
        title_metrics = painter.fontMetrics()
        painter.drawText(_TEXT_LEFT, _VERTICAL_MARGIN + title_metrics.ascent(), self._title)
        painter.setFont(self._body_font)
        painter.setPen(QColor("#edf7f7"))
        body_metrics = painter.fontMetrics()
        baseline = _VERTICAL_MARGIN + title_metrics.height() + 4 + body_metrics.ascent()
        for line in self._lines:
            painter.drawText(_TEXT_LEFT, baseline, line)
            baseline += body_metrics.height()
