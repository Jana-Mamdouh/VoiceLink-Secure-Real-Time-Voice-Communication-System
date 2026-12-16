"""VoiceLink widgets, palette and data graphics."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QIcon, QLinearGradient, QPainter, QPainterPath, QPen, QPixmap
from PySide6.QtWidgets import QComboBox, QFrame, QLabel, QPushButton, QSizePolicy, QWidget

INK = "#1a1d29"
MUTED = "#6b7280"
QUIET = "#9ca3af"
MINT = "#111827"   # near-black: the one "accent" for primary actions - kept monochrome on purpose
LILAC = "#6b7280"  # neutral gray, not a second accent color
AMBER = "#6b7280"  # neutral gray: "in progress" states are not colored, only true alerts are
ROSE = "#dc2626"   # the one color kept - reserved for real alerts/errors only
BG = "#f3f4f8"
SURFACE = "#ffffff"
STROKE = "#e3e5ec"

STYLE = """
QMainWindow, QDialog { background: #f3f4f8; }
QWidget { color: #1a1d29; font-size: 14px; }
QWidget#sidebar { background: #ffffff; border-right: 1px solid #e3e5ec; }
QFrame#panel, QFrame#journeyPanel {
    background: #ffffff; border: 1px solid #e3e5ec; border-radius: 14px;
}
QFrame#journeyPanel { background: #f8f9fc; }
QFrame#inset {
    background: #f3f4f8; border: 1px solid #d8dbe4; border-radius: 10px;
}
QFrame#rule { background: #e3e5ec; min-height: 1px; max-height: 1px; border: 0; }
QLabel[look=brand] { font-size: 17px; font-weight: 700; }
QLabel[look=title] { font-size: 31px; font-weight: 700; }
QLabel[look=heading] { font-size: 20px; font-weight: 700; }
QLabel[look=subheading] { font-size: 14px; font-weight: 700; }
QLabel[look=muted] { color: #6b7280; }
QLabel[look=hint] { color: #6b7280; font-size: 12px; }
QLabel[look=error] { color: #dc2626; font-size: 12px; }
QLabel[look=warm] { color: #6b7280; font-size: 12px; }
QLabel[look=caption] { color: #6b7280; font-size: 12px; font-weight: 650; }
QLabel[look=mono] { color: #4b5563; font-family: 'Cascadia Mono', Consolas, monospace; font-size: 12px; }
QLabel[look=number] { font-family: 'Cascadia Mono', Consolas, monospace; font-size: 25px; font-weight: 650; }
QLabel[look=metric] { font-size: 23px; font-weight: 700; }
QLabel[tone] { border: 1px solid #d1d5db; border-radius: 11px; background: #f3f4f6;
    color: #374151; padding: 3px 9px; font-size: 12px; font-weight: 650; }
QLabel[tone=good] { color: #1a1d29; background: #f3f4f6; border-color: #d1d5db; }
QLabel[tone=warm] { color: #374151; background: #f3f4f6; border-color: #d1d5db; }
QLabel[tone=bad] { color: #dc2626; background: #fee2e2; border-color: #fecaca; }
QLabel[tone=accent] { color: #1a1d29; background: #f3f4f6; border-color: #d1d5db; }
QPushButton {
    padding: 0 12px; min-height: 36px; font-size: 13px; font-weight: 650;
    border-radius: 8px; border: 1px solid #d1d5db; background: #ffffff;
}
QPushButton:hover { background: #f3f4f6; border-color: #9ca3af; }
QPushButton:pressed { background: #e5e7eb; }
QPushButton:focus { border: 1px solid #111827; }
QPushButton:disabled { background: #f3f4f6; border-color: #e5e7eb; color: #9ca3af; }
QPushButton[variant=primary] { background: #111827; border-color: #111827; color: #ffffff; }
QPushButton[variant=primary]:hover { background: #000000; border-color: #000000; }
QPushButton[variant=primary]:pressed { background: #000000; }
QPushButton[variant=primary]:focus { border: 2px solid #9ca3af; }
QPushButton[variant=primary]:disabled { background: #d1d5db; border-color: #d1d5db; color: #6b7280; }
QPushButton[variant=danger] { color: #dc2626; background: #fee2e2; border-color: #fecaca; }
QPushButton[variant=danger]:hover { background: #fecaca; border-color: #fca5a5; }
QPushButton[variant=quiet] { background: transparent; color: #6b7280; }
QPushButton[variant=quiet]:hover { background: #f3f4f6; color: #1a1d29; }
QPushButton[variant=quiet]:disabled { background: transparent; color: #9ca3af; }
QPushButton[variant=nav] { background: transparent; color: #6b7280; text-align: left;
    padding-left: 11px; border-color: transparent; min-height: 42px; font-size: 14px; }
QPushButton[variant=nav]:hover { background: #f3f4f6; color: #1a1d29; }
QPushButton[variant=nav]:checked { background: #f3f4f6; color: #1a1d29; border-color: #d1d5db; }
QPushButton[variant=nav]:focus { border-color: #9ca3af; }
QPushButton[variant=small] { min-height: 28px; font-size: 12px; padding: 0 8px; }
QPushButton::menu-indicator { width: 11px; subcontrol-position: right center; right: 5px; }
QPushButton[hasMenu=true] { padding-right: 20px; }
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox {
    color: #1a1d29; background: #ffffff; border: 1px solid #d1d5db; border-radius: 7px;
    min-height: 34px; padding: 0 9px; selection-background-color: #d1d5db;
}
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus { border-color: #111827; }
QLineEdit:disabled, QSpinBox:disabled, QDoubleSpinBox:disabled, QComboBox:disabled { color: #9ca3af; }
QSpinBox QLineEdit, QDoubleSpinBox QLineEdit { background: transparent; border: none; padding: 0; min-height: 0; }
QComboBox::drop-down { width: 22px; border: 0; }
QComboBox QAbstractItemView { background: #ffffff; border: 1px solid #d1d5db;
    alternate-background-color: #f9fafb; selection-background-color: #e5e7eb; outline: 0; }
QListWidget, QTableWidget { background: transparent; border: 0; outline: 0; }
QListWidget:focus, QTableWidget:focus { border: 1px solid #111827; border-radius: 8px; }
QListWidget::item { border: 0; }
QTableWidget { gridline-color: #e5e7eb; alternate-background-color: #f9fafb; }
QTableWidget::item { padding: 6px; }
QTableWidget::item:selected { background: #e5e7eb; color: #1a1d29; }
QHeaderView::section { background: #f9fafb; color: #6b7280; padding: 7px;
    font-size: 12px; font-weight: 650; border: 0; border-bottom: 1px solid #e5e7eb; }
QScrollArea { border: 0; background: transparent; }
QScrollBar:vertical { background: transparent; width: 8px; margin: 1px; }
QScrollBar::handle:vertical { background: #d1d5db; border-radius: 3px; min-height: 24px; }
QScrollBar::handle:vertical:hover { background: #9ca3af; }
QScrollBar::add-line, QScrollBar::sub-line { height: 0; width: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }
QMenu { background: #ffffff; border: 1px solid #e5e7eb; border-radius: 7px; padding: 4px; }
QMenu::item { padding: 8px 17px; border-radius: 5px; }
QMenu::item:selected { background: #e5e7eb; }
QToolTip { background: #1a1d29; color: #ffffff; border: 1px solid #1a1d29; padding: 5px; }
"""


def variant(widget, name, value):
    if widget.property(name) != value:
        widget.setProperty(name, value)
        widget.style().unpolish(widget)
        widget.style().polish(widget)
        widget.update()


def label(text="", look="", wrap=False):
    widget = QLabel(text)
    if look:
        widget.setProperty("look", look)
    widget.setTextFormat(Qt.TextFormat.PlainText)
    widget.setWordWrap(wrap)
    return widget


def panel(kind="panel"):
    frame = QFrame()
    frame.setObjectName(kind)
    return frame


def badge(text, tone="neutral"):
    result = label(text)
    result.setProperty("tone", tone)
    result.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
    return result


def set_badge(widget, text, tone="neutral"):
    widget.setText(text)
    variant(widget, "tone", tone)


def action(text, style="secondary", symbol=None):
    # symbol is accepted (existing call sites still pass one) but deliberately not drawn -
    # plain text-only buttons read as an ordinary, unremarkable desktop app, not a designed one.
    button = QPushButton(text)
    button.setProperty("variant", style)
    button.setCursor(Qt.CursorShape.PointingHandCursor)
    return button


def duration(seconds):
    minutes, remainder = divmod(max(0, int(seconds)), 60)
    return f"{minutes}:{remainder:02}"


def icon(name, color=MINT, size=18):
    if name != "brand":
        # Only the window/taskbar mark is drawn - button icons are deliberately skipped
        # everywhere else so controls read as plain, ordinary text buttons.
        return QIcon()
    pixmap = QPixmap(size * 2, size * 2)
    pixmap.setDevicePixelRatio(2)
    pixmap.fill(Qt.GlobalColor.transparent)
    p = QPainter(pixmap)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    p.scale(size / 24, size / 24)
    p.setPen(QPen(QColor(color), 1.65, Qt.PenStyle.SolidLine,
                  Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))

    def path(*points):
        line = QPainterPath(QPointF(*points[0]))
        for point in points[1:]:
            line.lineTo(*point)
        p.drawPath(line)

    if name == "brand":
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor(MINT))
        p.drawRoundedRect(QRectF(0, 0, 24, 24), 6, 6)
        p.setPen(QPen(QColor("#ffffff"), 1.8, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        for x, height in zip((5.5, 8.75, 12, 15.25, 18.5), (3.5, 8, 13, 9.5, 5)):
            p.drawLine(QPointF(x, 12 - height / 2), QPointF(x, 12 + height / 2))
    elif name == "wave":
        path((2, 12), (5.5, 12), (8.5, 6), (11.5, 18), (15, 8), (18, 12), (22, 12))
    elif name == "relay":
        p.drawRoundedRect(QRectF(3, 4, 18, 6), 2, 2)
        p.drawRoundedRect(QRectF(3, 14, 18, 6), 2, 2)
        for y in (7, 17):
            p.drawPoint(QPointF(7, y))
            path((12, y), (17, y))
    elif name == "lab":
        path((9, 4), (15, 4))
        path((10, 4), (10, 10), (4, 19), (6, 21), (18, 21), (20, 19), (14, 10), (14, 4))
        path((8, 15), (16, 15))
    elif name == "folder":
        path((3, 19), (3, 6), (9, 6), (11, 9), (21, 9), (21, 19), (3, 19))
    elif name == "record":
        p.drawEllipse(QRectF(5, 5, 14, 14))
        p.setBrush(QColor(color))
        p.drawEllipse(QRectF(9, 9, 6, 6))
    elif name == "play":
        path((8, 5), (19, 12), (8, 19), (8, 5))
    elif name == "stop":
        p.drawRoundedRect(QRectF(6, 6, 12, 12), 1.2, 1.2)
    elif name == "send":
        path((5, 19), (19, 5), (19, 14))
        path((10, 5), (19, 5))
    elif name == "shield":
        path((12, 3), (20, 6), (19, 14), (16, 18), (12, 21), (8, 18),
             (5, 14), (4, 6), (12, 3))
        path((8.5, 12), (11, 14.5), (15.5, 9.5))
    elif name == "link":
        path((9, 13), (14, 8))
        path((11, 7), (15, 3), (19, 3), (21, 5), (21, 9), (17, 13))
        path((13, 17), (9, 21), (5, 21), (3, 19), (3, 15), (7, 11))
    elif name == "export":
        path((12, 3), (12, 15), (8, 11))
        path((12, 15), (16, 11))
        path((4, 15), (4, 20), (20, 20), (20, 15))
    elif name == "note":
        p.drawRoundedRect(QRectF(4, 5, 16, 12), 3, 3)
        path((8, 17), (8, 20), (12, 17))
        path((7, 11), (9, 11), (10.5, 8.5), (13, 13.5), (14.5, 11), (17, 11))
    elif name == "wifi":
        p.drawArc(QRectF(2.5, 5.5, 19, 19), 40 * 16, 100 * 16)
        p.drawArc(QRectF(6, 9, 12, 12), 40 * 16, 100 * 16)
        p.drawArc(QRectF(9.5, 12.5, 5, 5), 40 * 16, 100 * 16)
        p.setBrush(QColor(color))
        p.drawEllipse(QRectF(10.8, 17.5, 2.4, 2.4))
    p.end()
    return QIcon(pixmap)


class ComboBox(QComboBox):
    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        # Use the same chevron on Windows and Linux even with native light palettes.
        x, y = self.width() - 13, self.height() / 2
        painter.fillRect(QRectF(x - 6, y - 4, 12, 10), QColor("#ffffff"))
        painter.setPen(QPen(QColor(MUTED if self.isEnabled() else QUIET), 1.35,
                            Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        painter.drawLine(QPointF(x - 3, y - 1), QPointF(x, y + 2))
        painter.drawLine(QPointF(x, y + 2), QPointF(x + 3, y - 1))
        painter.end()


class Waveform(QWidget):
    def __init__(self):
        super().__init__()
        self.setMinimumHeight(112)
        self.setAccessibleName("Audio waveform")
        self.peaks = ()
        self.progress = None
        self.recording = False

    def set_audio(self, peaks, progress=None, recording=False):
        self.peaks = peaks
        self.progress = progress
        self.recording = recording
        self.update()

    def paintEvent(self, _event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        canvas = QRectF(self.rect()).adjusted(.5, .5, -.5, -.5)
        gradient = QLinearGradient(canvas.topLeft(), canvas.bottomRight())
        gradient.setColorAt(0, QColor("#f8f9fc"))
        gradient.setColorAt(1, QColor("#eef0f6"))
        p.setPen(QPen(QColor("#d8dbe4"), 1))
        p.setBrush(gradient)
        p.drawRoundedRect(canvas, 9, 9)
        plot = canvas.adjusted(15, 12, -15, -12)
        mid = plot.center().y()
        p.setPen(QPen(QColor("#dde1ea"), 1))
        for column in range(13):
            x = plot.left() + column * plot.width() / 12
            p.drawLine(QPointF(x, plot.top()), QPointF(x, plot.bottom()))
        for fraction in (0, .25, .5, .75, 1):
            y = plot.top() + fraction * plot.height()
            p.drawLine(QPointF(plot.left(), y), QPointF(plot.right(), y))
        color = ROSE if self.recording else MINT
        if self.peaks:
            step = plot.width() / len(self.peaks)
            for i, level in enumerate(self.peaks):
                amplitude = max(1.2, math.sqrt(level) * plot.height() * .46)
                x = plot.left() + (i + .5) * step
                tint = "#b7bdc9" if self.progress is not None and i / len(self.peaks) > self.progress else color
                p.setPen(QPen(QColor(tint), max(1.55, min(3, step * .49)),
                              Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
                p.drawLine(QPointF(x, mid - amplitude), QPointF(x, mid + amplitude))
        else:
            p.setPen(QPen(QColor("#b9c0cc"), 1.1))
            p.drawLine(QPointF(plot.left(), mid), QPointF(plot.right(), mid))
        if self.progress is not None:
            x = plot.left() + self.progress * plot.width()
            p.setPen(QPen(QColor("#1a1d29"), 1.3))
            p.drawLine(QPointF(x, plot.top()), QPointF(x, plot.bottom()))
        p.end()


class Route(QWidget):
    """Shows the selected note's direction, or the lab's three roles."""
    def __init__(self, big=False):
        super().__init__()
        self.big = big
        self.setMinimumHeight(123 if big else 86)
        self.sender = "A"
        self.status = "idle"
        self.bilateral = False
        self.set_route()

    def set_route(self, sender="A", status="idle", bilateral=False):
        self.sender = sender
        self.status = status
        self.bilateral = bilateral
        receiver = "B" if sender == "A" else "A"
        description = f"Endpoint {sender}, keyless relay M, endpoint {receiver}"
        if bilateral:
            description += ", both directions"
        self.setAccessibleName(description)
        self.update()

    def paintEvent(self, _event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        w = self.width()
        h = self.height()
        cy = h * (.42 if self.big else .39)
        radius = 24 if self.big else 17
        centers = (w * .165, w * .5, w * .835)
        receiver = "B" if self.sender == "A" else "A"
        note_color = {"good": MINT, "warm": AMBER, "bad": ROSE}.get(self.status, QUIET)
        for left, right in zip(centers, centers[1:]):
            x1, x2 = left + radius + 8, right - radius - 8
            midpoint = (x1 + x2) / 2
            lanes = ((cy - 4, 1), (cy + 4, -1)) if self.bilateral else ((cy, 1),)
            for y, direction in lanes:
                p.setPen(QPen(QColor(note_color), 1.3, Qt.PenStyle.DotLine))
                p.drawLine(QPointF(x1, y), QPointF(x2, y))
                p.setPen(QPen(QColor(note_color), 1.45))
                arrow = QPointF(midpoint + direction * 2, y)
                p.drawLine(QPointF(midpoint - direction * 3, y - 3), arrow)
                p.drawLine(arrow, QPointF(midpoint - direction * 3, y + 3))
        for index, (center, role) in enumerate(zip(centers, (self.sender, "M", receiver))):
            tint = LILAC if index == 1 else note_color
            fill = "#ede9fe" if index == 1 else "#dcfce7" if self.status == "good" else "#f3f4f6"
            p.setBrush(QColor(fill))
            p.setPen(QPen(QColor(tint), 1))
            rect = QRectF(center - radius, cy - radius, radius * 2, radius * 2)
            p.drawRoundedRect(rect, 11 if self.big else 8, 11 if self.big else 8)
            p.setPen(QColor(tint))
            p.setFont(QFont("Consolas", 16 if self.big else 11, QFont.Weight.DemiBold))
            p.drawText(rect, Qt.AlignmentFlag.AlignCenter, role)
            p.setPen(QColor(MUTED))
            p.setFont(QFont("Segoe UI", 10 if self.big else 8))
            below = QRectF(center - 56, cy + radius + 5, 112, 21)
            p.drawText(below, Qt.AlignmentFlag.AlignCenter, "Keyless relay" if index == 1 else f"Endpoint {role}")
        p.end()
