#!/usr/bin/env python3
"""Simple desktop popup demo using Tkinter."""

import tkinter as tk
from tkinter import messagebox


def show_popup():
    """Display the message box when the button is clicked."""
    messagebox.showinfo("Desktop Popup", "Button clicked!")


def main():
    root = tk.Tk()
    root.title("Desktop Popup Demo")
    root.geometry("360x180")
    root.resizable(False, False)

    tk.Label(
        root,
        text="Click the button below to trigger the popup:",
        font=("Arial", 12),
        wraplength=320,
        justify="center",
    ).pack(pady=20)

    tk.Button(
        root,
        text="Click me",
        command=show_popup,
        width=18,
        height=2,
    ).pack()

    root.mainloop()


if __name__ == "__main__":
    main()
