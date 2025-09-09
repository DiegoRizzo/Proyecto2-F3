from __future__ import annotations

import time
import tkinter as tk
from typing import Callable, Union

class ToolTip(tk.Toplevel):

    def __init__(
        self,
        widget: tk.Widget,
        msg: Union[str, Callable] = None,
        delay: float = 0.0,
        follow: bool = True,
        refresh: float = 1.0,
        x_offset: int = +10,
        y_offset: int = +10,
        parent_kwargs: dict = {"bg": "black", "padx": 1, "pady": 1},
        **message_kwargs,
    ):
        self.widget = widget
        tk.Toplevel.__init__(self, **parent_kwargs)
        self.overrideredirect(True)

        self.msgVar = tk.StringVar()
        self.msg = msg
        self.delay = delay
        self.follow = follow
        self.refresh = refresh
        self.x_offset = x_offset
        self.y_offset = y_offset
        self.status = "outside"
        self.last_moved = 0
        tk.Message(self, textvariable = self.msgVar, aspect = 1000, **message_kwargs).grid()
        self.widget.bind("<Enter>", self.on_enter, add = "+")
        self.widget.bind("<Leave>", self.on_leave, add = "+")
        self.widget.bind("<Motion>", self.on_enter, add = "+")
        self.widget.bind("<ButtonPress>", self.on_leave, add = "+")

    def on_enter(self, event) -> None:
        self.last_moved = time.time()

        if self.status == "outside":
            self.status = "inside"

        if not self.follow:
            self.status = "inside"
            self.withdraw()

        self.geometry(f"+{event.x_root + self.x_offset}+{event.y_root + self.y_offset}")

        self.after(int(self.delay * 1000), self._show)

    def on_leave(self, event=None) -> None:
        self.status = "outside"
        self.withdraw()

    def _show(self) -> None:
        if self.status == "inside" and time.time() - self.last_moved > self.delay:
            self.status = "visible"

        if self.status == "visible":
            try:
                self.msgVar.set(self.msg())
            except TypeError:
                self.msgVar.set(self.msg)
            except:
                raise (
                    "Error: ToolTip `msg` must be a string or string returning "
                    + f"function instead `msg` of type {type(self.msg)} was input"
                )
            self.deiconify()

            self.after(int(self.refresh * 1000), self._show)