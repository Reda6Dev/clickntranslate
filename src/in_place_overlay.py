"""In-place floating translation overlay displayed directly over the captured screen region."""

import re

from PyQt5 import QtCore, QtGui, QtWidgets

import platform_support

_ARABIC_RE = re.compile(r"[\u0600-\u06FF]")
_ACTIVE_IN_PLACE_OVERLAYS = []


def _contains_arabic(text: str) -> bool:
    return bool(_ARABIC_RE.search(text or ""))


def _is_light_theme(theme: str) -> bool:
    value = str(theme or "").strip().lower()
    return value in {"светлая", "light", "فاتح", "الفاتح"}


class InPlaceTranslationOverlay(QtWidgets.QWidget):
    """Frameless always-on-top overlay rendered directly on top of the source text."""

    def __init__(
        self,
        global_rect: QtCore.QRect,
        translated_text: str,
        *,
        lang: str = "ar",
        theme: str = "Темная",
        on_expand=None,
        on_retranslate=None,
    ):
        super().__init__(None)
        self._translated_text = str(translated_text or "").strip()
        self._lang = str(lang or "ar")
        self._on_expand = on_expand
        self._on_retranslate = on_retranslate
        self._drag_offset = None

        self.setWindowFlags(
            QtCore.Qt.WindowStaysOnTopHint
            | QtCore.Qt.FramelessWindowHint
            | QtCore.Qt.Tool
        )
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground, True)
        self.setAttribute(QtCore.Qt.WA_DeleteOnClose, True)

        light = _is_light_theme(theme)
        bg = "rgba(248, 249, 252, 244)" if light else "rgba(20, 22, 34, 242)"
        fg = "#1E202B" if light else "#F8F8F2"
        muted = "#5A6075" if light else "#A6ADC8"
        border = "#D0D6E4" if light else "#45475A"
        btn_bg = "rgba(0, 0, 0, 14)" if light else "rgba(255, 255, 255, 22)"
        btn_hover = "rgba(0, 0, 0, 28)" if light else "rgba(255, 255, 255, 42)"

        outer = QtWidgets.QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)

        self._card = QtWidgets.QFrame(self)
        self._card.setObjectName("inPlaceOverlayCard")
        self._card.setStyleSheet(
            f"""
            QFrame#inPlaceOverlayCard {{
                background-color: {bg};
                border: 1px solid {border};
                border-radius: 10px;
            }}
            QLabel#inPlaceOverlayText {{
                color: {fg};
                background: transparent;
                border: none;
            }}
            QPushButton.miniOverlayBtn {{
                background-color: {btn_bg};
                color: {fg};
                border: 1px solid transparent;
                border-radius: 5px;
                padding: 2px 7px;
                font-size: 11px;
                min-height: 20px;
            }}
            QPushButton.miniOverlayBtn:hover {{
                background-color: {btn_hover};
                border-color: {border};
            }}
            QLabel#inPlaceOverlayHint {{
                color: {muted};
                font-size: 10px;
                background: transparent;
            }}
            """
        )
        outer.addWidget(self._card)

        card_layout = QtWidgets.QVBoxLayout(self._card)
        card_layout.setContentsMargins(10, 6, 10, 10)
        card_layout.setSpacing(6)

        self._toolbar = QtWidgets.QWidget(self._card)
        bar_layout = QtWidgets.QHBoxLayout(self._toolbar)
        bar_layout.setContentsMargins(0, 0, 0, 0)
        bar_layout.setSpacing(4)

        is_ar_ui = self._lang.lower().startswith("ar")
        copy_label = "نسخ" if is_ar_ui else "Copy"
        copied_label = "تم النسخ" if is_ar_ui else "Copied"
        expand_tip = "فتح في نافذة كاملة" if is_ar_ui else "Open full translation dialog"
        retry_tip = "إعادة ترجمة هذه المنطقة" if is_ar_ui else "Re-translate region"
        close_tip = "إغلاق (Esc)" if is_ar_ui else "Close (Esc)"

        self._copy_btn = QtWidgets.QPushButton(copy_label, self._toolbar)
        self._copy_btn.setProperty("class", "miniOverlayBtn")
        self._copy_btn.setCursor(QtCore.Qt.PointingHandCursor)

        def _do_copy():
            platform_support.copy_text(self._translated_text)
            self._copy_btn.setText(copied_label)
            QtCore.QTimer.singleShot(
                1400, lambda: self._copy_btn.setText(copy_label) if self._copy_btn else None
            )

        self._copy_btn.clicked.connect(_do_copy)
        bar_layout.addWidget(self._copy_btn)

        if callable(self._on_retranslate):
            retry_btn = QtWidgets.QPushButton("↻", self._toolbar)
            retry_btn.setProperty("class", "miniOverlayBtn")
            retry_btn.setToolTip(retry_tip)
            retry_btn.setCursor(QtCore.Qt.PointingHandCursor)

            def _do_retry():
                self.close()
                QtCore.QTimer.singleShot(80, self._on_retranslate)

            retry_btn.clicked.connect(_do_retry)
            bar_layout.addWidget(retry_btn)

        if callable(self._on_expand):
            expand_btn = QtWidgets.QPushButton("⤢", self._toolbar)
            expand_btn.setProperty("class", "miniOverlayBtn")
            expand_btn.setToolTip(expand_tip)
            expand_btn.setCursor(QtCore.Qt.PointingHandCursor)

            def _do_expand():
                cb = self._on_expand
                self.close()
                cb()

            expand_btn.clicked.connect(_do_expand)
            bar_layout.addWidget(expand_btn)

        bar_layout.addStretch(1)

        close_btn = QtWidgets.QPushButton("×", self._toolbar)
        close_btn.setProperty("class", "miniOverlayBtn")
        close_btn.setToolTip(close_tip)
        close_btn.setCursor(QtCore.Qt.PointingHandCursor)
        close_btn.clicked.connect(self.close)
        bar_layout.addWidget(close_btn)

        card_layout.addWidget(self._toolbar)

        self._label = QtWidgets.QLabel(self._translated_text, self._card)
        self._label.setObjectName("inPlaceOverlayText")
        self._label.setWordWrap(True)
        self._label.setTextInteractionFlags(QtCore.Qt.TextSelectableByMouse)

        rtl = _contains_arabic(self._translated_text)
        self._label.setLayoutDirection(QtCore.Qt.RightToLeft if rtl else QtCore.Qt.LeftToRight)
        self._label.setAlignment((QtCore.Qt.AlignRight if rtl else QtCore.Qt.AlignLeft) | QtCore.Qt.AlignTop)

        font_pt = 13 if len(self._translated_text) <= 220 else 11
        if global_rect.height() >= 120 and len(self._translated_text) <= 90:
            font_pt = 15
        font = QtGui.QFont("Segoe UI", font_pt)
        font.setStyleStrategy(QtGui.QFont.PreferAntialias)
        self._label.setFont(font)

        card_layout.addWidget(self._label, 1)

        self._place_over_rect(global_rect)

    def _place_over_rect(self, global_rect: QtCore.QRect):
        screen = QtWidgets.QApplication.screenAt(global_rect.center()) or QtWidgets.QApplication.primaryScreen()
        avail = screen.availableGeometry() if screen is not None else QtCore.QRect(0, 0, 1920, 1080)

        target_w = max(int(global_rect.width()), 240)
        target_w = min(target_w, max(320, avail.width() - 24))
        inner_w = max(180, target_w - 24)

        metrics = QtGui.QFontMetrics(self._label.font())
        text_rect = metrics.boundingRect(
            QtCore.QRect(0, 0, inner_w, 2000),
            QtCore.Qt.TextWordWrap,
            self._translated_text,
        )
        needed_h = text_rect.height() + 54
        target_h = max(int(global_rect.height()), needed_h)
        target_h = min(target_h, max(160, int(avail.height() * 0.72)))

        x = int(global_rect.x())
        y = int(global_rect.y())
        x = max(avail.left() + 8, min(x, avail.right() - target_w - 8))
        y = max(avail.top() + 8, min(y, avail.bottom() - target_h - 8))

        self.setGeometry(x, y, target_w, target_h)

    def mousePressEvent(self, event):
        if event.button() == QtCore.Qt.LeftButton:
            self._drag_offset = event.globalPos() - self.frameGeometry().topLeft()
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self._drag_offset is not None and (event.buttons() & QtCore.Qt.LeftButton):
            self.move(event.globalPos() - self._drag_offset)
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        self._drag_offset = None
        super().mouseReleaseEvent(event)

    def keyPressEvent(self, event):
        if event.key() == QtCore.Qt.Key_Escape:
            self.close()
            return
        super().keyPressEvent(event)

    def closeEvent(self, event):
        if self in _ACTIVE_IN_PLACE_OVERLAYS:
            _ACTIVE_IN_PLACE_OVERLAYS.remove(self)
        super().closeEvent(event)


def close_active_in_place_overlays():
    for ov in list(_ACTIVE_IN_PLACE_OVERLAYS):
        try:
            ov.close()
        except Exception:
            pass
    _ACTIVE_IN_PLACE_OVERLAYS.clear()


def show_in_place_translation_overlay(
    global_rect,
    translated_text: str,
    *,
    auto_copy: bool = False,
    lang: str = "ar",
    theme: str = "Темная",
    on_expand=None,
    on_retranslate=None,
):
    """Display translated text directly on top of the selected screen coordinates."""
    close_active_in_place_overlays()
    text = str(translated_text or "").strip()
    if not text:
        return None
    if auto_copy:
        try:
            platform_support.copy_text(text)
        except Exception:
            pass
    rect = QtCore.QRect(global_rect)
    overlay = InPlaceTranslationOverlay(
        rect,
        text,
        lang=lang,
        theme=theme,
        on_expand=on_expand,
        on_retranslate=on_retranslate,
    )
    _ACTIVE_IN_PLACE_OVERLAYS.append(overlay)
    overlay.show()
    overlay.raise_()
    return overlay
