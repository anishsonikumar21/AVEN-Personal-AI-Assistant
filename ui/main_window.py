
import sys
import math
from datetime import datetime

from PySide6.QtCore import Qt, QTimer, QRectF
from PySide6.QtGui import (
    QColor, QPainter, QPen, QBrush,
    QLinearGradient, QRadialGradient, QPainterPath,
    QFont
)
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel,
    QVBoxLayout, QHBoxLayout, QGridLayout,
    QFrame, QPushButton, QLineEdit, QSizePolicy
)


# =========================================================
# AVEN COLORS
# =========================================================

BG = "#050817"
PANEL = "#0b1029"
PURPLE = "#8b35ff"
BLUE = "#168cff"
CYAN = "#00d9ff"
TEXT = "#f3f1ff"
MUTED = "#a5a6cf"


# =========================================================
# GLASS PANEL
# =========================================================

class GlassPanel(QFrame):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setStyleSheet("""
            QFrame {
                background-color: rgba(12, 17, 48, 225);
                border: 1px solid rgba(120, 90, 255, 150);
                border-radius: 20px;
            }
        """)


# =========================================================
# AVEN AVATAR
# =========================================================

class AvatarWidget(QWidget):

    def __init__(self):
        super().__init__()

        self.setMinimumSize(300, 390)
        self.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        self.phase = 0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(45)

    def animate(self):
        self.phase += 1
        self.update()

    def paintEvent(self, event):

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w = self.width()
        h = self.height()

        painter.scale(w / 500, h / 650)

        # Background glow
        glow = QRadialGradient(250, 300, 250)
        glow.setColorAt(0, QColor(83, 35, 210, 75))
        glow.setColorAt(0.6, QColor(25, 35, 110, 30))
        glow.setColorAt(1, QColor(0, 0, 0, 0))

        painter.fillRect(
            QRectF(0, 0, 500, 650),
            QBrush(glow)
        )

        # Animated rings
        pulse = 8 * math.sin(self.phase / 12)

        for radius in [165 + pulse, 185 + pulse, 205 + pulse]:

            pen = QPen(QColor(133, 57, 255, 100))
            pen.setWidth(3)

            painter.setPen(pen)
            painter.setBrush(Qt.BrushStyle.NoBrush)

            painter.drawEllipse(
                QRectF(
                    250 - radius,
                    290 - radius,
                    radius * 2,
                    radius * 2
                )
            )

        # Outer circle glow
        painter.setPen(QPen(QColor("#7935ff"), 5))
        painter.drawEllipse(QRectF(80, 120, 340, 340))

        # Body
        body = QPainterPath()
        body.moveTo(75, 640)
        body.lineTo(100, 500)
        body.quadTo(130, 430, 215, 420)
        body.lineTo(285, 420)
        body.quadTo(370, 430, 400, 500)
        body.lineTo(425, 640)
        body.closeSubpath()

        body_gradient = QLinearGradient(100, 420, 400, 640)
        body_gradient.setColorAt(0, QColor("#11163c"))
        body_gradient.setColorAt(0.5, QColor("#302078"))
        body_gradient.setColorAt(1, QColor("#080d27"))

        painter.setPen(QPen(QColor("#984bff"), 3))
        painter.setBrush(body_gradient)
        painter.drawPath(body)

        # Neck
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#e6a9a0"))
        painter.drawRoundedRect(
            QRectF(220, 350, 60, 95), 18, 18
        )

        # Hair behind head
        hair = QPainterPath()
        hair.moveTo(155, 180)
        hair.quadTo(90, 100, 155, 65)
        hair.quadTo(250, 15, 345, 75)
        hair.quadTo(425, 130, 355, 350)
        hair.lineTo(325, 420)
        hair.lineTo(135, 420)
        hair.lineTo(115, 280)
        hair.closeSubpath()

        painter.setBrush(QColor("#17102e"))
        painter.setPen(QPen(QColor("#6c3bd4"), 4))
        painter.drawPath(hair)

        # Face
        face_gradient = QLinearGradient(180, 150, 310, 360)
        face_gradient.setColorAt(0, QColor("#ffd1c1"))
        face_gradient.setColorAt(1, QColor("#d98f91"))

        painter.setBrush(face_gradient)
        painter.setPen(QPen(QColor("#f6b4ad"), 2))
        painter.drawEllipse(QRectF(165, 105, 170, 255))

        # Hair top
        top_hair = QPainterPath()
        top_hair.moveTo(160, 190)
        top_hair.quadTo(140, 70, 250, 70)
        top_hair.quadTo(360, 55, 355, 190)
        top_hair.quadTo(300, 130, 260, 145)
        top_hair.quadTo(205, 125, 160, 190)
        top_hair.closeSubpath()

        painter.setBrush(QColor("#19112f"))
        painter.setPen(QPen(QColor("#5634a3"), 3))
        painter.drawPath(top_hair)

        # Eyes
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#28172b"))

        painter.drawEllipse(QRectF(195, 220, 27, 12))
        painter.drawEllipse(QRectF(280, 220, 27, 12))

        painter.setBrush(QColor("#ffffff"))
        painter.drawEllipse(QRectF(202, 221, 6, 6))
        painter.drawEllipse(QRectF(287, 221, 6, 6))

        # Nose
        painter.setPen(QPen(QColor("#b96f79"), 2))
        painter.drawLine(251, 230, 245, 260)

        # Smile
        smile = QPainterPath()
        smile.moveTo(225, 285)
        smile.quadTo(250, 305, 278, 285)

        painter.setPen(QPen(QColor("#a83c69"), 3))
        painter.drawPath(smile)

        # Hair sides
        painter.setBrush(QColor("#211439"))
        painter.setPen(QPen(QColor("#6b40c5"), 3))

        painter.drawEllipse(QRectF(145, 160, 42, 155))
        painter.drawEllipse(QRectF(313, 150, 42, 165))

        # Headphones
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(QColor("#8f43ff"), 12))
        painter.drawArc(QRectF(145, 55, 210, 230), 0, 180 * 16)

        painter.setBrush(QColor("#401b91"))
        painter.setPen(QPen(QColor("#b17aff"), 4))
        painter.drawRoundedRect(
            QRectF(130, 170, 40, 95), 15, 15
        )
        painter.drawRoundedRect(
            QRectF(330, 170, 40, 95), 15, 15
        )

        # AVEN logo on outfit
        painter.setPen(QColor("#c7a0ff"))
        painter.setFont(QFont("Arial", 30, QFont.Weight.Bold))
        painter.drawText(QRectF(190, 480, 120, 55),
                         Qt.AlignmentFlag.AlignCenter, "A")

        painter.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        painter.drawText(QRectF(190, 520, 120, 25),
                         Qt.AlignmentFlag.AlignCenter, "AVEN")


