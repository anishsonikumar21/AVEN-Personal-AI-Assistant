import sys
import math
import random

from PySide6.QtCore import Qt, QTimer, QPointF, QRectF
from PySide6.QtGui import (
    QPainter,
    QColor,
    QFont,
    QPen,
    QLinearGradient,
    QRadialGradient,
    QPainterPath,
)
from PySide6.QtWidgets import QApplication, QWidget


AVEN_PARTICLE_SEED = 78421


class AvenWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("AVEN — Your Personal AI Assistant")
        self.setMinimumSize(1180, 720)
        self.resize(1440, 860)

        self.status = "SYSTEM ONLINE"
        self.active_page = "HOME"

        self.frame = 0

        self.cpu = 28
        self.memory = 42
        self.ai_load = 16
        self.voice_engine = 100
        self.voice_level = 40

        random.seed(AVEN_PARTICLE_SEED)

        self.particles = []

        for _ in range(120):
            self.particles.append({
                "x": random.random(),
                "y": random.random(),
                "speed": 0.0005 + random.random() * 0.0015,
                "size": 0.7 + random.random() * 2,
                "phase": random.random() * math.pi * 2
            })

        self.setMouseTracking(True)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(33)

        self.setStyleSheet("""
            QWidget {
                background: #030611;
                color: white;
            }
        """)

    # ============================================================
    # PUBLIC API
    # ============================================================

    def set_status(self, status):
        self.status = str(status).upper()
        self.update()

    # ============================================================
    # ANIMATION
    # ============================================================

    def animate(self):

        self.frame += 1

        t = self.frame / 30.0

        self.cpu = 24 + int(
            12 * (math.sin(t * 1.7) + 1) / 2
        )

        self.memory = 38 + int(
            10 * (math.sin(t * 0.8 + 1) + 1) / 2
        )

        self.ai_load = 10 + int(
            18 * (math.sin(t * 2.0) + 1) / 2
        )

        self.voice_level = 25 + int(
            55 * (math.sin(t * 4.2) + 1) / 2
        )

        for particle in self.particles:

            particle["y"] += particle["speed"]

            if particle["y"] > 1.05:
                particle["y"] = -0.05
                particle["x"] = random.random()

        self.update()

    # ============================================================
    # HELPERS
    # ============================================================

    def color(self, r, g, b, a=255):
        return QColor(r, g, b, a)

    def set_font(self, size, bold=False):

        font = QFont("Segoe UI", size)
        font.setBold(bold)

        return font

    def draw_text(
        self,
        painter,
        x,
        y,
        text,
        size=12,
        color=(235, 242, 255),
        bold=False
    ):

        painter.setPen(self.color(*color))
        painter.setFont(self.set_font(size, bold))

        painter.drawText(
            int(x),
            int(y),
            str(text)
        )

    def panel(
        self,
        painter,
        rect,
        radius=20,
        alpha=190
    ):

        painter.setBrush(
            self.color(7, 12, 34, alpha)
        )

        painter.setPen(
            QPen(
                self.color(90, 130, 255, 70),
                1
            )
        )

        painter.drawRoundedRect(
            rect,
            radius,
            radius
        )

        painter.setBrush(Qt.NoBrush)

        painter.setPen(
            QPen(
                self.color(120, 180, 255, 18),
                1
            )
        )

        painter.drawRoundedRect(
            QRectF(
                rect.x() + 1,
                rect.y() + 1,
                rect.width() - 2,
                rect.height() - 2
            ),
            radius - 1,
            radius - 1
        )

    def glow_dot(
        self,
        painter,
        x,
        y,
        rgb,
        radius=4
    ):

        painter.setPen(Qt.NoPen)

        for r, alpha in [
            (radius * 4, 12),
            (radius * 2.5, 25),
            (radius * 1.6, 55)
        ]:

            painter.setBrush(
                self.color(
                    rgb[0],
                    rgb[1],
                    rgb[2],
                    alpha
                )
            )

            painter.drawEllipse(
                QPointF(x, y),
                r,
                r
            )

        painter.setBrush(
            self.color(
                rgb[0],
                rgb[1],
                rgb[2],
                235
            )
        )

        painter.drawEllipse(
            QPointF(x, y),
            radius,
            radius
        )

    # ============================================================
    # PAINT EVENT
    # ============================================================

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.Antialiasing
        )

        width = self.width()
        height = self.height()

        self.draw_background(
            painter,
            width,
            height
        )

        self.draw_sidebar(
            painter,
            height
        )

        self.draw_header(
            painter,
            width
        )

        self.draw_avatar(
            painter,
            width,
            height
        )

        self.draw_system_monitor(
            painter,
            width
        )

        self.draw_quick_actions(
            painter,
            width
        )

        self.draw_voice_settings(
            painter
        )

        self.draw_recent_activity(
            painter,
            width
        )

        self.draw_voice_card(
            painter,
            width,
            height
        )

        self.draw_bottom_status(
            painter,
            width,
            height
        )

        painter.end()

    # ============================================================
    # BACKGROUND
    # ============================================================

    def draw_background(
        self,
        painter,
        width,
        height
    ):

        gradient = QLinearGradient(
            0,
            0,
            width,
            height
        )

        gradient.setColorAt(
            0,
            self.color(2, 5, 18)
        )

        gradient.setColorAt(
            0.45,
            self.color(4, 8, 25)
        )

        gradient.setColorAt(
            1,
            self.color(14, 4, 30)
        )

        painter.fillRect(
            0,
            0,
            width,
            height,
            gradient
        )

        # Blue glow

        glow = QRadialGradient(
            QPointF(
                width * 0.53,
                height * 0.46
            ),
            400
        )

        glow.setColorAt(
            0,
            self.color(30, 130, 255, 55)
        )

        glow.setColorAt(
            0.45,
            self.color(90, 70, 255, 25)
        )

        glow.setColorAt(
            1,
            self.color(0, 0, 0, 0)
        )

        painter.fillRect(
            0,
            0,
            width,
            height,
            glow
        )

        # Purple glow

        glow2 = QRadialGradient(
            QPointF(
                width * 0.88,
                height * 0.18
            ),
            350
        )

        glow2.setColorAt(
            0,
            self.color(220, 40, 240, 38)
        )

        glow2.setColorAt(
            1,
            self.color(0, 0, 0, 0)
        )

        painter.fillRect(
            0,
            0,
            width,
            height,
            glow2
        )

        # Stars

        for particle in self.particles:

            x = particle["x"] * width
            y = particle["y"] * height

            pulse = (
                math.sin(
                    self.frame * 0.035
                    + particle["phase"]
                ) + 1
            ) / 2

            alpha = int(
                20 + pulse * 75
            )

            painter.setPen(Qt.NoPen)

            painter.setBrush(
                self.color(
                    110,
                    175,
                    255,
                    alpha
                )
            )

            painter.drawEllipse(
                QPointF(x, y),
                particle["size"],
                particle["size"]
            )

        # Grid

        painter.setPen(
            QPen(
                self.color(
                    90,
                    120,
                    190,
                    7
                ),
                1
            )
        )

        for x in range(0, width, 48):

            painter.drawLine(
                x,
                0,
                x,
                height
            )

        for y in range(0, height, 48):

            painter.drawLine(
                0,
                y,
                width,
                y
            )

        # Outer border

        painter.setBrush(Qt.NoBrush)

        painter.setPen(
            QPen(
                self.color(
                    80,
                    130,
                    255,
                    90
                ),
                1
            )
        )

        painter.drawRoundedRect(
            QRectF(
                9,
                9,
                width - 18,
                height - 18
            ),
            18,
            18
        )

    # ============================================================
    # SIDEBAR
    # ============================================================

    def draw_sidebar(
        self,
        painter,
        height
    ):

        rect = QRectF(
            18,
            18,
            260,
            height - 36
        )

        self.panel(
            painter,
            rect,
            22,
            225
        )

        # Logo

        self.draw_logo(
            painter,
            62,
            78
        )

        self.draw_text(
            painter,
            98,
            76,
            "AVEN",
            34,
            (245, 244, 255),
            True
        )

        self.draw_text(
            painter,
            100,
            98,
            "PERSONAL AI ASSISTANT",
            9,
            (122, 150, 205),
            True
        )

        menu = [
            ("⌂", "Home", "Dashboard"),
            ("☵", "Chat", "Talk with AVEN"),
            ("▦", "Apps", "Open Applications"),
            ("♩", "Voice", "Voice Settings"),
            ("⚙", "Settings", "System Settings"),
        ]

        start_y = 160

        for index, item in enumerate(menu):

            icon = item[0]
            title = item[1]
            subtitle = item[2]

            y = start_y + index * 78

            active = (
                self.active_page.lower()
                == title.lower()
            )

            if active:

                gradient = QLinearGradient(
                    30,
                    y,
                    256,
                    y + 60
                )

                gradient.setColorAt(
                    0,
                    self.color(
                        75,
                        45,
                        255,
                        115
                    )
                )

                gradient.setColorAt(
                    1,
                    self.color(
                        45,
                        130,
                        255,
                        75
                    )
                )

                painter.setBrush(
                    gradient
                )

                painter.setPen(
                    QPen(
                        self.color(
                            110,
                            80,
                            255,
                            150
                        ),
                        1
                    )
                )

                painter.drawRoundedRect(
                    QRectF(
                        30,
                        y,
                        226,
                        62
                    ),
                    17,
                    17
                )

            icon_color = (
                (190, 230, 255)
                if active
                else
                (115, 140, 195)
            )

            self.draw_text(
                painter,
                52,
                y + 29,
                icon,
                23,
                icon_color,
                True
            )

            self.draw_text(
                painter,
                96,
                y + 25,
                title,
                13,
                (238, 242, 255)
                if active
                else
                (190, 202, 230),
                True
            )

            self.draw_text(
                painter,
                96,
                y + 46,
                subtitle,
                8,
                (125, 170, 255)
                if active
                else
                (100, 120, 160)
            )

        # Quote

        self.draw_text(
            painter,
            48,
            height - 125,
            "“ Smarter",
            15,
            (120, 145, 220)
        )

        self.draw_text(
            painter,
            72,
            height - 101,
            "Together ”",
            15,
            (120, 145, 220)
        )

        # Waveform

        for i in range(31):

            wave = (
                math.sin(
                    self.frame * 0.08
                    + i * 0.55
                ) + 1
            ) / 2

            bar_height = (
                3 + wave * 22
            )

            painter.setPen(
                QPen(
                    self.color(
                        85,
                        70,
                        255,
                        130
                    ),
                    2
                )
            )

            x = 47 + i * 5

            painter.drawLine(
                QPointF(
                    x,
                    height - 66
                    - bar_height / 2
                ),
                QPointF(
                    x,
                    height - 66
                    + bar_height / 2
                )
            )

        self.draw_text(
            painter,
            48,
            height - 30,
            "AVEN v1.0.0",
            8,
            (80, 105, 155),
            True
        )

    # ============================================================
    # LOGO
    # ============================================================

    def draw_logo(
        self,
        painter,
        cx,
        cy
    ):

        glow = QRadialGradient(
            QPointF(cx, cy),
            40
        )

        glow.setColorAt(
            0,
            self.color(
                75,
                105,
                255,
                80
            )
        )

        glow.setColorAt(
            1,
            self.color(
                0,
                0,
                0,
                0
            )
        )

        painter.fillRect(
            QRectF(
                cx - 42,
                cy - 42,
                84,
                84
            ),
            glow
        )

        path = QPainterPath()

        path.moveTo(
            cx - 20,
            cy + 22
        )

        path.lineTo(
            cx,
            cy - 25
        )

        path.lineTo(
            cx + 20,
            cy + 22
        )

        path.lineTo(
            cx + 10,
            cy + 22
        )

        path.lineTo(
            cx,
            cy + 1
        )

        path.lineTo(
            cx - 10,
            cy + 22
        )

        path.closeSubpath()

        gradient = QLinearGradient(
            cx - 20,
            cy - 25,
            cx + 20,
            cy + 22
        )

        gradient.setColorAt(
            0,
            self.color(
                65,
                230,
                255
            )
        )

        gradient.setColorAt(
            0.5,
            self.color(
                85,
                80,
                255
            )
        )

        gradient.setColorAt(
            1,
            self.color(
                230,
                65,
                245
            )
        )

        painter.setBrush(
            gradient
        )

        painter.setPen(Qt.NoPen)

        painter.drawPath(path)

    # ============================================================
    # HEADER
    # ============================================================

    def draw_header(
        self,
        painter,
        width
    ):

        x = 590

        self.draw_text(
            painter,
            x,
            64,
            "✦",
            24,
            (120, 105, 255),
            True
        )

        self.draw_text(
            painter,
            x + 42,
            57,
            "Good Evening, Boss",
            22,
            (244, 245, 255),
            True
        )

        self.draw_text(
            painter,
            x + 42,
            80,
            "Your AI assistant is always here...",
            10,
            (115, 140, 190)
        )

        # Online pill

        box = QRectF(
            width - 250,
            32,
            165,
            40
        )

        painter.setBrush(
            self.color(
                8,
                27,
                45,
                190
            )
        )

        painter.setPen(
            QPen(
                self.color(
                    45,
                    210,
                    190,
                    110
                ),
                1
            )
        )

        painter.drawRoundedRect(
            box,
            20,
            20
        )

        self.glow_dot(
            painter,
            width - 228,
            52,
            (60, 235, 185),
            4
        )

        self.draw_text(
            painter,
            width - 214,
            57,
            self.status,
            9,
            (135, 235, 210),
            True
        )

        # Window buttons

        self.draw_text(
            painter,
            width - 75,
            57,
            "—",
            13,
            (125, 140, 175)
        )

        self.draw_text(
            painter,
            width - 48,
            57,
            "□",
            11,
            (125, 140, 175)
        )

        self.draw_text(
            painter,
            width - 23,
            57,
            "×",
            14,
            (170, 145, 190)
        )

    # ============================================================
    # AVEN AVATAR
    # ============================================================

    def draw_avatar(
        self,
        painter,
        width,
        height
    ):

        cx = 720
        cy = 380

        # Glow

        glow = QRadialGradient(
            QPointF(
                cx,
                cy - 40
            ),
            300
        )

        glow.setColorAt(
            0,
            self.color(
                40,
                160,
                255,
                65
            )
        )

        glow.setColorAt(
            0.4,
            self.color(
                95,
                75,
                255,
                32
            )
        )

        glow.setColorAt(
            1,
            self.color(
                0,
                0,
                0,
                0
            )
        )

        painter.fillRect(
            QRectF(
                cx - 310,
                cy - 310,
                620,
                620
            ),
            glow
        )

        # Rings

        rings = [
            (205, 250, 0.018),
            (245, 185, -0.014),
            (170, 275, 0.024),
        ]

        for rx, ry, speed in rings:

            painter.save()

            painter.translate(
                cx,
                cy - 42
            )

            painter.rotate(
                self.frame * speed
            )

            painter.setBrush(Qt.NoBrush)

            painter.setPen(
                QPen(
                    self.color(
                        55,
                        190,
                        255,
                        75
                    ),
                    1.5
                )
            )

            painter.drawEllipse(
                QRectF(
                    -rx,
                    -ry,
                    rx * 2,
                    ry * 2
                )
            )

            painter.restore()

        # Orbit particles

        for i in range(22):

            angle = (
                self.frame * 0.015
                + i * math.pi * 2 / 22
            )

            radius = (
                205
                + 17 * math.sin(
                    self.frame * 0.025 + i
                )
            )

            x = (
                cx
                + math.cos(angle) * radius
            )

            y = (
                cy - 42
                + math.sin(angle)
                * radius
                * 0.73
            )

            self.glow_dot(
                painter,
                x,
                y,
                (85, 180, 255),
                1.8
            )

        self.draw_hologram_face(
            painter,
            cx,
            cy - 42
        )

        # Name plate

        plate = QRectF(
            cx - 125,
            cy + 235,
            250,
            55
        )

        painter.setBrush(
            self.color(
                8,
                15,
                42,
                205
            )
        )

        painter.setPen(
            QPen(
                self.color(
                    80,
                    145,
                    255,
                    100
                ),
                1
            )
        )

        painter.drawRoundedRect(
            plate,
            18,
            18
        )

        self.draw_text(
            painter,
            cx - 45,
            cy + 266,
            "AVEN",
            27,
            (130, 190, 255),
            True
        )

        self.draw_text(
            painter,
            cx - 92,
            cy + 284,
            "YOUR PERSONAL AI ASSISTANT",
            7,
            (95, 130, 195),
            True
        )

    # ============================================================
    # HOLOGRAM FACE
    # ============================================================

    def draw_hologram_face(
        self,
        painter,
        cx,
        cy
    ):

        # Head glow

        glow = QRadialGradient(
            QPointF(
                cx,
                cy - 92
            ),
            120
        )

        glow.setColorAt(
            0,
            self.color(
                100,
                220,
                255,
                60
            )
        )

        glow.setColorAt(
            0.5,
            self.color(
                105,
                90,
                255,
                25
            )
        )

        glow.setColorAt(
            1,
            self.color(
                0,
                0,
                0,
                0
            )
        )

        painter.fillRect(
            QRectF(
                cx - 130,
                cy - 220,
                260,
                250
            ),
            glow
        )

        # Body

        body = QPainterPath()

        body.moveTo(
            cx - 118,
            cy + 220
        )

        body.cubicTo(
            cx - 112,
            cy + 135,
            cx - 78,
            cy + 80,
            cx - 38,
            cy + 55
        )

        body.cubicTo(
            cx - 20,
            cy + 45,
            cx + 20,
            cy + 45,
            cx + 38,
            cy + 55
        )

        body.cubicTo(
            cx + 78,
            cy + 80,
            cx + 112,
            cy + 135,
            cx + 118,
            cy + 220
        )

        body.closeSubpath()

        gradient = QLinearGradient(
            cx,
            cy + 50,
            cx,
            cy + 220
        )

        gradient.setColorAt(
            0,
            self.color(
                55,
                190,
                255,
                72
            )
        )

        gradient.setColorAt(
            0.55,
            self.color(
                85,
                80,
                255,
                45
            )
        )

        gradient.setColorAt(
            1,
            self.color(
                220,
                45,
                220,
                18
            )
        )

        painter.setBrush(
            gradient
        )

        painter.setPen(
            QPen(
                self.color(
                    95,
                    215,
                    255,
                    105
                ),
                1.5
            )
        )

        painter.drawPath(body)

        # Neck

        painter.setBrush(
            self.color(
                85,
                180,
                240,
                45
            )
        )

        painter.setPen(Qt.NoPen)

        painter.drawRoundedRect(
            QRectF(
                cx - 22,
                cy + 25,
                44,
                55
            ),
            14,
            14
        )

        # Hair back

        hair = QPainterPath()

        hair.moveTo(
            cx - 73,
            cy - 62
        )

        hair.cubicTo(
            cx - 100,
            cy - 135,
            cx - 62,
            cy - 184,
            cx,
            cy - 178
        )

        hair.cubicTo(
            cx + 65,
            cy - 184,
            cx + 101,
            cy - 130,
            cx + 73,
            cy - 62
        )

        hair.cubicTo(
            cx + 90,
            cy + 10,
            cx + 74,
            cy + 82,
            cx + 54,
            cy + 104
        )

        hair.lineTo(
            cx + 37,
            cy + 24
        )

        hair.lineTo(
            cx - 39,
            cy + 24
        )

        hair.lineTo(
            cx - 57,
            cy + 104
        )

        hair.cubicTo(
            cx - 80,
            cy + 65,
            cx - 93,
            cy + 8,
            cx - 73,
            cy - 62
        )

        hair.closeSubpath()

        painter.setBrush(
            self.color(
                28,
                38,
                92,
                110
            )
        )

        painter.setPen(
            QPen(
                self.color(
                    110,
                    125,
                    255,
                    90
                ),
                1
            )
        )

        painter.drawPath(hair)

        # Face

        face = QPainterPath()

        face.moveTo(
            cx,
            cy - 142
        )

        face.cubicTo(
            cx - 55,
            cy - 142,
            cx - 65,
            cy - 98,
            cx - 58,
            cy - 45
        )

        face.cubicTo(
            cx - 52,
            cy + 4,
            cx - 26,
            cy + 36,
            cx,
            cy + 43
        )

        face.cubicTo(
            cx + 26,
            cy + 36,
            cx + 52,
            cy + 4,
            cx + 58,
            cy - 45
        )

        face.cubicTo(
            cx + 65,
            cy - 98,
            cx + 55,
            cy - 142,
            cx,
            cy - 142
        )

        face.closeSubpath()

        face_gradient = QLinearGradient(
            cx - 55,
            cy - 140,
            cx + 60,
            cy + 40
        )

        face_gradient.setColorAt(
            0,
            self.color(
                155,
                235,
                255,
                55
            )
        )

        face_gradient.setColorAt(
            0.5,
            self.color(
                105,
                150,
                255,
                42
            )
        )

        face_gradient.setColorAt(
            1,
            self.color(
                205,
                80,
                255,
                25
            )
        )

        painter.setBrush(
            face_gradient
        )

        painter.setPen(
            QPen(
                self.color(
                    135,
                    230,
                    255,
                    115
                ),
                1.2
            )
        )

        painter.drawPath(face)

        # Hair front

        front = QPainterPath()

        front.moveTo(
            cx - 60,
            cy - 80
        )

        front.cubicTo(
            cx - 76,
            cy - 145,
            cx - 38,
            cy - 171,
            cx + 3,
            cy - 165
        )

        front.cubicTo(
            cx + 42,
            cy - 168,
            cx + 76,
            cy - 138,
            cx + 60,
            cy - 83
        )

        front.cubicTo(
            cx + 41,
            cy - 114,
            cx + 27,
            cy - 126,
            cx,
            cy - 128
        )

        front.cubicTo(
            cx - 25,
            cy - 126,
            cx - 42,
            cy - 113,
            cx - 60,
            cy - 80
        )

        front.closeSubpath()

        painter.setBrush(
            self.color(
                27,
                32,
                77,
                125
            )
        )

        painter.setPen(
            QPen(
                self.color(
                    115,
                    130,
                    255,
                    90
                ),
                1
            )
        )

        painter.drawPath(front)

        # Hair highlights

        painter.setPen(
            QPen(
                self.color(
                    175,
                    75,
                    255,
                    100
                ),
                2
            )
        )

        for offset in (-42, 43):

            path = QPainterPath()

            path.moveTo(
                cx + offset,
                cy - 112
            )

            path.cubicTo(
                cx + offset * 1.2,
                cy - 55,
                cx + offset * 1.1,
                cy + 30,
                cx + offset * 0.8,
                cy + 80
            )

            painter.drawPath(path)

        # Eyes

        eye_y = cy - 73

        for ex in (
            cx - 25,
            cx + 25
        ):

            painter.setPen(
                QPen(
                    self.color(
                        145,
                        235,
                        255,
                        235
                    ),
                    2
                )
            )

            painter.drawLine(
                QPointF(
                    ex - 13,
                    eye_y
                ),
                QPointF(
                    ex + 13,
                    eye_y
                )
            )

            painter.setPen(
                QPen(
                    self.color(
                        210,
                        250,
                        255,
                        145
                    ),
                    1
                )
            )

            painter.drawLine(
                QPointF(
                    ex - 8,
                    eye_y + 6
                ),
                QPointF(
                    ex + 8,
                    eye_y + 6
                )
            )

        # Nose

        painter.setPen(
            QPen(
                self.color(
                    130,
                    210,
                    250,
                    90
                ),
                1
            )
        )

        painter.drawLine(
            QPointF(
                cx,
                cy - 61
            ),
            QPointF(
                cx - 4,
                cy - 31
            )
        )

        painter.drawLine(
            QPointF(
                cx - 4,
                cy - 31
            ),
            QPointF(
                cx + 6,
                cy - 29
            )
        )

        # Mouth

        mouth = QPainterPath()

        mouth.moveTo(
            cx - 18,
            cy - 11
        )

        mouth.quadTo(
            cx,
            cy + 4,
            cx + 18,
            cy - 11
        )

        painter.setPen(
            QPen(
                self.color(
                    150,
                    225,
                    255,
                    135
                ),
                1.6
            )
        )

        painter.drawPath(mouth)

        # AI mark

        painter.setPen(
            QPen(
                self.color(
                    190,
                    105,
                    255,
                    220
                ),
                2
            )
        )

        painter.drawLine(
            QPointF(
                cx,
                cy - 121
            ),
            QPointF(
                cx,
                cy - 107
            )
        )

        painter.drawLine(
            QPointF(
                cx - 7,
                cy - 114
            ),
            QPointF(
                cx + 7,
                cy - 114
            )
        )

        # Scanning line

        scan = (
            self.frame * 2
        ) % 185

        scan_y = (
            cy - 128 + scan
        )

        painter.setPen(
            QPen(
                self.color(
                    100,
                    235,
                    255,
                    60
                ),
                1
            )
        )

        painter.drawLine(
            QPointF(
                cx - 58,
                scan_y
            ),
            QPointF(
                cx + 58,
                scan_y
            )
        )

        # Body circuit

        painter.setPen(
            QPen(
                self.color(
                    90,
                    215,
                    255,
                    65
                ),
                1
            )
        )

        painter.drawLine(
            QPointF(
                cx,
                cy + 84
            ),
            QPointF(
                cx,
                cy + 205
            )
        )

        painter.drawLine(
            QPointF(
                cx - 38,
                cy + 91
            ),
            QPointF(
                cx - 76,
                cy + 175
            )
        )

        painter.drawLine(
            QPointF(
                cx + 38,
                cy + 91
            ),
            QPointF(
                cx + 76,
                cy + 175
            )
        )

        self.draw_text(
            painter,
            cx - 10,
            cy + 158,
            "A",
            20,
            (105, 190, 255),
            True
        )

    # ============================================================
    # SYSTEM MONITOR
    # ============================================================

    def draw_system_monitor(
        self,
        painter,
        width
    ):

        x = width - 368
        y = 86

        panel_width = 342
        panel_height = 220

        self.panel(
            painter,
            QRectF(
                x,
                y,
                panel_width,
                panel_height
            ),
            20,
            205
        )

        self.draw_text(
            painter,
            x + 22,
            y + 34,
            "〽",
            18,
            (105, 220, 255),
            True
        )

        self.draw_text(
            painter,
            x + 52,
            y + 32,
            "System Monitor",
            14,
            (225, 235, 255),
            True
        )

        self.draw_ring(
            painter,
            x + 65,
            y + 112,
            self.cpu,
            "CPU",
            (55, 205, 255)
        )

        self.draw_ring(
            painter,
            x + 142,
            y + 112,
            self.memory,
            "Memory",
            (135, 95, 255)
        )

        self.draw_ring(
            painter,
            x + 219,
            y + 112,
            self.ai_load,
            "AI Load",
            (70, 225, 185)
        )

        self.draw_ring(
            painter,
            x + 296,
            y + 112,
            self.voice_engine,
            "Voice",
            (245, 75, 210)
        )

        painter.setPen(
            QPen(
                self.color(
                    80,
                    110,
                    180,
                    30
                ),
                1
            )
        )

        painter.drawLine(
            x + 20,
            y + 172,
            x + panel_width - 20,
            y + 172
        )

        self.draw_text(
            painter,
            x + 22,
            y + 199,
            "LOCAL AI • MICROPHONE READY • ONLINE",
            7,
            (100, 130, 175),
            True
        )

    def draw_ring(
        self,
        painter,
        cx,
        cy,
        value,
        name,
        rgb
    ):

        radius = 31

        painter.setBrush(Qt.NoBrush)

        painter.setPen(
            QPen(
                self.color(
                    30,
                    45,
                    82,
                    190
                ),
                6
            )
        )

        painter.drawEllipse(
            QRectF(
                cx - radius,
                cy - radius,
                radius * 2,
                radius * 2
            )
        )

        painter.setPen(
            QPen(
                self.color(
                    rgb[0],
                    rgb[1],
                    rgb[2],
                    230
                ),
                6
            )
        )

        painter.drawArc(
            QRectF(
                cx - radius,
                cy - radius,
                radius * 2,
                radius * 2
            ),
            90 * 16,
            int(-360 * value / 100) * 16
        )

        self.draw_text(
            painter,
            cx - 17,
            cy + 5,
            f"{value}%",
            9,
            rgb,
            True
        )

        self.draw_text(
            painter,
            cx - 29,
            cy + 55,
            name,
            7,
            (150, 170, 210),
            True
        )

    # ============================================================
    # QUICK ACTIONS
    # ============================================================

    def draw_quick_actions(
        self,
        painter,
        width
    ):

        x = width - 368
        y = 324

        panel_width = 342
        panel_height = 254

        self.panel(
            painter,
            QRectF(
                x,
                y,
                panel_width,
                panel_height
            ),
            20,
            205
        )

        self.draw_text(
            painter,
            x + 22,
            y + 35,
            "ϟ",
            20,
            (145, 100, 255),
            True
        )

        self.draw_text(
            painter,
            x + 52,
            y + 33,
            "Quick Actions",
            14,
            (225, 235, 255),
            True
        )

        actions = [
            ("G", "Open Google"),
            ("▶", "Open YouTube"),
            ("< >", "Open VS Code"),
            ("▤", "Open Notepad"),
            ("◎", "Take Screenshot"),
            ("☀", "Check Weather"),
        ]

        positions = [
            (x + 18, y + 64),
            (x + 175, y + 64),
            (x + 18, y + 116),
            (x + 175, y + 116),
            (x + 18, y + 168),
            (x + 175, y + 168),
        ]

        colors = [
            (70, 160, 255),
            (245, 55, 70),
            (60, 170, 255),
            (90, 215, 255),
            (110, 170, 255),
            (245, 190, 65)
        ]

        for index, action in enumerate(actions):

            icon = action[0]
            title = action[1]

            bx, by = positions[index]

            painter.setBrush(
                self.color(
                    8,
                    18,
                    46,
                    220
                )
            )

            painter.setPen(
                QPen(
                    self.color(
                        70,
                        125,
                        255,
                        55
                    ),
                    1
                )
            )

            painter.drawRoundedRect(
                QRectF(
                    bx,
                    by,
                    145,
                    42
                ),
                13,
                13
            )

            self.draw_text(
                painter,
                bx + 12,
                by + 27,
                icon,
                12,
                colors[index],
                True
            )

            self.draw_text(
                painter,
                bx + 39,
                by + 26,
                title,
                8,
                (205, 220, 245)
            )

    # ============================================================
    # VOICE SETTINGS
    # ============================================================

    def draw_voice_settings(
        self,
        painter
    ):

        x = 300
        y = self.height() - 210

        width = 235
        height = 180

        self.panel(
            painter,
            QRectF(
                x,
                y,
                width,
                height
            ),
            18,
            195
        )

        self.draw_text(
            painter,
            x + 20,
            y + 31,
            "Voice Settings",
            13,
            (220, 232, 255),
            True
        )

        rows = [
            ("♩", "Voice", "Female (Default)"),
            ("◎", "Language", "Hinglish / English"),
            ("⌁", "Wake Word", "Hey AVEN")
        ]

        for index, row in enumerate(rows):

            icon = row[0]
            title = row[1]
            value = row[2]

            yy = y + 53 + index * 40

            self.draw_text(
                painter,
                x + 20,
                yy + 20,
                icon,
                14,
                (100, 190, 255),
                True
            )

            self.draw_text(
                painter,
                x + 48,
                yy + 13,
                title,
                7,
                (120, 145, 185),
                True
            )

            self.draw_text(
                painter,
                x + 48,
                yy + 29,
                value,
                8,
                (210, 222, 245)
            )

            self.draw_text(
                painter,
                x + width - 28,
                yy + 22,
                "›",
                15,
                (100, 130, 180)
            )

    # ============================================================
    # RECENT ACTIVITY
    # ============================================================

    def draw_recent_activity(
        self,
        painter,
        width
    ):

        x = width - 368
        y = 596

        panel_width = 342
        panel_height = 240

        self.panel(
            painter,
            QRectF(
                x,
                y,
                panel_width,
                panel_height
            ),
            20,
            205
        )

        self.draw_text(
            painter,
            x + 22,
            y + 33,
            "◷",
            17,
            (160, 180, 255),
            True
        )

        self.draw_text(
            painter,
            x + 52,
            y + 32,
            "Recent Activity",
            14,
            (225, 235, 255),
            True
        )

        self.draw_text(
            painter,
            x + panel_width - 74,
            y + 32,
            "View All →",
            8,
            (120, 150, 255),
            True
        )

        activities = [
            ("G", "Opened Google", "2 min ago"),
            ("♩", "Voice command recognized", "3 min ago"),
            ("⚙", "System check completed", "5 min ago"),
            ("▶", "Opened YouTube", "7 min ago"),
            ("≋", "Ready for your next command", "8 min ago")
        ]

        for index, activity in enumerate(activities):

            icon = activity[0]
            title = activity[1]
            ago = activity[2]

            yy = y + 58 + index * 34

            self.glow_dot(
                painter,
                x + 34,
                yy + 5,
                (65, 170, 255),
                2.5
            )

            self.draw_text(
                painter,
                x + 52,
                yy + 9,
                title,
                8,
                (198, 213, 240)
            )

            self.draw_text(
                painter,
                x + panel_width - 72,
                yy + 9,
                ago,
                7,
                (90, 115, 155)
            )

    # ============================================================
    # VOICE CARD
    # ============================================================

    def draw_voice_card(
        self,
        painter,
        width,
        height
    ):

        x = 590
        y = height - 176

        card_width = 540
        card_height = 132

        self.panel(
            painter,
            QRectF(
                x,
                y,
                card_width,
                card_height
            ),
            24,
            210
        )

        center_x = (
            x + card_width / 2
        )

        center_y = y + 52

        # Waveform

        for i in range(52):

            distance = abs(
                i - 26
            )

            strength = max(
                0.15,
                1 - distance / 30
            )

            wave = (
                math.sin(
                    self.frame * 0.12
                    + i * 0.5
                ) + 1
            ) / 2

            bar_height = (
                4
                + wave * 32 * strength
                + self.voice_level
                * 0.10
                * strength
            )

            rgb = (
                (80, 180, 255)
                if i < 26
                else
                (220, 80, 245)
            )

            painter.setPen(
                QPen(
                    self.color(
                        rgb[0],
                        rgb[1],
                        rgb[2],
                        175
                    ),
                    2
                )
            )

            xx = x + 45 + i * 8.8

            painter.drawLine(
                QPointF(
                    xx,
                    center_y - bar_height / 2
                ),
                QPointF(
                    xx,
                    center_y + bar_height / 2
                )
            )

        # Microphone

        mic_x = center_x
        mic_y = y + 58

        pulse = (
            1
            + 0.08
            * math.sin(
                self.frame * 0.12
            )
        )

        painter.setPen(
            QPen(
                self.color(
                    80,
                    110,
                    255,
                    65
                ),
                2
            )
        )

        painter.setBrush(
            self.color(
                55,
                75,
                255,
                24
            )
        )

        painter.drawEllipse(
            QPointF(
                mic_x,
                mic_y
            ),
            42 * pulse,
            42 * pulse
        )

        painter.setPen(
            QPen(
                self.color(
                    90,
                    220,
                    255,
                    230
                ),
                2
            )
        )

        painter.setBrush(
            self.color(
                7,
                20,
                55,
                230
            )
        )

        painter.drawEllipse(
            QPointF(
                mic_x,
                mic_y
            ),
            29,
            29
        )

        painter.setPen(
            QPen(
                self.color(
                    190,
                    240,
                    255,
                    235
                ),
                2
            )
        )

        painter.setBrush(Qt.NoBrush)

        painter.drawRoundedRect(
            QRectF(
                mic_x - 7,
                mic_y - 15,
                14,
                24
            ),
            7,
            7
        )

        painter.drawArc(
            QRectF(
                mic_x - 14,
                mic_y - 8,
                28,
                27
            ),
            205 * 16,
            130 * 16
        )

        painter.drawLine(
            QPointF(
                mic_x,
                mic_y + 18
            ),
            QPointF(
                mic_x,
                mic_y + 24
            )
        )

        painter.drawLine(
            QPointF(
                mic_x - 8,
                mic_y + 24
            ),
            QPointF(
                mic_x + 8,
                mic_y + 24
            )
        )

        self.draw_text(
            painter,
            center_x - 92,
            y + 112,
            "Tap to speak or say “Hey AVEN”",
            8,
            (140, 165, 210)
        )

    # ============================================================
    # BOTTOM STATUS
    # ============================================================

    def draw_bottom_status(
        self,
        painter,
        width,
        height
    ):

        y = height - 31

        total_width = 330

        x = (
            width - total_width
        ) / 2

        painter.setBrush(
            self.color(
                7,
                13,
                35,
                210
            )
        )

        painter.setPen(
            QPen(
                self.color(
                    70,
                    110,
                    255,
                    75
                ),
                1
            )
        )

        painter.drawRoundedRect(
            QRectF(
                x,
                y - 24,
                total_width,
                28
            ),
            14,
            14
        )

        states = [
            (
                "● Listening",
                (190, 65, 245)
            ),
            (
                "● Processing",
                (65, 175, 255)
            ),
            (
                "● Speaking",
                (245, 75, 210)
            )
        ]

        for index, state in enumerate(states):

            self.draw_text(
                painter,
                x + 18 + index * 103,
                y - 6,
                state[0],
                7,
                state[1],
                True
            )

    # ============================================================
    # MOUSE
    # ============================================================

    def mousePressEvent(self, event):

        if event.button() != Qt.LeftButton:
            return

        x = event.position().x()
        y = event.position().y()

        if 30 <= x <= 256:

            if 150 <= y < 225:
                self.active_page = "Home"

            elif 225 <= y < 303:
                self.active_page = "Chat"

            elif 303 <= y < 381:
                self.active_page = "Apps"

            elif 381 <= y < 459:
                self.active_page = "Voice"

            elif 459 <= y < 537:
                self.active_page = "Settings"

            self.update()

    def mouseMoveEvent(self, event):
        self.update()


# ================================================================
# TEST MODE
# ================================================================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = AvenWindow()

    window.show()

    sys.exit(
        app.exec()
    )