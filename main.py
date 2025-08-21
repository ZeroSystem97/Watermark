import tkinter
from tkinter import *
from tkinter import filedialog, messagebox
from PIL import ImageTk, Image, ImageDraw, ImageFont

loaded_image = None
watermarked_image = None

def browse_image():
    try:
        global loaded_image
        file = filedialog.askopenfilename(initialdir="", filetypes=[("Image file", (".png", ".jpg", ".jpeg"))])
        if file:
            photo = Image.open(file)
            photo = photo.resize((500, 600), Image.Resampling.LANCZOS)
            img = ImageTk.PhotoImage(photo)
            display_image.config(image=img)
            display_image.image = img
            loaded_image = photo
            return file

    except FileNotFoundError:
        messagebox.showerror("Unfound file", "The selected file was not found.")

def add_watermark_text_popup():
    if loaded_image is None:
        messagebox.showwarning("No Image", "Please open an image first.")
        return

    popup = tkinter.Toplevel(window)
    popup.title("Add Watermark")

    tkinter.Label(popup, text="Enter Watermark Text:").pack(pady=10)
    text_entry = tkinter.Entry(popup, width=30)
    text_entry.pack(pady=5)

    def apply_watermark():
        global watermarked_image
        text = text_entry.get()
        if not text.strip():
            messagebox.showwarning("Empty Text", "Please enter some text.")
            return
        watermarked = add_watermark(loaded_image, text)
        tk_img = ImageTk.PhotoImage(watermarked)
        display_image.config(image=tk_img)
        display_image.image = tk_img
        watermarked_image = watermarked
        popup.destroy()

    tkinter.Button(popup, text="Apply", command=apply_watermark).pack(pady=10)

def add_watermark(image, text="Watermark"):
    watermarked = image.copy()
    draw = ImageDraw.Draw(watermarked)

    w, h = image.size
    font_size = min(w, h) // 10

    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except OSError:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), text, font=font)
    text_w, text_h = bbox[2] - bbox[0], bbox[3] - bbox[1]

    margin = 10
    x = w - text_w - margin
    y = h - text_h - margin

    draw.text((x-2, y-2), text, font=font, fill="black")
    draw.text((x, y), text, font=font, fill="white")

    return watermarked


def add_logo():
    global loaded_image, watermarked_image
    if loaded_image is None:
        messagebox.showwarning("No Image", "Please open an image first.")
        return

    file = filedialog.askopenfilename(initialdir="", filetypes=[("Image file", (".png", ".jpg", ".jpeg"))])
    if file:
        logo = Image.open(file).convert("RGBA")
        logo = logo.resize((50, 60), Image.Resampling.LANCZOS)

        watermarked = loaded_image.copy().convert("RGBA")

        w, h = watermarked.size
        lw, lh = logo.size
        margin = 10
        position = (w - lw - margin, h - lh - margin)

        watermarked.paste(logo, position, logo)

        watermarked = watermarked.convert("RGB")

        tk_img = ImageTk.PhotoImage(watermarked)
        display_image.config(image=tk_img)
        display_image.image = tk_img
        watermarked_image = watermarked


def save_image():
    global watermarked_image, loaded_image

    if watermarked_image is not None:
        image_to_save = watermarked_image
    elif loaded_image is not None:
        image_to_save = loaded_image
    else:
        messagebox.showwarning("No Image", "No image to save.")
        return

    file = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG file", "*.png"), ("JPEG file", "*.jpg"), ("All files", "*.*")])
    if file:
        image_to_save.save(file)
        messagebox.showinfo("Saved", f"Image saved as:\n{file}")

window = Tk()
window.title("Watermark")
window.config(padx=100, pady=50, bg="black")

placeholder = Image.new("RGB", (500, 600), "white")
placeholder_tk = ImageTk.PhotoImage(placeholder)
display_image = tkinter.Label(window, image=placeholder_tk, bg="white")
display_image.grid(column=1, row=1, padx=20, pady=20)

opem_image = Button(text="Open Image", bg="white", highlightbackground="white", padx=20, pady=10 ,command=browse_image)
opem_image.grid(column=1, row=2, pady=5)

add_text = Button(text="Add Text", bg="white", highlightbackground="white", padx=20, pady=10, command=add_watermark_text_popup)
add_text.grid(column=1, row=3, sticky="w", padx=10, pady=5)

add_logo_btn = Button(text="Add Logo", bg="white", highlightbackground="white", padx=20, pady=10, command=add_logo)
add_logo_btn.grid(column=1, row=3, sticky="e", padx=10, pady=5)

save = Button(text="Save Image", bg="white", highlightbackground="white", padx=20, pady=10, command=save_image)
save.grid(column=1, row=4, pady=5)

window.mainloop()