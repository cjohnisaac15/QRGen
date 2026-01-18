"""
QR Code Generator with UI (Tkinter)

Features:
- Simple GUI for URL input
- Button click to generate QR code
- Input validation
- Status messages for user feedback
- QR image saved locally

Tkinter is included with Python by default.
"""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import messagebox

import qrcode


def is_probably_a_url(text: str) -> bool:
    """Basic URL validation."""
    if not text.strip():
        return False

    if text.startswith(("http://", "https://")):
        return True

    domain_pattern = r"^[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)+(/.*)?$"
    return re.match(domain_pattern, text) is not None


def normalize_url(text: str) -> str:
    """Ensure URL has a scheme."""
    text = text.strip()
    if text.startswith(("http://", "https://")):
        return text
    return f"https://{text}"


def generate_qr_code(url: str) -> Path:
    """Generate and save a QR code image."""
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = output_dir / f"qr_{timestamp}.png"

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(file_path)

    return file_path


def on_generate_click() -> None:
    """Handle Generate QR button click."""
    user_input = url_entry.get().strip()

    if not is_probably_a_url(user_input):
        messagebox.showerror("Invalid URL", "Please enter a valid URL.")
        return

    url = normalize_url(user_input)
    file_path = generate_qr_code(url)

    status_label.config(
        text=f"QR Code created successfully!\nSaved at:\n{file_path.resolve()}",
        fg="green"
    )


# -------------------------------
# UI Setup
# -------------------------------
root = tk.Tk()
root.title("QR Code Generator")
root.geometry("450x250")
root.resizable(False, False)

# Title Label
title_label = tk.Label(
    root,
    text="QR Code Generator",
    font=("Arial", 16, "bold")
)
title_label.pack(pady=10)

# URL Entry
url_label = tk.Label(root, text="Enter URL:")
url_label.pack()

url_entry = tk.Entry(root, width=50)
url_entry.pack(pady=5)
url_entry.focus()

# Generate Button
generate_button = tk.Button(
    root,
    text="Generate QR Code",
    command=on_generate_click,
    bg="#4CAF50",
    fg="white",
    width=20
)
generate_button.pack(pady=10)

# Status Label
status_label = tk.Label(root, text="", wraplength=400, justify="center")
status_label.pack(pady=10)

# Run the app
root.mainloop()