# =========================================================
# SYSTEM GAUGE
# =========================================================

class SystemGauge(QWidget):

    def __init__(self, title, icon):
        super().__init__()

        self.value = 0
        self.title = title
        self.icon = icon

        self.setMinimumSize(95, 125)

    def set_value(self, value):
        self.value = max(0, min(100, int(value)))
        self.update()

    def paintEvent(self, event):

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        center_x = self.width() / 2
        center_y = 43

        rect = QRectF(
            center_x - 32,
            center_y - 32,
            64,
            64
        )

        painter.setPen(QPen(QColor("#242b55"), 7))
        painter.drawArc(rect, 0, 360 * 16)

        color = QColor(CYAN if self.value < 75 else "#ffb83d")

        painter.setPen(QPen(color, 7, Qt.PenStyle.SolidLine,
                            Qt.PenCapStyle.RoundCap))

        painter.drawArc(
            rect,
            90 * 16,
            -int(self.value * 3.6 * 16)
        )

        painter.setPen(QColor(TEXT))
        painter.setFont(QFont("Arial", 13, QFont.Weight.Bold))

        painter.drawText(
            QRectF(center_x - 30, center_y - 13, 60, 28),
            Qt.AlignmentFlag.AlignCenter,
            f"{self.value}%"
        )

        painter.setPen(QColor(MUTED))
        painter.setFont(QFont("Arial", 11))

        painter.drawText(
            QRectF(0, 85, self.width(), 25),
            Qt.AlignmentFlag.AlignCenter,
            self.title
        )


