import sys
import time
from collections import deque

from PySide6.QtWidgets import (QApplication, QFrame, QGraphicsScene, QGraphicsView)
from PySide6.QtCore import QTimer, QDateTime, Qt, QRect
from PySide6.QtGui import (QPainter, QPen, QBrush, QColor,
                            QLinearGradient, QPainterPath, QKeyEvent, QFont)
from PySide6.QtWidgets import QLCDNumber

from ui_xygrafik import Ui_Frame

# Orijinal tasarım boyutu (ui_xygrafik.py referansı)
BASE_W, BASE_H = 400, 429


class LiveGraphView(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.data_points = []
        self.window_sec  = 30
        self.setStyleSheet(
            "background: #f7f9ff;"
            "border: 1px solid rgba(60,90,160,0.18);"
            "border-radius: 10px;"
        )

    def add_point(self, ts: float, count: int):
        self.data_points.append((ts, count))
        cutoff = ts - self.window_sec
        self.data_points = [(t, c) for t, c in self.data_points if t >= cutoff]
        self.update()

    def clear_data(self):
        self.data_points.clear()
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        w = self.width()
        h = self.height()

        PAD_L, PAD_R, PAD_T, PAD_B = 45, 10, 10, 28
        pw = w - PAD_L - PAD_R
        ph = h - PAD_T - PAD_B

        # grid
        grid_pen = QPen(QColor("#dde4f5"), 1, Qt.DashLine)
        painter.setPen(grid_pen)
        for i in range(1, 5):
            y = PAD_T + i * ph // 5
            painter.drawLine(PAD_L, y, PAD_L + pw, y)
        for i in range(1, 7):
            x = PAD_L + i * pw // 6
            painter.drawLine(x, PAD_T, x, PAD_T + ph)

        # eksenler
        painter.setPen(QPen(QColor("#9aaad4"), 1))
        painter.drawLine(PAD_L, PAD_T, PAD_L, PAD_T + ph)
        painter.drawLine(PAD_L, PAD_T + ph, PAD_L + pw, PAD_T + ph)

        now   = time.time()
        t_min = now - self.window_sec

        max_c = max((c for _, c in self.data_points), default=10)
        max_c = max(max_c, 10)

        # font boyutunu widget genişliğine göre ölçekle
        font_size = max(6, int(w / 60))

        # Y etiketleri
        painter.setPen(QColor("#5a6ea0"))
        painter.setFont(QFont("Segoe UI", font_size))
        for i in range(6):
            val = int(max_c * (5 - i) / 5)
            y   = PAD_T + i * ph // 5
            painter.drawText(0, y + 4, PAD_L - 4, 14,
                             Qt.AlignRight | Qt.AlignVCenter, str(val))

        # X etiketleri
        for i in range(7):
            label = f"{int(i * self.window_sec / 6)}s"
            x = PAD_L + i * pw // 6
            painter.drawText(x - 14, PAD_T + ph + 4, 28, 16,
                             Qt.AlignHCenter | Qt.AlignVCenter, label)

        # grafik
        if len(self.data_points) >= 2:
            def to_px(ts, cnt):
                px = PAD_L + (ts - t_min) / self.window_sec * pw
                py = PAD_T + ph - (cnt / max_c) * ph
                return px, max(PAD_T, min(PAD_T + ph, py))

            fill_path = QPainterPath()
            first_px, first_py = to_px(*self.data_points[0])
            fill_path.moveTo(first_px, PAD_T + ph)
            fill_path.lineTo(first_px, first_py)
            for ts, cnt in self.data_points[1:]:
                fill_path.lineTo(*to_px(ts, cnt))
            last_px, _ = to_px(*self.data_points[-1])
            fill_path.lineTo(last_px, PAD_T + ph)
            fill_path.closeSubpath()

            grad = QLinearGradient(0, PAD_T, 0, PAD_T + ph)
            grad.setColorAt(0.0, QColor(80, 120, 220, 90))
            grad.setColorAt(1.0, QColor(80, 120, 220, 10))
            painter.fillPath(fill_path, QBrush(grad))

            line_path = QPainterPath()
            line_path.moveTo(*to_px(*self.data_points[0]))
            for ts, cnt in self.data_points[1:]:
                line_path.lineTo(*to_px(ts, cnt))
            painter.setPen(QPen(QColor("#3c5aa0"), 2))
            painter.drawPath(line_path)

            lx, ly = to_px(*self.data_points[-1])
            painter.setPen(QPen(QColor("#3c5aa0"), 1))
            painter.setBrush(QBrush(QColor("#5a8aff")))
            painter.drawEllipse(int(lx) - 4, int(ly) - 4, 8, 8)

        else:
            painter.setPen(QColor("#9aaad4"))
            painter.setFont(QFont("Segoe UI", max(9, int(w / 45))))
            painter.drawText(PAD_L, PAD_T, pw, ph, Qt.AlignCenter,
                             "Başlatmak için X butonuna bas\nve klavyeye yaz…")

        painter.end()


class MainApp(QFrame):
    def __init__(self):
        super().__init__()

        self.ui = Ui_Frame()
        self.ui.setupUi(self)
        self.setWindowTitle("Klavye Hız Grafiği")
        self.setWindowFlags(Qt.Window)
        self.resize(BASE_W, BASE_H)

        # graphicsView'u kaldır, LiveGraphView koy
        self.ui.graphicsView.setParent(None)
        del self.ui.graphicsView

        self.live_graph = LiveGraphView(self)
        self.live_graph.show()

        # LCD
        self.ui.lcdNumber.setDigitCount(5)
        self.ui.lcdNumber.setSegmentStyle(QLCDNumber.Flat)
        self.ui.lcdNumber.display(0)

        # ComboBox
        self.ui.comboBox.clear()
        self.ui.comboBox.addItem("Son 30 Saniye")
        self.ui.comboBox.addItem("Son 60 Saniye")
        self.ui.comboBox.addItem("Son 2 Dakika")

        # Saat
        self.ui.dateTimeEdit.setDisplayFormat("dd.MM.yyyy  HH:mm:ss")
        self.ui.dateTimeEdit.setReadOnly(True)
        clock = QTimer(self)
        clock.timeout.connect(lambda: self.ui.dateTimeEdit.setDateTime(
            QDateTime.currentDateTime()))
        clock.start(1000)
        self.ui.dateTimeEdit.setDateTime(QDateTime.currentDateTime())

        # Durum
        self.running    = False
        self.start_time = None
        self.total_keys = 0
        self.key_times  = deque()

        self.graph_timer = QTimer(self)
        self.graph_timer.timeout.connect(self._tick)

        self.ui.pushButton.clicked.connect(self._toggle)
        self.ui.comboBox.currentIndexChanged.connect(self._change_window)

        self.setFocusPolicy(Qt.StrongFocus)
        self.setFocus()

        # İlk layout yerleştirme
        self._relayout()

    def _relayout(self):
        """Pencere boyutuna göre tüm widget'ları yeniden konumlandır."""
        w = self.width()
        h = self.height()

        margin   = 10
        top_h    = 28   # üst satır yüksekliği
        combo_h  = 24
        btn_w    = max(100, int(w * 0.25))
        dt_w     = w - btn_w - margin * 3
        lcd_w    = btn_w
        lcd_h    = 30
        graph_y  = margin + top_h + margin + combo_h + margin
        graph_h  = h - graph_y - lcd_h - margin * 2

        self.ui.dateTimeEdit.setGeometry(
            margin, margin, dt_w, top_h)

        self.ui.pushButton.setGeometry(
            w - btn_w - margin, margin, btn_w, top_h)

        self.ui.comboBox.setGeometry(
            margin, margin + top_h + margin, int(w * 0.65), combo_h)

        self.live_graph.setGeometry(
            margin, graph_y, w - margin * 2, graph_h)

        self.ui.lcdNumber.setGeometry(
            w - lcd_w - margin, h - lcd_h - margin, lcd_w, lcd_h)

    def resizeEvent(self, event):
        """Pencere her boyutlandığında layout'u güncelle."""
        super().resizeEvent(event)
        self._relayout()

    def keyPressEvent(self, event: QKeyEvent):
        # F11 → tam ekran aç/kapat
        if event.key() == Qt.Key_F11:
            if self.isFullScreen():
                self.showNormal()
            else:
                self.showFullScreen()
            return

        if self.running:
            now = time.time()
            self.total_keys += 1
            self.key_times.append(now)
            cutoff = now - 10
            while self.key_times and self.key_times[0] < cutoff:
                self.key_times.popleft()
            self.ui.lcdNumber.display(int(len(self.key_times) / 10 * 60))
            self.live_graph.add_point(now, self.total_keys)
        super().keyPressEvent(event)

    def _toggle(self):
        if not self.running:
            self.running    = True
            self.start_time = time.time()
            self.total_keys = 0
            self.key_times.clear()
            self.live_graph.clear_data()
            self.ui.lcdNumber.display(0)
            self.ui.pushButton.setText("■ DUR")
            self.graph_timer.start(500)
            self.setFocus()
        else:
            self.running = False
            self.graph_timer.stop()
            self.ui.pushButton.setText("▶ BAŞLAT")

    def _change_window(self, idx):
        self.live_graph.window_sec = [30, 60, 120][idx]
        self.live_graph.update()

    def _tick(self):
        if self.running:
            self.live_graph.add_point(time.time(), self.total_keys)

    def mousePressEvent(self, event):
        self.setFocus()
        super().mousePressEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec())