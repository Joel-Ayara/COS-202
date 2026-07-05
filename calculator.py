import tkinter as tk
from tkinter import font


def create_rounded_rect(canvas, x1, y1, x2, y2, radius=25, **kwargs):
    """Draw a rounded rectangle on a Canvas and return its item id."""
    points = [
        x1 + radius, y1,
        x2 - radius, y1,
        x2, y1,
        x2, y1 + radius,
        x2, y2 - radius,
        x2, y2,
        x2 - radius, y2,
        x1 + radius, y2,
        x1, y2,
        x1, y2 - radius,
        x1, y1 + radius,
        x1, y1,
    ]
    return canvas.create_polygon(points, smooth=True, **kwargs)


class Calculator:
    """A minimal, light-themed desktop calculator matching a card-style mock-up."""

    WIDTH = 400
    HEIGHT = 700

    BG = "#ffffff"
    CARD_BG = "#ffffff"
    CARD_BORDER = "#f0f0f0"
    DISPLAY_BG = "#f2f2f2"
    BTN_BG = "#f2f2f2"
    BTN_BG_ACTIVE = "#e4e4e4"
    BTN_FG = "#1c1c1e"
    EQUAL_BG = "#161616"
    EQUAL_BG_ACTIVE = "#2c2c2c"
    EQUAL_FG = "#ffffff"
    TITLE_FG = "#1c1c1e"

    def __init__(self, root, title_text="Kolade's Calculator"):
        self.root = root
        self.root.title(title_text)
        self.root.resizable(False, False)
        self.root.configure(bg=self.BG)

        self.expression = ""
        self.display_text = "0"

        self.canvas = tk.Canvas(
            root, width=self.WIDTH, height=self.HEIGHT,
            bg=self.BG, highlightthickness=0, bd=0,
        )
        self.canvas.pack(fill="both", expand=True)

        self.title_font = font.Font(family="Georgia", size=19, weight="bold")
        self.display_font = font.Font(family="Consolas", size=34, weight="bold")
        self.btn_font = font.Font(family="Helvetica", size=17)
        self.equal_font = font.Font(family="Helvetica", size=16, weight="bold")

        # Item ids for things we need to update / restyle
        self.button_items = {}   # tag -> (rect_id, text_id, kind)
        self.display_item = None

        self._draw_title(title_text)
        self._draw_card()
        self._draw_display()
        self._draw_buttons()

        self.root.bind("<Key>", self._on_key_press)

    # ---------------------------------------------------------
    # UI CONSTRUCTION
    # ---------------------------------------------------------
    def _draw_title(self, title_text):
        self.canvas.create_text(
            self.WIDTH / 2, 45,
            text=title_text, font=self.title_font, fill=self.TITLE_FG,
        )

    def _draw_card(self):
        create_rounded_rect(
            self.canvas, 22, 92, self.WIDTH - 22, self.HEIGHT - 25,
            radius=32, fill=self.CARD_BG, outline=self.CARD_BORDER, width=1,
        )

    def _draw_display(self):
        self.display_item = create_rounded_rect(
            self.canvas, 55, 122, self.WIDTH - 55, 222,
            radius=20, fill=self.DISPLAY_BG, outline="",
        )
        self.display_text_id = self.canvas.create_text(
            self.WIDTH - 80, 172,
            text=self.display_text, font=self.display_font,
            fill=self.TITLE_FG, anchor="e",
        )

    def _draw_buttons(self):
        # label, row, col, colspan, kind ('digit' | 'op' | 'equal')
        layout = [
            ("C", 0, 0, 1, "op"), ("\u232B", 0, 1, 1, "op"),
            ("%", 0, 2, 1, "op"), ("\u00F7", 0, 3, 1, "op"),

            ("7", 1, 0, 1, "digit"), ("8", 1, 1, 1, "digit"),
            ("9", 1, 2, 1, "digit"), ("\u00D7", 1, 3, 1, "op"),

            ("4", 2, 0, 1, "digit"), ("5", 2, 1, 1, "digit"),
            ("6", 2, 2, 1, "digit"), ("\u2212", 2, 3, 1, "op"),

            ("1", 3, 0, 1, "digit"), ("2", 3, 1, 1, "digit"),
            ("3", 3, 2, 1, "digit"), ("+", 3, 3, 1, "op"),

            ("\u00B1", 4, 0, 1, "op"), ("^", 4, 1, 1, "op"),
            ("0", 4, 2, 1, "digit"), (".", 4, 3, 1, "digit"),
        ]

        left, right = 55, self.WIDTH - 55
        top = 250
        cols, gap = 4, 12
        btn_w = (right - left - (cols - 1) * gap) / cols
        row_h, row_gap = 62, 13

        for label, row, col, colspan, kind in layout:
            x1 = left + col * (btn_w + gap)
            x2 = x1 + btn_w * colspan + gap * (colspan - 1)
            y1 = top + row * (row_h + row_gap)
            y2 = y1 + row_h
            self._make_button(label, x1, y1, x2, y2, radius=18, kind=kind)

        # Equals button spans the full width, pill-shaped, black
        eq_y1 = top + 5 * (row_h + row_gap) + 8
        eq_y2 = eq_y1 + 55
        self._make_button("=", left, eq_y1, right, eq_y2, radius=27, kind="equal")

    def _make_button(self, label, x1, y1, x2, y2, radius, kind):
        bg = self.EQUAL_BG if kind == "equal" else self.BTN_BG
        fg = self.EQUAL_FG if kind == "equal" else self.BTN_FG
        fnt = self.equal_font if kind == "equal" else self.btn_font

        tag = f"btn_{label}_{x1}_{y1}"
        rect_id = create_rounded_rect(
            self.canvas, x1, y1, x2, y2, radius=radius, fill=bg, outline="", tags=(tag,)
        )
        text_id = self.canvas.create_text(
            (x1 + x2) / 2, (y1 + y2) / 2,
            text=label, font=fnt, fill=fg, tags=(tag,),
        )
        self.button_items[tag] = (rect_id, text_id, kind)

        self.canvas.tag_bind(tag, "<Button-1>", lambda e, l=label: self._on_button_click(l))
        self.canvas.tag_bind(tag, "<Enter>", lambda e, t=tag: self._set_hover(t, True))
        self.canvas.tag_bind(tag, "<Leave>", lambda e, t=tag: self._set_hover(t, False))
        self.canvas.tag_bind(tag, "<Enter>", lambda e: self.canvas.config(cursor="hand2"), add="+")
        self.canvas.tag_bind(tag, "<Leave>", lambda e: self.canvas.config(cursor=""), add="+")

    def _set_hover(self, tag, hovering):
        rect_id, _, kind = self.button_items[tag]
        if kind == "equal":
            color = self.EQUAL_BG_ACTIVE if hovering else self.EQUAL_BG
        else:
            color = self.BTN_BG_ACTIVE if hovering else self.BTN_BG
        self.canvas.itemconfig(rect_id, fill=color)

    # ---------------------------------------------------------
    # EVENT HANDLING
    # ---------------------------------------------------------
    def _on_key_press(self, event):
        key = event.char
        if key in "0123456789.+-*/%^":
            mapped = {"*": "\u00D7", "/": "\u00F7", "-": "\u2212"}.get(key, key)
            self._on_button_click(mapped)
        elif key in ("\r", "="):
            self._on_button_click("=")
        elif key == "\x08":  # Backspace key
            self._on_button_click("\u232B")
        elif key.lower() == "c":
            self._on_button_click("C")

    def _on_button_click(self, label):
        if label == "C":
            self.expression = ""
            self._set_display("0")
            return

        if label == "\u232B":  # backspace
            self.expression = self.expression[:-1]
            self._set_display(self.expression if self.expression else "0")
            return

        if label == "\u00B1":  # +/- toggle sign
            if self.expression.startswith("-"):
                self.expression = self.expression[1:]
            elif self.expression:
                self.expression = "-" + self.expression
            self._set_display(self.expression if self.expression else "0")
            return

        if label == "=":
            self._evaluate()
            return

        # Normalize display symbols to expression-safe characters
        symbol_map = {"\u00D7": "*", "\u00F7": "/", "\u2212": "-"}
        char = symbol_map.get(label, label)

        self.expression += char
        self._set_display(self.expression)

    def _set_display(self, text):
        self.display_text = text
        display_text = text.replace("*", "\u00D7").replace("/", "\u00F7")
        # keep leading '-' as minus sign character for consistency
        self.canvas.itemconfig(self.display_text_id, text=display_text)

    def _evaluate(self):
        """Safely evaluate the current expression."""
        if not self.expression:
            return

        safe_expr = self.expression.replace("^", "**")

        try:
            allowed_chars = set("0123456789.+-*/%() ")
            if not all(c in allowed_chars for c in safe_expr):
                raise ValueError("Invalid characters in expression")

            result = eval(safe_expr, {"__builtins__": {}}, {})

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            self.expression = str(result)
            self._set_display(str(result))

        except ZeroDivisionError:
            self._set_display("Error: /0")
            self.expression = ""
        except Exception:
            self._set_display("Error")
            self.expression = ""


def main():
    root = tk.Tk()
    Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()