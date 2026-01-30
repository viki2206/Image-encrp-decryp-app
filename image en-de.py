import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import os


# -----------------------
# Image Encryption Logic
# -----------------------
def process_image(path, key, mode):
    if not path:
        messagebox.showwarning("Warning", "Please select an image")
        return

    if not key.isdigit():
        messagebox.showwarning("Warning", "Enter numeric key only")
        return

    try:
        img = Image.open(path)
        pixels = img.load()

        width, height = img.size
        key = int(key) % 256

        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y][:3]

                pixels[x, y] = (
                    r ^ key,
                    g ^ key,
                    b ^ key
                )

        name, _ = os.path.splitext(path)

        if mode == "encrypt":
            output = name + "_encrypted.png"
        else:
            output = name + "_decrypted.png"

        img.save(output)

        messagebox.showinfo("Success", f"Saved as:\n{output}")

    except Exception:
        messagebox.showerror("Error", "Failed to process image")


# -----------------------
# GUI Functions
# -----------------------
def browse_file():
    file = filedialog.askopenfilename(
        filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp")]
    )
    path_entry.delete(0, tk.END)
    path_entry.insert(0, file)


def encrypt_image():
    process_image(path_entry.get(), key_entry.get(), "encrypt")


def decrypt_image():
    process_image(path_entry.get(), key_entry.get(), "decrypt")


# -----------------------
# GUI Layout
# -----------------------
root = tk.Tk()
root.title("Image Encryption & Decryption Tool")
root.geometry("400x230")
root.configure(bg="#f2f2f2")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Image Encryption & Decryption",
    font=("Arial", 14, "bold"),
    bg="#f2f2f2"
)
title.pack(pady=12)


# File chooser
frame1 = tk.Frame(root, bg="#f2f2f2")
frame1.pack(pady=8)

path_entry = tk.Entry(frame1, width=28)
path_entry.pack(side=tk.LEFT, padx=5)

browse_btn = tk.Button(frame1, text="Browse", command=browse_file)
browse_btn.pack(side=tk.LEFT)


# Key input
frame2 = tk.Frame(root, bg="#f2f2f2")
frame2.pack(pady=10)

tk.Label(frame2, text="Secret Key:", bg="#f2f2f2").pack(side=tk.LEFT)

key_entry = tk.Entry(frame2, width=10)
key_entry.pack(side=tk.LEFT, padx=5)


# Buttons
frame3 = tk.Frame(root, bg="#f2f2f2")
frame3.pack(pady=20)

tk.Button(frame3, text="Encrypt", width=12, command=encrypt_image).pack(side=tk.LEFT, padx=10)
tk.Button(frame3, text="Decrypt", width=12, command=decrypt_image).pack(side=tk.LEFT, padx=10)


root.mainloop()
