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
    QPolygonF
)
from PySide6.QtWidgets import QApplication, QWidget


class AvenWindow(QWidget):

    def __init__(self):
        super().__init__()

        # =====================================================
        # WINDOW
        # =====================================================

        self.setWindowTitle(
            "AVEN | Personal AI Assistant"
        )

        self.resize(
            1500,
            900
        )

        self.setMinimumSize(
            1150,
            700
        )

        self.setAttribute(
            Qt.WidgetAttribute.WA_OpaquePaintEvent,
            True
        )

        # =====================================================
        # AVEN STATE
        # =====================================================

        self.status = "SYSTEM ONLINE"

        self.active_page = "HOME"

        self.frame = 0

        self.cpu = 38
        self.memory = 56
        self.ai_load = 42
        self.voice_load = 27

        # =====================================================
        # PARTICLES
        # =====================================================

        random.seed(42)

        self.particles = []

        for _ in range(160):

            self.particles.append({
                "x": random.random(),
                "y": random.random(),
                "speed": random.uniform(
                    0.00015,
                    0.0008
                ),
                "size": random.uniform(
                    0.7,
                    2.8
                ),
                "phase": random.uniform(
                    0,
                    math.tau
                )
            })

        # =====================================================
        # STARS
        # =====================================================

        self.stars = []

        for _ in range(80):

            self.stars.append({
                "x": random.random(),
                "y": random.random(),
                "size": random.uniform(
                    1,
                    2.5
                ),
                "phase": random.uniform(
                    0,
                    math.tau
                )
            })

        # =====================================================
        # ANIMATION TIMER
        # =====================================================

        self.timer = QTimer(self)

        self.timer.timeout.connect(
            self.animate
        )

        self.timer.start(30)

    # =========================================================
    # COLOR HELPERS
    # =========================================================

    def cyan(self, alpha=255):

        return QColor(
            75,
            225,
            255,
            alpha
        )

    def blue(self, alpha=255):

        return QColor(
            90,
            110,
            255,
            alpha
        )

    def purple(self, alpha=255):

        return QColor(
            175,
            90,
            255,
            alpha
        )

    def pink(self, alpha=255):

        return QColor(
            255,
            85,
            205,
            alpha
        )

    def mint(self, alpha=255):

        return QColor(
            85,
            255,
            215,
            alpha
        )

    def white(self, alpha=255):

        return QColor(
            242,
            245,
            255,
            alpha
        )

    def muted(self, alpha=255):

        return QColor(
            125,
            132,
            165,
            alpha
        )

    # =========================================================
    # STATUS
    # =========================================================

    def set_status(
        self,
        status
    ):

        self.status = str(
            status
        ).upper()

        self.update()

    # =========================================================
    # ANIMATION
    # =========================================================

    def animate(self):

        self.frame += 1

        # CPU animation

        self.cpu = int(
            35 +
            8 *
            math.sin(
                self.frame *
                0.035
            )
        )

        # Memory animation

        self.memory = int(
            55 +
            5 *
            math.sin(
                self.frame *
                0.021
            )
        )

        # AI animation

        self.ai_load = int(
            43 +
            10 *
            math.sin(
                self.frame *
                0.028
            )
        )

        # Voice animation

        self.voice_load = int(
            26 +
            8 *
            math.sin(
                self.frame *
                0.045
            )
        )

        # Particle movement

        for particle in self.particles:

            particle["y"] -= (
                particle["speed"]
            )

            particle["x"] += (
                math.sin(
                    self.frame *
                    0.005 +
                    particle["phase"]
                )
                * 0.00008
            )

            if particle["y"] < -0.03:

                particle["y"] = 1.03

                particle["x"] = (
                    random.random()
                )

            if particle["x"] < -0.02:

                particle["x"] = 1.02

            if particle["x"] > 1.02:

                particle["x"] = -0.02

        self.update()

    # =========================================================
    # MAIN PAINT
    # =========================================================

    def paintEvent(
        self,
        event
    ):

        painter = QPainter(
            self
        )

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing,
            True
        )

        painter.setRenderHint(
            QPainter.RenderHint.TextAntialiasing,
            True
        )

        width = self.width()

        height = self.height()

        # Background

        self.draw_background(
            painter,
            width,
            height
        )

        # Ambient lighting

        self.draw_ambient_light(
            painter,
            width,
            height
        )

        # Particles

        self.draw_stars(
            painter,
            width,
            height
        )

        self.draw_particles(
            painter,
            width,
            height
        )

        # Grid

        self.draw_grid(
            painter,
            width,
            height
        )

        # Main interface

        self.draw_sidebar(
            painter,
            width,
            height
        )

        self.draw_topbar(
            painter,
            width,
            height
        )

        self.draw_left_panel(
            painter,
            width,
            height
        )

        self.draw_center_area(
            painter,
            width,
            height
        )

        self.draw_right_panel(
            painter,
            width,
            height
        )

        self.draw_bottom_panel(
            painter,
            width,
            height
        )

        painter.end()

    # =========================================================
    # BACKGROUND
    # =========================================================

    def draw_background(
        self,
        painter,
        width,
        height
    ):

        painter.fillRect(
            0,
            0,
            width,
            height,
            QColor("#040611")
        )

        gradient = QLinearGradient(
            0,
            0,
            width,
            height
        )

        gradient.setColorAt(
            0.0,
            QColor("#080B22")
        )

        gradient.setColorAt(
            0.35,
            QColor("#08091B")
        )

        gradient.setColorAt(
            0.65,
            QColor("#100820")
        )

        gradient.setColorAt(
            1.0,
            QColor("#03040D")
        )

        painter.fillRect(
            0,
            0,
            width,
            height,
            gradient
        )

    # =========================================================
    # AMBIENT LIGHT
    # =========================================================

    def draw_ambient_light(
        self,
        painter,
        width,
        height
    ):

        lights = [

            (
                width * 0.50,
                height * 0.45,
                430,
                QColor(
                    70,
                    100,
                    255,
                    70
                )
            ),

            (
                width * 0.80,
                height * 0.15,
                350,
                QColor(
                    235,
                    60,
                    255,
                    45
                )
            ),

            (
                width * 0.15,
                height * 0.80,
                350,
                QColor(
                    60,
                    205,
                    255,
                    35
                )
            )

        ]

        for (
            x,
            y,
            radius,
            color
        ) in lights:

            glow = QRadialGradient(
                x,
                y,
                radius
            )

            glow.setColorAt(
                0,
                color
            )

            glow.setColorAt(
                0.5,
                QColor(
                    color.red(),
                    color.green(),
                    color.blue(),
                    12
                )
            )

            glow.setColorAt(
                1,
                QColor(
                    0,
                    0,
                    0,
                    0
                )
            )

            painter.fillRect(
                0,
                0,
                width,
                height,
                glow
            )

    # =========================================================
    # GRID
    # =========================================================

    def draw_grid(
        self,
        painter,
        width,
        height
    ):

        painter.save()

        painter.setPen(
            QPen(
                QColor(
                    80,
                    110,
                    200,
                    10
                ),
                1
            )
        )

        step = 60

        for x in range(
            0,
            width,
            step
        ):

            painter.drawLine(
                x,
                0,
                x,
                height
            )

        for y in range(
            0,
            height,
            step
        ):

            painter.drawLine(
                0,
                y,
                width,
                y
            )

        painter.restore()

    # =========================================================
    # STARS
    # =========================================================

    def draw_stars(
        self,
        painter,
        width,
        height
    ):

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        for star in self.stars:

            alpha = int(
                55 +
                75 *
                (
                    math.sin(
                        self.frame *
                        0.03 +
                        star["phase"]
                    ) +
                    1
                ) / 2
            )

            painter.setBrush(
                QColor(
                    170,
                    205,
                    255,
                    alpha
                )
            )

            size = star["size"]

            painter.drawEllipse(
                QRectF(
                    star["x"] * width,
                    star["y"] * height,
                    size,
                    size
                )
            )

    # =========================================================
    # PARTICLES
    # =========================================================

    def draw_particles(
        self,
        painter,
        width,
        height
    ):

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        for particle in self.particles:

            x = (
                particle["x"] *
                width
            )

            y = (
                particle["y"] *
                height
            )

            alpha = int(
                30 +
                55 *
                (
                    math.sin(
                        self.frame *
                        0.025 +
                        particle["phase"]
                    ) +
                    1
                ) / 2
            )

            if particle["phase"] > 4:

                color = QColor(
                    255,
                    105,
                    225,
                    alpha
                )

            else:

                color = QColor(
                    90,
                    215,
                    255,
                    alpha
                )

            painter.setBrush(
                color
            )

            size = particle["size"]

            painter.drawEllipse(
                QRectF(
                    x,
                    y,
                    size,
                    size
                )
            )

    # =========================================================
    # GLASS PANEL
    # =========================================================

    def glass(
        self,
        painter,
        x,
        y,
        width,
        height,
        radius=20,
        alpha=210
    ):

        gradient = QLinearGradient(
            x,
            y,
            x + width,
            y + height
        )

        gradient.setColorAt(
            0,
            QColor(
                28,
                32,
                70,
                alpha
            )
        )

        gradient.setColorAt(
            0.5,
            QColor(
                15,
                19,
                48,
                alpha
            )
        )

        gradient.setColorAt(
            1,
            QColor(
                8,
                11,
                30,
                alpha
            )
        )

        painter.setBrush(
            gradient
        )

        painter.setPen(
            QPen(
                QColor(
                    135,
                    150,
                    255,
                    65
                ),
                1
            )
        )

        painter.drawRoundedRect(
            QRectF(
                x,
                y,
                width,
                height
            ),
            radius,
            radius
        )

        # Top reflection

        painter.setPen(
            QPen(
                QColor(
                    255,
                    255,
                    255,
                    20
                ),
                1
            )
        )

        painter.drawLine(
            x + radius,
            y + 1,
            x + width - radius,
            y + 1
        )

    # =========================================================
    # SIDEBAR
    # =========================================================

    def draw_sidebar(
        self,
        painter,
        width,
        height
    ):

        x = 18
        y = 18

        sidebar_width = 84

        sidebar_height = (
            height - 36
        )

        self.glass(
            painter,
            x,
            y,
            sidebar_width,
            sidebar_height,
            25,
            220
        )

        # AVEN logo

        letters = [
            ("A", self.white()),
            ("V", self.purple()),
            ("E", self.cyan()),
            ("N", self.pink())
        ]

        start_x = x + 18

        for index, (
            letter,
            color
        ) in enumerate(letters):

            painter.setPen(
                color
            )

            painter.setFont(
                QFont(
                    "Segoe UI",
                    15,
                    QFont.Weight.Bold
                )
            )

            painter.drawText(
                start_x +
                index * 13,
                y + 39,
                letter
            )

        painter.setPen(
            QColor(
                120,
                125,
                160,
                100
            )
        )

        painter.drawLine(
            x + 15,
            y + 60,
            x + sidebar_width - 15,
            y + 60
        )

        # Navigation

        navigation = [

            (
                "HOME",
                "⌂"
            ),

            (
                "CHAT",
                "◉"
            ),

            (
                "APPS",
                "▦"
            ),

            (
                "TASKS",
                "✓"
            ),

            (
                "FILES",
                "□"
            ),

            (
                "SET",
                "⚙"
            )

        ]

        for index, (
            name,
            icon
        ) in enumerate(navigation):

            nav_y = (
                y +
                105 +
                index * 88
            )

            active = (
                self.active_page ==
                name
            )

            if active:

                active_gradient = (
                    QLinearGradient(
                        x + 8,
                        nav_y - 27,
                        x + sidebar_width - 8,
                        nav_y + 35
                    )
                )

                active_gradient.setColorAt(
                    0,
                    QColor(
                        65,
                        95,
                        255,
                        70
                    )
                )

                active_gradient.setColorAt(
                    0.5,
                    QColor(
                        160,
                        80,
                        255,
                        85
                    )
                )

                active_gradient.setColorAt(
                    1,
                    QColor(
                        255,
                        70,
                        205,
                        35
                    )
                )

                painter.setBrush(
                    active_gradient
                )

                painter.setPen(
                    QPen(
                        QColor(
                            125,
                            150,
                            255,
                            75
                        ),
                        1
                    )
                )

                painter.drawRoundedRect(
                    QRectF(
                        x + 8,
                        nav_y - 27,
                        sidebar_width - 16,
                        62
                    ),
                    16,
                    16
                )

            painter.setPen(
                self.white()
                if active
                else QColor(
                    110,
                    118,
                    150
                )
            )

            painter.setFont(
                QFont(
                    "Segoe UI Symbol",
                    18
                )
            )

            painter.drawText(
                x + 32,
                nav_y,
                icon
            )

            painter.setFont(
                QFont(
                    "Segoe UI",
                    6,
                    QFont.Weight.Bold
                )
            )

            painter.drawText(
                x + 25,
                nav_y + 20,
                name
            )

        # Online indicator

        painter.setBrush(
            self.mint()
        )

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        painter.drawEllipse(
            x + 36,
            height - 48,
            12,
            12
        )

        painter.setPen(
            QColor(
                100,
                255,
                215,
                140
            )
        )

        painter.setFont(
            QFont(
                "Segoe UI",
                6,
                QFont.Weight.Bold
            )
        )

        painter.drawText(
            x + 22,
            height - 25,
            "ONLINE"
        )

    # =========================================================
    # TOP BAR
    # =========================================================

    def draw_topbar(
        self,
        painter,
        width,
        height
    ):

        x = 125
        y = 20

        painter.setPen(
            self.white()
        )

        painter.setFont(
            QFont(
                "Segoe UI",
                22,
                QFont.Weight.Bold
            )
        )

        painter.drawText(
            x,
            y + 29,
            "AVEN"
        )

        painter.setPen(
            QColor(
                120,
                127,
                160
            )
        )

        painter.setFont(
            QFont(
                "Segoe UI",
                8
            )
        )

        painter.drawText(
            x + 1,
            y + 48,
            "PERSONAL AI INTELLIGENCE SYSTEM"
        )

        # Status pill

        pill_width = 150

        pill_x = (
            width -
            285
        )

        pill_y = 24

        self.glass(
            painter,
            pill_x,
            pill_y,
            pill_width,
            36,
            18,
            170
        )

        painter.setBrush(
            self.mint()
        )

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        painter.drawEllipse(
            pill_x + 15,
            pill_y + 13,
            9,
            9
        )

        painter.setPen(
            self.mint()
        )

        painter.setFont(
            QFont(
                "Segoe UI",
                7,
                QFont.Weight.Bold
            )
        )

        painter.drawText(
            pill_x + 31,
            pill_y + 22,
            self.status
        )

        # Notification

        notification_x = (
            width -
            112
        )

        self.glass(
            painter,
            notification_x,
            24,
            38,
            36,
            14,
            170
        )

        painter.setPen(
            self.white()
        )

        painter.setFont(
            QFont(
                "Segoe UI Symbol",
                14
            )
        )

        painter.drawText(
            notification_x + 11,
            48,
            "♢"
        )

        painter.setBrush(
            self.pink()
        )

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        painter.drawEllipse(
            notification_x + 23,
            29,
            6,
            6
        )

    # =========================================================
    # CARD TITLE
    # =========================================================

    def card_title(
        self,
        painter,
        x,
        y,
        text
    ):

        painter.setPen(
            self.white()
        )

        painter.setFont(
            QFont(
                "Segoe UI",
                10,
                QFont.Weight.Bold
            )
        )

        painter.drawText(
            x,
            y,
            text
        )

        painter.setPen(
            QColor(
                90,
                215,
                255,
                70
            )
        )

        painter.drawLine(
            x,
            y + 10,
            x + 45,
            y + 10
        )

    # =========================================================
    # LEFT PANEL
    # =========================================================

    def draw_left_panel(
        self,
        painter,
        width,
        height
    ):

        x = 125
        y = 100

        card_width = 255

        self.draw_activity_card(
            painter,
            x,
            y,
            card_width,
            300
        )

        self.draw_quick_actions(
            painter,
            x,
            y + 318,
            card_width,
            250
        )

    # =========================================================
    # ACTIVITY CARD
    # =========================================================

    def draw_activity_card(
        self,
        painter,
        x,
        y,
        card_width,
        card_height
    ):

        self.glass(
            painter,
            x,
            y,
            card_width,
            card_height,
            22
        )

        self.card_title(
            painter,
            x + 20,
            y + 30,
            "RECENT ACTIVITY"
        )

        events = [

            (
                "01",
                "System initialized",
                "just now"
            ),

            (
                "02",
                "Voice engine ready",
                "1m"
            ),

            (
                "03",
                "AI Brain connected",
                "2m"
            ),

            (
                "04",
                "Interface loaded",
                "2m"
            ),

            (
                "05",
                "Waiting for command",
                "now"
            )

        ]

        current_y = y + 72

        for (
            number,
            title,
            time_text
        ) in events:

            painter.setBrush(
                QColor(
                    80,
                    110,
                    255,
                    60
                )
            )

            painter.setPen(
                QPen(
                    QColor(
                        90,
                        160,
                        255,
                        70
                    ),
                    1
                )
            )

            painter.drawRoundedRect(
                QRectF(
                    x + 17,
                    current_y - 19,
                    32,
                    32
                ),
                10,
                10
            )

            painter.setPen(
                self.cyan(220)
            )

            painter.setFont(
                QFont(
                    "Segoe UI",
                    7,
                    QFont.Weight.Bold
                )
            )

            painter.drawText(
                x + 26,
                current_y + 1,
                number
            )

            painter.setPen(
                QColor(
                    211,
                    214,
                    232
                )
            )

            painter.setFont(
                QFont(
                    "Segoe UI",
                    8,
                    QFont.Weight.Bold
                )
            )

            painter.drawText(
                x + 62,
                current_y - 1,
                title
            )

            painter.setPen(
                QColor(
                    105,
                    111,
                    145
                )
            )

            painter.setFont(
                QFont(
                    "Segoe UI",
                    6
                )
            )

            painter.drawText(
                x + 62,
                current_y + 15,
                time_text
            )

            current_y += 43

    # =========================================================
    # QUICK ACTIONS
    # =========================================================

    def draw_quick_actions(
        self,
        painter,
        x,
        y,
        card_width,
        card_height
    ):

        self.glass(
            painter,
            x,
            y,
            card_width,
            card_height,
            22
        )

        self.card_title(
            painter,
            x + 20,
            y + 30,
            "QUICK ACTIONS"
        )

        actions = [

            (
                "GOOGLE",
                "⌕",
                self.cyan()
            ),

            (
                "YOUTUBE",
                "▶",
                self.pink()
            ),

            (
                "NOTEPAD",
                "▤",
                self.purple()
            ),

            (
                "BROWSER",
                "◎",
                self.mint()
            )

        ]

        positions = [

            (
                18,
                62
            ),

            (
                130,
                62
            ),

            (
                18,
                137
            ),

            (
                130,
                137
            )

        ]

        for (
            action,
            position
        ) in zip(
            actions,
            positions
        ):

            name, icon, color = action

            offset_x, offset_y = position

            button_x = x + offset_x
            button_y = y + offset_y

            self.glass(
                painter,
                button_x,
                button_y,
                105,
                60,
                15,
                150
            )

            painter.setBrush(
                QColor(
                    color.red(),
                    color.green(),
                    color.blue(),
                    40
                )
            )

            painter.setPen(
                Qt.PenStyle.NoPen
            )

            painter.drawEllipse(
                button_x + 12,
                button_y + 13,
                32,
                32
            )

            painter.setPen(
                color
            )

            painter.setFont(
                QFont(
                    "Segoe UI Symbol",
                    14
                )
            )

            painter.drawText(
                button_x + 20,
                button_y + 35,
                icon
            )

            painter.setPen(
                QColor(
                    206,
                    210,
                    232
                )
            )

            painter.setFont(
                QFont(
                    "Segoe UI",
                    6,
                    QFont.Weight.Bold
                )
            )

            painter.drawText(
                button_x + 52,
                button_y + 34,
                name
            )

    # =========================================================
    # CENTER AREA
    # =========================================================

    def draw_center_area(
        self,
        painter,
        width,
        height
    ):

        center_x = int(
            width * 0.515
        )

        center_y = int(
            height * 0.49
        )

        # Main glow

        glow = QRadialGradient(
            center_x,
            center_y,
            360
        )

        glow.setColorAt(
            0,
            QColor(
                80,
                120,
                255,
                60
            )
        )

        glow.setColorAt(
            0.45,
            QColor(
                145,
                65,
                255,
                25
            )
        )

        glow.setColorAt(
            1,
            QColor(
                0,
                0,
                0,
                0
            )
        )

        painter.setBrush(
            glow
        )

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        painter.drawEllipse(
            center_x - 360,
            center_y - 360,
            720,
            720
        )

        # HUD

        self.draw_hud_rings(
            painter,
            center_x,
            center_y
        )

        # Avatar

        self.draw_ai_avatar(
            painter,
            center_x,
            center_y - 35
        )

        # Floor

        self.draw_avatar_floor(
            painter,
            center_x,
            height - 170
        )

        # Labels

        self.draw_center_labels(
            painter,
            center_x,
            height
        )

    # =========================================================
    # HUD RINGS
    # =========================================================

    def draw_hud_rings(
        self,
        painter,
        center_x,
        center_y
    ):

        painter.save()

        painter.translate(
            center_x,
            center_y
        )

        painter.setBrush(
            Qt.BrushStyle.NoBrush
        )

        rotation = (
            self.frame *
            0.35
        )

        # Outer blue ring

        painter.save()

        painter.rotate(
            rotation
        )

        painter.setPen(
            QPen(
                QColor(
                    75,
                    225,
                    255,
                    75
                ),
                2
            )
        )

        painter.drawEllipse(
            QRectF(
                -260,
                -260,
                520,
                520
            )
        )

        painter.restore()

        # Purple ring

        painter.save()

        painter.rotate(
            -rotation * 0.7
        )

        painter.setPen(
            QPen(
                QColor(
                    180,
                    80,
                    255,
                    85
                ),
                2
            )
        )

        painter.drawArc(
            QRectF(
                -285,
                -285,
                570,
                570
            ),
            20 * 16,
            105 * 16
        )

        painter.drawArc(
            QRectF(
                -285,
                -285,
                570,
                570
            ),
            205 * 16,
            80 * 16
        )

        painter.restore()

        # Pink segmented ring

        painter.save()

        painter.rotate(
            rotation * 1.4
        )

        painter.setPen(
            QPen(
                QColor(
                    255,
                    90,
                    210,
                    70
                ),
                1
            )
        )

        painter.drawArc(
            QRectF(
                -320,
                -320,
                640,
                640
            ),
            0,
            70 * 16
        )

        painter.drawArc(
            QRectF(
                -320,
                -320,
                640,
                640
            ),
            180 * 16,
            70 * 16
        )

        painter.restore()

        # Tick marks

        painter.setPen(
            QPen(
                QColor(
                    100,
                    180,
                    255,
                    80
                ),
                1
            )
        )

        for index in range(36):

            angle = (
                math.tau *
                index /
                36
            )

            radius1 = 280
            radius2 = 287

            x1 = (
                math.cos(angle) *
                radius1
            )

            y1 = (
                math.sin(angle) *
                radius1
            )

            x2 = (
                math.cos(angle) *
                radius2
            )

            y2 = (
                math.sin(angle) *
                radius2
            )

            painter.drawLine(
                QPointF(
                    x1,
                    y1
                ),
                QPointF(
                    x2,
                    y2
                )
            )

        painter.restore()

    # =========================================================
    # AI AVATAR
    # =========================================================

    def draw_ai_avatar(
        self,
        painter,
        center_x,
        center_y
    ):

        self.draw_avatar_glow(
            painter,
            center_x,
            center_y
        )

        self.draw_avatar_hair_back(
            painter,
            center_x,
            center_y
        )

        self.draw_avatar_body(
            painter,
            center_x,
            center_y
        )

        self.draw_avatar_neck(
            painter,
            center_x,
            center_y
        )

        self.draw_avatar_face(
            painter,
            center_x,
            center_y
        )

        self.draw_avatar_hair_front(
            painter,
            center_x,
            center_y
        )

        self.draw_avatar_eyes(
            painter,
            center_x,
            center_y
        )

        self.draw_avatar_face_details(
            painter,
            center_x,
            center_y
        )

        self.draw_avatar_core(
            painter,
            center_x,
            center_y
        )

        self.draw_avatar_circuit_lines(
            painter,
            center_x,
            center_y
        )

        self.draw_avatar_scanlines(
            painter,
            center_x,
            center_y
        )

        self.draw_avatar_particles(
            painter,
            center_x,
            center_y
        )

    # =========================================================
    # AVATAR GLOW
    # =========================================================

    def draw_avatar_glow(
        self,
        painter,
        center_x,
        center_y
    ):

        glow = QRadialGradient(
            center_x,
            center_y,
            260
        )

        glow.setColorAt(
            0,
            QColor(
                80,
                180,
                255,
                40
            )
        )

        glow.setColorAt(
            0.45,
            QColor(
                170,
                80,
                255,
                25
            )
        )

        glow.setColorAt(
            1,
            QColor(
                0,
                0,
                0,
                0
            )
        )

        painter.setBrush(
            glow
        )

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        painter.drawEllipse(
            center_x - 260,
            center_y - 260,
            520,
            520
        )

    # =========================================================
    # HAIR BACK
    # =========================================================

    def draw_avatar_hair_back(
        self,
        painter,
        center_x,
        center_y
    ):

        hair_gradient = QLinearGradient(
            center_x - 120,
            center_y - 210,
            center_x + 120,
            center_y + 220
        )

        hair_gradient.setColorAt(
            0,
            QColor(
                65,
                40,
                175,
                235
            )
        )

        hair_gradient.setColorAt(
            0.35,
            QColor(
                175,
                60,
                230,
                225
            )
        )

        hair_gradient.setColorAt(
            0.70,
            QColor(
                60,
                150,
                255,
                210
            )
        )

        hair_gradient.setColorAt(
            1,
            QColor(
                35,
                80,
                200,
                70
            )
        )

        painter.setBrush(
            hair_gradient
        )

        painter.setPen(
            QPen(
                QColor(
                    190,
                    120,
                    255,
                    90
                ),
                2
            )
        )

        hair = QPainterPath()

        hair.moveTo(
            center_x - 70,
            center_y - 125
        )

        hair.cubicTo(
            center_x - 125,
            center_y - 170,
            center_x - 135,
            center_y - 65,
            center_x - 110,
            center_y + 15
        )

        hair.cubicTo(
            center_x - 140,
            center_y + 105,
            center_x - 130,
            center_y + 195,
            center_x - 78,
            center_y + 215
        )

        hair.cubicTo(
            center_x - 55,
            center_y + 155,
            center_x - 65,
            center_y + 85,
            center_x - 60,
            center_y + 30
        )

        hair.lineTo(
            center_x + 60,
            center_y + 30
        )

        hair.cubicTo(
            center_x + 65,
            center_y + 90,
            center_x + 55,
            center_y + 165,
            center_x + 82,
            center_y + 215
        )

        hair.cubicTo(
            center_x + 135,
            center_y + 165,
            center_x + 125,
            center_y + 80,
            center_x + 105,
            center_y + 10
        )

        hair.cubicTo(
            center_x + 130,
            center_y - 75,
            center_x + 115,
            center_y - 155,
            center_x + 65,
            center_y - 125
        )

        hair.closeSubpath()

        painter.drawPath(
            hair
        )

    # =========================================================
    # AVATAR BODY
    # =========================================================

    def draw_avatar_body(
        self,
        painter,
        center_x,
        center_y
    ):

        body_gradient = QLinearGradient(
            center_x - 140,
            center_y + 30,
            center_x + 140,
            center_y + 410
        )

        body_gradient.setColorAt(
            0,
            QColor(
                105,
                145,
                255,
                165
            )
        )

        body_gradient.setColorAt(
            0.35,
            QColor(
                125,
                75,
                220,
                145
            )
        )

        body_gradient.setColorAt(
            0.70,
            QColor(
                55,
                155,
                255,
                105
            )
        )

        body_gradient.setColorAt(
            1,
            QColor(
                25,
                75,
                190,
                20
            )
        )

        painter.setBrush(
            body_gradient
        )

        painter.setPen(
            QPen(
                QColor(
                    100,
                    220,
                    255,
                    95
                ),
                1.5
            )
        )

        torso = QPainterPath()

        torso.moveTo(
            center_x - 72,
            center_y + 60
        )

        torso.cubicTo(
            center_x - 112,
            center_y + 78,
            center_x - 130,
            center_y + 135,
            center_x - 142,
            center_y + 235
        )

        torso.cubicTo(
            center_x - 92,
            center_y + 275,
            center_x - 50,
            center_y + 290,
            center_x,
            center_y + 296
        )

        torso.cubicTo(
            center_x + 50,
            center_y + 290,
            center_x + 92,
            center_y + 275,
            center_x + 142,
            center_y + 235
        )

        torso.cubicTo(
            center_x + 130,
            center_y + 135,
            center_x + 112,
            center_y + 78,
            center_x + 72,
            center_y + 60
        )

        torso.closeSubpath()

        painter.drawPath(
            torso
        )

        # Left arm

        left_arm = QPainterPath()

        left_arm.moveTo(
            center_x - 100,
            center_y + 90
        )

        left_arm.cubicTo(
            center_x - 145,
            center_y + 120,
            center_x - 165,
            center_y + 190,
            center_x - 160,
            center_y + 255
        )

        left_arm.cubicTo(
            center_x - 155,
            center_y + 275,
            center_x - 137,
            center_y + 275,
            center_x - 130,
            center_y + 250
        )

        left_arm.cubicTo(
            center_x - 128,
            center_y + 180,
            center_x - 110,
            center_y + 135,
            center_x - 78,
            center_y + 112
        )

        left_arm.closeSubpath()

        painter.drawPath(
            left_arm
        )

        # Right arm

        right_arm = QPainterPath()

        right_arm.moveTo(
            center_x + 100,
            center_y + 90
        )

        right_arm.cubicTo(
            center_x + 145,
            center_y + 120,
            center_x + 165,
            center_y + 190,
            center_x + 160,
            center_y + 255
        )

        right_arm.cubicTo(
            center_x + 155,
            center_y + 275,
            center_x + 137,
            center_y + 275,
            center_x + 130,
            center_y + 250
        )

        right_arm.cubicTo(
            center_x + 128,
            center_y + 180,
            center_x + 110,
            center_y + 135,
            center_x + 78,
            center_y + 112
        )

        right_arm.closeSubpath()

        painter.drawPath(
            right_arm
        )

        # Legs

        painter.setPen(
            QPen(
                QColor(
                    90,
                    200,
                    255,
                    70
                ),
                2
            )
        )

        painter.drawRoundedRect(
            QRectF(
                center_x - 70,
                center_y + 250,
                60,
                145
            ),
            25,
            25
        )

        painter.drawRoundedRect(
            QRectF(
                center_x + 10,
                center_y + 250,
                60,
                145
            ),
            25,
            25
        )

        # Feet glow

        painter.setBrush(
            QColor(
                85,
                210,
                255,
                70
            )
        )

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        painter.drawEllipse(
            center_x - 78,
            center_y + 385,
            76,
            18
        )

        painter.drawEllipse(
            center_x + 2,
            center_y + 385,
            76,
            18
        )

    # =========================================================
    # NECK
    # =========================================================

    def draw_avatar_neck(
        self,
        painter,
        center_x,
        center_y
    ):

        neck_gradient = QLinearGradient(
            center_x - 35,
            center_y,
            center_x + 35,
            center_y
        )

        neck_gradient.setColorAt(
            0,
            QColor(
                65,
                118,
                220,
                150
            )
        )

        neck_gradient.setColorAt(
            0.5,
            QColor(
                165,
                184,
                255,
                180
            )
        )

        neck_gradient.setColorAt(
            1,
            QColor(
                80,
                104,
                220,
                120
            )
        )

        painter.setBrush(
            neck_gradient
        )

        painter.setPen(
            QPen(
                QColor(
                    112,
                    223,
                    255,
                    100
                ),
                1
            )
        )

        painter.drawRoundedRect(
            QRectF(
                center_x - 31,
                center_y + 22,
                62,
                75
            ),
            22,
            22
        )

    # =========================================================
    # FACE
    # =========================================================

    def draw_avatar_face(
        self,
        painter,
        center_x,
        center_y
    ):

        face_gradient = QRadialGradient(
            center_x - 20,
            center_y - 65,
            105
        )

        face_gradient.setColorAt(
            0,
            QColor(
                205,
                225,
                255,
                215
            )
        )

        face_gradient.setColorAt(
            0.45,
            QColor(
                120,
                170,
                250,
                175
            )
        )

        face_gradient.setColorAt(
            1,
            QColor(
                63,
                98,
                205,
                95
            )
        )

        painter.setBrush(
            face_gradient
        )

        painter.setPen(
            QPen(
                QColor(
                    135,
                    225,
                    255,
                    130
                ),
                1.5
            )
        )

        painter.drawEllipse(
            QRectF(
                center_x - 76,
                center_y - 155,
                152,
                190
            )
        )

    # =========================================================
    # HAIR FRONT
    # =========================================================

    def draw_avatar_hair_front(
        self,
        painter,
        center_x,
        center_y
    ):

        hair_gradient = QLinearGradient(
            center_x - 100,
            center_y - 190,
            center_x + 100,
            center_y - 40
        )

        hair_gradient.setColorAt(
            0,
            QColor(
                43,
                31,
                118,
                245
            )
        )

        hair_gradient.setColorAt(
            0.45,
            QColor(
                165,
                55,
                225,
                230
            )
        )

        hair_gradient.setColorAt(
            0.8,
            QColor(
                72,
                125,
                255,
                210
            )
        )

        hair_gradient.setColorAt(
            1,
            QColor(
                50,
                200,
                255,
                160
            )
        )

        painter.setBrush(
            hair_gradient
        )

        painter.setPen(
            QPen(
                QColor(
                    198,
                    120,
                    255,
                    100
                ),
                1
            )
        )

        hair = QPainterPath()

        hair.moveTo(
            center_x - 75,
            center_y - 82
        )

        hair.cubicTo(
            center_x - 96,
            center_y - 160,
            center_x - 42,
            center_y - 208,
            center_x + 15,
            center_y - 210
        )

        hair.cubicTo(
            center_x + 75,
            center_y - 208,
            center_x + 105,
            center_y - 150,
            center_x + 78,
            center_y - 85
        )

        hair.cubicTo(
            center_x + 50,
            center_y - 110,
            center_x + 25,
            center_y - 122,
            center_x,
            center_y - 115
        )

        hair.cubicTo(
            center_x - 25,
            center_y - 122,
            center_x - 50,
            center_y - 112,
            center_x - 75,
            center_y - 82
        )

        hair.closeSubpath()

        painter.drawPath(
            hair
        )

        # Side hair

        for side in [-1, 1]:

            path = QPainterPath()

            start_x = (
                center_x +
                side * 65
            )

            path.moveTo(
                start_x,
                center_y - 110
            )

            path.cubicTo(
                center_x +
                side * 110,
                center_y - 40,
                center_x +
                side * 95,
                center_y + 60,
                center_x +
                side * 70,
                center_y + 105
            )

            path.cubicTo(
                center_x +
                side * 48,
                center_y + 75,
                center_x +
                side * 53,
                center_y + 5,
                start_x,
                center_y - 110
            )

            painter.drawPath(
                path
            )

    # =========================================================
    # EYES
    # =========================================================

    def draw_avatar_eyes(
        self,
        painter,
        center_x,
        center_y
    ):

        # left glow

        left_glow = QRadialGradient(
            center_x - 37,
            center_y - 65,
            35
        )

        left_glow.setColorAt(
            0,
            QColor(
                100,
                240,
                255,
                100
            )
        )

        left_glow.setColorAt(
            1,
            QColor(
                0,
                0,
                0,
                0
            )
        )

        painter.setBrush(
            left_glow
        )

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        painter.drawEllipse(
            center_x - 72,
            center_y - 100,
            70,
            55
        )

        # right glow

        right_glow = QRadialGradient(
            center_x + 37,
            center_y - 65,
            35
        )

        right_glow.setColorAt(
            0,
            QColor(
                255,
                115,
                245,
                95
            )
        )

        right_glow.setColorAt(
            1,
            QColor(
                0,
                0,
                0,
                0
            )
        )

        painter.setBrush(
            right_glow
        )

        painter.drawEllipse(
            center_x + 2,
            center_y - 100,
            70,
            55
        )

        # Eye lines

        painter.setBrush(
            QColor(
                85,
                239,
                255,
                230
            )
        )

        painter.drawEllipse(
            center_x - 47,
            center_y - 69,
            30,
            9
        )

        painter.drawEllipse(
            center_x + 17,
            center_y - 69,
            30,
            9
        )

        # Eye highlights

        painter.setBrush(
            QColor(
                235,
                255,
                255,
                230
            )
        )

        painter.drawEllipse(
            center_x - 38,
            center_y - 67,
            7,
            5
        )

        painter.drawEllipse(
            center_x + 26,
            center_y - 67,
            7,
            5
        )

    # =========================================================
    # FACE DETAILS
    # =========================================================

    def draw_avatar_face_details(
        self,
        painter,
        center_x,
        center_y
    ):

        # Nose

        painter.setPen(
            QPen(
                QColor(
                    160,
                    225,
                    255,
                    120
                ),
                1.5
            )
        )

        painter.drawLine(
            center_x,
            center_y - 59,
            center_x - 5,
            center_y - 32
        )

        # Mouth

        painter.setPen(
            QPen(
                QColor(
                    255,
                    130,
                    230,
                    170
                ),
                1.5
            )
        )

        painter.drawArc(
            QRectF(
                center_x - 20,
                center_y - 25,
                40,
                20
            ),
            200 * 16,
            140 * 16
        )

        # Interface marks

        painter.setPen(
            QPen(
                QColor(
                    100,
                    220,
                    255,
                    90
                ),
                1
            )
        )

        painter.drawLine(
            center_x - 63,
            center_y - 30,
            center_x - 48,
            center_y - 30
        )

        painter.drawLine(
            center_x + 48,
            center_y - 30,
            center_x + 63,
            center_y - 30
        )

    # =========================================================
    # CORE
    # =========================================================

    def draw_avatar_core(
        self,
        painter,
        center_x,
        center_y
    ):

        pulse = (
            7 +
            4 *
            (
                math.sin(
                    self.frame *
                    0.12
                ) + 1
            ) / 2
        )

        glow = QRadialGradient(
            center_x,
            center_y + 132,
            55
        )

        glow.setColorAt(
            0,
            QColor(
                80,
                240,
                255,
                100
            )
        )

        glow.setColorAt(
            0.4,
            QColor(
                160,
                90,
                255,
                65
            )
        )

        glow.setColorAt(
            1,
            QColor(
                0,
                0,
                0,
                0
            )
        )

        painter.setBrush(
            glow
        )

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        painter.drawEllipse(
            center_x - 55,
            center_y + 77,
            110,
            110
        )

        painter.setBrush(
            QColor(
                93,
                226,
                255,
                190
            )
        )

        painter.setPen(
            QPen(
                QColor(
                    225,
                    135,
                    255,
                    190
                ),
                2
            )
        )

        painter.drawEllipse(
            QRectF(
                center_x - pulse,
                center_y + 132 - pulse,
                pulse * 2,
                pulse * 2
            )
        )

    # =========================================================
    # CIRCUIT LINES
    # =========================================================

    def draw_avatar_circuit_lines(
        self,
        painter,
        center_x,
        center_y
    ):

        painter.setPen(
            QPen(
                QColor(
                    95,
                    220,
                    255,
                    105
                ),
                1
            )
        )

        for offset in [
            -65,
            -40,
            0,
            40,
            65
        ]:

            painter.drawLine(
                center_x + offset,
                center_y + 155,
                center_x +
                int(offset * 0.82),
                center_y + 245
            )

        painter.drawLine(
            center_x - 115,
            center_y + 130,
            center_x - 145,
            center_y + 220
        )

        painter.drawLine(
            center_x + 115,
            center_y + 130,
            center_x + 145,
            center_y + 220
        )

    # =========================================================
    # SCANLINES
    # =========================================================

    def draw_avatar_scanlines(
        self,
        painter,
        center_x,
        center_y
    ):

        painter.save()

        painter.setClipRect(
            int(center_x - 150),
            int(center_y - 215),
            300,
            620
        )

        alpha = int(
            20 +
            25 *
            (
                math.sin(
                    self.frame *
                    0.04
                ) + 1
            )
        )

        painter.setPen(
            QPen(
                QColor(
                    100,
                    220,
                    255,
                    alpha
                ),
                1
            )
        )

        offset = (
            self.frame *
            2
        ) % 12

        scan_y = (
            center_y -
            210 +
            offset
        )

        while scan_y < (
            center_y +
            410
        ):

            painter.drawLine(
                center_x - 150,
                scan_y,
                center_x + 150,
                scan_y
            )

            scan_y += 12

        painter.restore()

    # =========================================================
    # AVATAR PARTICLES
    # =========================================================

    def draw_avatar_particles(
        self,
        painter,
        center_x,
        center_y
    ):

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        for index in range(30):

            angle = (
                index *
                math.tau /
                30 +
                self.frame *
                0.004
            )

            radius = (
                175 +
                20 *
                math.sin(
                    self.frame *
                    0.03 +
                    index
                )
            )

            x = (
                center_x +
                math.cos(angle) *
                radius
            )

            y = (
                center_y +
                math.sin(angle) *
                radius *
                1.25
            )

            if index % 2:

                color = QColor(
                    80,
                    225,
                    255,
                    130
                )

            else:

                color = QColor(
                    220,
                    90,
                    255,
                    120
                )

            painter.setBrush(
                color
            )

            painter.drawEllipse(
                QPointF(
                    x,
                    y
                ),
                2.0,
                2.0
            )

    # =========================================================
    # AVATAR FLOOR
    # =========================================================

    def draw_avatar_floor(
        self,
        painter,
        center_x,
        y
    ):

        for index in range(4):

            alpha = (
                80 -
                index * 16
            )

            ring_width = (
                170 +
                index * 60
            )

            painter.setPen(
                QPen(
                    QColor(
                        85,
                        220,
                        255,
                        max(
                            alpha,
                            10
                        )
                    ),
                    2
                )
            )

            painter.setBrush(
                Qt.BrushStyle.NoBrush
            )

            painter.drawEllipse(
                QRectF(
                    center_x -
                    ring_width / 2,
                    y -
                    index * 4,
                    ring_width,
                    25 +
                    index * 8
                )
            )

    # =========================================================
    # CENTER LABEL
    # =========================================================

    def draw_center_labels(
        self,
        painter,
        center_x,
        height
    ):

        painter.setPen(
            QColor(
                105,
                225,
                255,
                190
            )
        )

        painter.setFont(
            QFont(
                "Segoe UI",
                7,
                QFont.Weight.Bold
            )
        )

        painter.drawText(
            center_x - 90,
            height - 145,
            "AVEN // HOLOGRAPHIC INTELLIGENCE"
        )

        painter.setPen(
            QColor(
                120,
                125,
                160,
                130
            )
        )

        painter.setFont(
            QFont(
                "Segoe UI",
                6
            )
        )

        painter.drawText(
            center_x - 92,
            height - 128,
            "VOICE  •  AI  •  SYSTEM CONTROL"
        )