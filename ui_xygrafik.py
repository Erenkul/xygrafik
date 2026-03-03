# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'xygrafik.ui'
##
## Created by: Qt User Interface Compiler version 6.9.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDateTimeEdit, QFrame,
    QGraphicsView, QLCDNumber, QPushButton, QSizePolicy,
    QWidget)

class Ui_Frame(object):
    def setupUi(self, Frame):
        if not Frame.objectName():
            Frame.setObjectName(u"Frame")
        Frame.resize(400, 429)
        Frame.setStyleSheet(u"/* =========================\n"
"   ROOT FRAME (light gradient)\n"
"   ========================= */\n"
"QFrame#Frame {\n"
"    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"                                stop:0 #ffffff,\n"
"                                stop:1 #f2f6ff);\n"
"    border: 1px solid rgba(60, 90, 160, 0.18);\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"/* Genel font/renk hissi */\n"
"QFrame#Frame * {\n"
"    font-family: \"Segoe UI\";\n"
"    font-size: 10pt;\n"
"    color: #1f2a44;\n"
"}\n"
"\n"
"/* =========================\n"
"   QDateTimeEdit\n"
"   ========================= */\n"
"QFrame#Frame QDateTimeEdit {\n"
"    background: rgba(255, 255, 255, 0.85);\n"
"    border: 1px solid rgba(60, 90, 160, 0.20);\n"
"    border-radius: 10px;\n"
"    padding: 5px 10px;\n"
"}\n"
"\n"
"QFrame#Frame QDateTimeEdit:focus {\n"
"    border: 1px solid rgba(60, 90, 160, 0.35);\n"
"}\n"
"\n"
"/* Arrow button (drop-down) */\n"
"QFrame#Frame QDateTimeEdit::drop-down {\n"
"    subcontrol-origin: padding"
                        ";\n"
"    subcontrol-position: top right;\n"
"    width: 26px;\n"
"    border-left: 1px solid rgba(60, 90, 160, 0.15);\n"
"    border-top-right-radius: 10px;\n"
"    border-bottom-right-radius: 10px;\n"
"    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"                                stop:0 #ffffff,\n"
"                                stop:1 #eaf1ff);\n"
"}\n"
"\n"
"QFrame#Frame QDateTimeEdit::down-arrow {\n"
"    width: 10px;\n"
"    height: 10px;\n"
"}\n"
"\n"
"/* Popup calendar */\n"
"QFrame#Frame QCalendarWidget QWidget {\n"
"    background: #ffffff;\n"
"}\n"
"QFrame#Frame QCalendarWidget QToolButton {\n"
"    background: transparent;\n"
"    border: none;\n"
"    padding: 6px 10px;\n"
"}\n"
"QFrame#Frame QCalendarWidget QAbstractItemView {\n"
"    background: #ffffff;\n"
"    selection-background-color: rgba(120, 160, 255, 0.35);\n"
"    selection-color: #1f2a44;\n"
"    border: 1px solid rgba(0,0,0,0.08);\n"
"}\n"
"\n"
"/* =========================\n"
"   ComboBox\n"
"   ======================"
                        "=== */\n"
"QFrame#Frame QComboBox {\n"
"    background: rgba(255, 255, 255, 0.85);\n"
"    border: 1px solid rgba(60, 90, 160, 0.20);\n"
"    border-radius: 10px;\n"
"    padding: 5px 10px;\n"
"    padding-right: 28px;  /* ok i\u00e7in yer */\n"
"}\n"
"\n"
"QFrame#Frame QComboBox:hover {\n"
"    border: 1px solid rgba(60, 90, 160, 0.32);\n"
"}\n"
"\n"
"QFrame#Frame QComboBox:focus {\n"
"    border: 1px solid rgba(60, 90, 160, 0.45);\n"
"}\n"
"\n"
"QFrame#Frame QComboBox::drop-down {\n"
"    subcontrol-origin: padding;\n"
"    subcontrol-position: top right;\n"
"    width: 26px;\n"
"    border-left: 1px solid rgba(60, 90, 160, 0.15);\n"
"    border-top-right-radius: 10px;\n"
"    border-bottom-right-radius: 10px;\n"
"    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"                                stop:0 #ffffff,\n"
"                                stop:1 #eaf1ff);\n"
"}\n"
"\n"
"QFrame#Frame QComboBox::down-arrow {\n"
"    width: 10px;\n"
"    height: 10px;\n"
"}\n"
"\n"
"QFrame#Frame QComboBox QAbst"
                        "ractItemView {\n"
"    background: #ffffff;\n"
"    border: 1px solid rgba(0,0,0,0.10);\n"
"    selection-background-color: rgba(120, 160, 255, 0.35);\n"
"    selection-color: #1f2a44;\n"
"    outline: 0;\n"
"}\n"
"\n"
"/* =========================\n"
"   PushButton (X button)\n"
"   ========================= */\n"
"QFrame#Frame QPushButton#pushButton {\n"
"    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"                                stop:0 #ffffff,\n"
"                                stop:1 #ffe9ea);\n"
"    border: 1px solid rgba(200, 60, 70, 0.30);\n"
"    border-radius: 10px;\n"
"    padding: 6px 10px;\n"
"    font-weight: 600;\n"
"    color: #7a1d24;\n"
"}\n"
"\n"
"QFrame#Frame QPushButton#pushButton:hover {\n"
"    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"                                stop:0 #ffffff,\n"
"                                stop:1 #ffd6d8);\n"
"    border: 1px solid rgba(200, 60, 70, 0.45);\n"
"}\n"
"\n"
"QFrame#Frame QPushButton#pushButton:pressed {\n"
"    bac"
                        "kground: #ffc7ca;\n"
"}\n"
"\n"
"/* =========================\n"
"   LCDNumber\n"
"   ========================= */\n"
"QFrame#Frame QLCDNumber#lcdNumber {\n"
"    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"                                stop:0 #ffffff,\n"
"                                stop:1 #eef4ff);\n"
"    border: 1px solid rgba(60, 90, 160, 0.20);\n"
"    border-radius: 10px;\n"
"    padding: 4px;\n"
"}\n"
"\n"
"/* Segment rengi (baz\u0131 stillerde etkili) */\n"
"QFrame#Frame QLCDNumber {\n"
"    color: #274a9b;\n"
"}\n"
"\n"
"/* =========================\n"
"   GraphicsView (chart area)\n"
"   ========================= */\n"
"QFrame#Frame QGraphicsView#graphicsView {\n"
"    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"                                stop:0 #ffffff,\n"
"                                stop:1 #f7f9ff);\n"
"    border: 1px solid rgba(60, 90, 160, 0.18);\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"QFrame#Frame QGraphicsView#graphicsView:focus {\n"
"    border: 1p"
                        "x solid rgba(60, 90, 160, 0.40);\n"
"}")
        self.dateTimeEdit = QDateTimeEdit(Frame)
        self.dateTimeEdit.setObjectName(u"dateTimeEdit")
        self.dateTimeEdit.setGeometry(QRect(10, 10, 261, 23))
        self.pushButton = QPushButton(Frame)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(330, 0, 75, 24))
        self.comboBox = QComboBox(Frame)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setGeometry(QRect(10, 40, 251, 24))
        self.lcdNumber = QLCDNumber(Frame)
        self.lcdNumber.setObjectName(u"lcdNumber")
        self.lcdNumber.setGeometry(QRect(330, 390, 64, 23))
        self.graphicsView = QGraphicsView(Frame)
        self.graphicsView.setObjectName(u"graphicsView")
        self.graphicsView.setGeometry(QRect(15, 71, 371, 301))

        self.retranslateUi(Frame)

        QMetaObject.connectSlotsByName(Frame)
    # setupUi

    def retranslateUi(self, Frame):
        Frame.setWindowTitle(QCoreApplication.translate("Frame", u"Frame", None))
        self.pushButton.setText(QCoreApplication.translate("Frame", u"X", None))
        self.comboBox.setItemText(0, QCoreApplication.translate("Frame", u"A", None))
        self.comboBox.setItemText(1, QCoreApplication.translate("Frame", u"B", None))

    # retranslateUi