# =========================================================
# MAIN WINDOW
# =========================================================

class AvenWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("AVEN - Personal AI Assistant")
        self.resize(1600, 950)
        self.setMinimumSize(1250, 760)

        self.setStyleSheet("""
            QMainWindow {
                background: #050817;
            }

            QLabel {
                color: #f3f1ff;
                background: transparent;
                border: none;
            }

            QPushButton {
                color: #dcd9ff;
                background: rgba(20, 23, 65, 210);
                border: 1px solid #302b72;
                border-radius: 12px;
                padding: 12px;
                text-align: left;
                font-size: 14px;
            }

            QPushButton:hover {
                background: #30116b;
                border: 1px solid #9a51ff;
                color: white;
            }

            QLineEdit {
                color: white;
                background: #101638;
                border: 1px solid #7437d8;
                border-radius: 18px;
                padding: 17px;
                font-size: 15px;
            }
        """)

        self.build_ui()
        self.start_clock()
        self.start_system_monitor()

    # =====================================================
    # BUILD UI
    # =====================================================

    def build_ui(self):

        root = QWidget()
        self.setCentralWidget(root)

        main_layout = QHBoxLayout(root)
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(14)

        # SIDEBAR
        sidebar = QFrame()
        sidebar.setFixedWidth(190)

        sidebar.setStyleSheet("""
            QFrame {
                background: #090d25;
                border: 1px solid #30236b;
                border-radius: 20px;
            }
        """)

        side_layout = QVBoxLayout(sidebar)
        side_layout.setContentsMargins(12, 22, 12, 18)
        side_layout.setSpacing(13)

        logo = QLabel("✦ AVEN")
        logo.setStyleSheet("""
            color: white;
            font-size: 29px;
            font-weight: bold;
            padding: 10px;
        """)

        subtitle = QLabel("PERSONAL AI ASSISTANT")
        subtitle.setStyleSheet(
            "color: #9e91d8; font-size: 9px; padding-left: 10px;"
        )

        side_layout.addWidget(logo)
        side_layout.addWidget(subtitle)
        side_layout.addSpacing(30)

        menu_items = [
            "⌂    Home",
            "▣    Chat",
            "▦    Apps",
            "♩    Voice",
            "▤    System",
            "⚙    Settings"
        ]

        for index, item in enumerate(menu_items):

            button = QPushButton(item)
            button.setMinimumHeight(53)

            if index == 0:
                button.setStyleSheet("""
                    QPushButton {
                        background: #4910ae;
                        border: 1px solid #b36bff;
                        color: white;
                        font-weight: bold;
                    }
                """)

            side_layout.addWidget(button)

        side_layout.addStretch()

        tagline = QLabel("Always Here...\nFor You Boss ❤️")
        tagline.setStyleSheet("""
            color: #b4a1ff;
            font-size: 14px;
            padding: 10px;
        """)

        side_layout.addWidget(tagline)

        wave = QLabel("▁▃▅▇▅▃▆▇▅▃▁")
        wave.setStyleSheet("""
            color: #a72cff;
            font-size: 25px;
            padding: 8px;
        """)

        side_layout.addWidget(wave)

        main_layout.addWidget(sidebar)

        # CONTENT AREA
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(14)

        # TOP BAR
        top = QHBoxLayout()

        greeting_box = QVBoxLayout()

        greeting = QLabel("Hello Boss! 👋")
        greeting.setStyleSheet("""
            font-size: 34px;
            font-weight: bold;
            color: white;
        """)

        description = QLabel(
            "I'm AVEN, your personal AI assistant.\n"
            "How can I help you today?"
        )

        description.setStyleSheet("""
            color: #b8b7df;
            font-size: 17px;
            line-height: 1.5;
        """)

        greeting_box.addWidget(greeting)
        greeting_box.addWidget(description)

        top.addLayout(greeting_box)
        top.addStretch()

        clock_box = GlassPanel()
        clock_box.setFixedWidth(220)

        clock_layout = QVBoxLayout(clock_box)

        self.clock_label = QLabel()
        self.clock_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.clock_label.setStyleSheet(
            "font-size: 27px; font-weight: bold;"
        )

        self.date_label = QLabel()
        self.date_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.date_label.setStyleSheet(
            "color: #aaa9d5; font-size: 12px;"
        )

        clock_layout.addWidget(self.clock_label)
        clock_layout.addWidget(self.date_label)

        top.addWidget(clock_box)

        content_layout.addLayout(top)

        # MIDDLE AREA
        middle = QHBoxLayout()
        middle.setSpacing(14)

        # AVATAR
        avatar_panel = QWidget()
        avatar_layout = QVBoxLayout(avatar_panel)
        avatar_layout.setContentsMargins(0, 0, 0, 0)

        self.avatar = AvatarWidget()
        avatar_layout.addWidget(self.avatar)

        middle.addWidget(avatar_panel, 5)

        # CENTER INFORMATION
        center = QVBoxLayout()
        center.setSpacing(14)

        status_panel = GlassPanel()
        status_layout = QVBoxLayout(status_panel)

        status_heading = QHBoxLayout()

        status_dot = QLabel("●")
        status_dot.setStyleSheet("color: #00e99a; font-size: 18px;")

        status_title = QLabel("System Status")
        status_title.setStyleSheet(
            "font-size: 18px; font-weight: bold;"
        )

        status_heading.addWidget(status_dot)
        status_heading.addWidget(status_title)
        status_heading.addStretch()

        status_layout.addLayout(status_heading)

        gauges = QHBoxLayout()

        self.cpu_gauge = SystemGauge("CPU", "CPU")
        self.ram_gauge = SystemGauge("RAM", "RAM")
        self.disk_gauge = SystemGauge("Disk", "Disk")

        for gauge in [
            self.cpu_gauge,
            self.ram_gauge,
            self.disk_gauge
        ]:
            gauges.addWidget(gauge)

        status_layout.addLayout(gauges)

        center.addWidget(status_panel)

        # CONNECTION PANEL
        connection_panel = GlassPanel()
        connection_layout = QVBoxLayout(connection_panel)

        connection_title = QLabel("AVEN CONNECTION")
        connection_title.setStyleSheet(
            "font-size: 16px; font-weight: bold;"
        )

        self.connection_status = QLabel("● SYSTEM ONLINE")
        self.connection_status.setStyleSheet(
            "color: #00e99a; font-size: 15px;"
        )

        self.status_label = QLabel("READY")
        self.status_label.setStyleSheet(
            "color: #9c8bff; font-size: 14px;"
        )

        connection_layout.addWidget(connection_title)
        connection_layout.addWidget(self.connection_status)
        connection_layout.addWidget(self.status_label)

        center.addWidget(connection_panel)
        center.addStretch()

        middle.addLayout(center, 5)

        # QUICK ACTIONS
        quick_panel = GlassPanel()
        quick_panel.setMinimumWidth(215)
        quick_panel.setMaximumWidth(260)

        quick_layout = QVBoxLayout(quick_panel)
        quick_layout.setContentsMargins(15, 18, 15, 18)

        quick_title = QLabel("⚡  Quick Actions")
        quick_title.setStyleSheet(
            "font-size: 18px; font-weight: bold;"
        )

        quick_layout.addWidget(quick_title)

        actions = [
            "🌐   Open Browser",
            "💻   Open VS Code",
            "🎵   Play Music",
            "🌤   Check Weather",
            "📸   Take Screenshot",
            "⏻   Shutdown"
        ]

        for action in actions:
            btn = QPushButton(action)
            btn.setMinimumHeight(49)
            quick_layout.addWidget(btn)

        quick_layout.addStretch()

        middle.addWidget(quick_panel, 3)

        content_layout.addLayout(middle, 1)

        # COMMAND INPUT BAR
        command_panel = GlassPanel()
        command_layout = QHBoxLayout(command_panel)
        command_layout.setContentsMargins(15, 12, 15, 12)

        self.mic_button = QPushButton("🎙")
        self.mic_button.setFixedSize(75, 70)
        self.mic_button.setStyleSheet("""
            QPushButton {
                background: #27116e;
                border: 2px solid #9b4aff;
                border-radius: 35px;
                font-size: 27px;
            }
        """)

        self.command_input = QLineEdit()
        self.command_input.setPlaceholderText(
            "Tap to speak or type your command..."
        )

        send_button = QPushButton("➤")
        send_button.setFixedSize(65, 60)
        send_button.setStyleSheet("""
            QPushButton {
                background: #7126e9;
                border: none;
                border-radius: 30px;
                font-size: 24px;
            }
        """)

        command_layout.addWidget(self.mic_button)
        command_layout.addWidget(self.command_input, 1)
        command_layout.addWidget(send_button)

        content_layout.addWidget(command_panel)

        # LISTENING WAVEFORM
        waveform_panel = GlassPanel()
        waveform_panel.setFixedHeight(55)

        waveform_layout = QHBoxLayout(waveform_panel)
        waveform_layout.setContentsMargins(15, 5, 15, 5)

        self.waveform_label = QLabel(
            "▂ ▄ ▆ █ ▇ ▅ ▃ ▅ ▇ █ ▆ ▄ ▂"
        )
        self.waveform_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )
        self.waveform_label.setStyleSheet("""
            color: #a63dff;
            font-size: 23px;
            font-weight: bold;
        """)

        self.listening_label = QLabel("♪  LISTENING...")
        self.listening_label.setStyleSheet(
            "color: #e5ddff; font-size: 14px;"
        )

        waveform_layout.addWidget(self.waveform_label, 1)
        waveform_layout.addWidget(self.listening_label)

        content_layout.addWidget(waveform_panel)

        main_layout.addWidget(content, 1)

    # =====================================================
    # CLOCK
    # =====================================================

    def start_clock(self):

        self.clock_timer = QTimer(self)
        self.clock_timer.timeout.connect(self.update_clock)
        self.clock_timer.start(1000)

        self.update_clock()

    def update_clock(self):

        now = datetime.now()

        self.clock_label.setText(
            now.strftime("%I:%M %p")
        )

        self.date_label.setText(
            now.strftime("%a, %d %b %Y")
        )

    # =====================================================
    # SYSTEM MONITOR
    # =====================================================

    def start_system_monitor(self):

        self.monitor_timer = QTimer(self)
        self.monitor_timer.timeout.connect(
            self.update_system_stats
        )
        self.monitor_timer.start(2000)

        self.update_system_stats()

    def update_system_stats(self):

        try:
            import psutil

            cpu = psutil.cpu_percent()
            ram = psutil.virtual_memory().percent
            disk = psutil.disk_usage("C:\\").percent

            self.cpu_gauge.set_value(cpu)
            self.ram_gauge.set_value(ram)
            self.disk_gauge.set_value(disk)

        except Exception:
            pass

    # =====================================================
    # WORKER STATUS CONNECTION
    # =====================================================

    def set_status(self, status):

        self.status_label.setText(status)

        status_upper = status.upper()

        if status_upper == "LISTENING":
            self.listening_label.setText("♪  LISTENING...")
            self.listening_label.setStyleSheet(
                "color: #00d9ff; font-size: 14px;"
            )

        elif status_upper == "PROCESSING":
            self.listening_label.setText("◈  PROCESSING...")
            self.listening_label.setStyleSheet(
                "color: #c18aff; font-size: 14px;"
            )

        elif status_upper == "SPEAKING":
            self.listening_label.setText("♫  AVEN SPEAKING...")
            self.listening_label.setStyleSheet(
                "color: #00e99a; font-size: 14px;"
            )

        elif status_upper == "OFFLINE":
            self.listening_label.setText("●  SYSTEM OFFLINE")
            self.listening_label.setStyleSheet(
                "color: #ff647c; font-size: 14px;"
            )

        else:
            self.listening_label.setText("●  SYSTEM ONLINE")


# =========================================================
# TEST MODE
# =========================================================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = AvenWindow()
    window.show()

    sys.exit(app.exec())
