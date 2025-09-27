from PIL import Image, ImageEnhance, ImageTk, ImageFilter
import tkinter as tk
from tkinter import filedialog, messagebox
import os

# Variables globales
img = None
img_display = None
filepath = None

# Función para abrir la imagen
def open_image():
    global img, img_display, filepath
    filepath = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif")])
    if filepath:
        img = Image.open(filepath)
        img_display = img.copy()
        update_image_display()

# Función para actualizar la imagen en la interfaz
def update_image_display():
    global img_display
    tk_img = ImageTk.PhotoImage(img_display)
    img_label.config(image=tk_img)
    img_label.image = tk_img

# Función para guardar la imagen modificada
def save_image():
    global img_display, filepath
    if img_display:
        save_filepath = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")])
        if save_filepath:
            img_display.save(save_filepath)
            messagebox.showinfo("Guardado", f"Imagen guardada en {save_filepath}")
    else:
        messagebox.showwarning("Advertencia", "No hay imagen para guardar")

# Función para rotar la imagen
def rotate_image():
    global img_display
    if img_display:
        img_display = img_display.rotate(90, expand=True)
        update_image_display()

# Función para redimensionar la imagen
def resize_image():
    global img_display
    if img_display:
        new_width = int(width_entry.get())
        new_height = int(height_entry.get())
        img_display = img_display.resize((new_width, new_height))
        update_image_display()

# Función para recortar la imagen
def crop_image():
    global img_display
    if img_display:
        crop_box = (100, 100, 400, 400)  # Puedes modificar estas coordenadas
        img_display = img_display.crop(crop_box)
        update_image_display()

# Función para ajustar el brillo de la imagen
def adjust_brightness():
    global img_display
    if img_display:
        enhancer = ImageEnhance.Brightness(img_display)
        brightness_factor = float(brightness_scale.get())
        img_display = enhancer.enhance(brightness_factor)
        update_image_display()

# Función para convertir la imagen a escala de grises
def convert_to_grayscale():
    global img_display
    if img_display:
        img_display = img_display.convert("L")
        update_image_display()

# Función para aplicar un desenfoque a la imagen
def apply_blur():
    global img_display
    if img_display:
        img_display = img_display.filter(ImageFilter.BLUR)
        update_image_display()

# Configuración de la ventana principal
root = tk.Tk()
root.title("Editor de Imágenes Avanzado")

# Área para mostrar la imagen
img_label = tk.Label(root)
img_label.pack()

# Botón para abrir imagen
btn_open = tk.Button(root, text="Abrir Imagen", command=open_image)
btn_open.pack(pady=5)

# Botón para guardar imagen
btn_save = tk.Button(root, text="Guardar Imagen", command=save_image)
btn_save.pack(pady=5)

# Botón para rotar imagen
btn_rotate = tk.Button(root, text="Rotar Imagen 90°", command=rotate_image)
btn_rotate.pack(pady=5)

# Campos para redimensionar la imagen
tk.Label(root, text="Ancho:").pack(pady=2)
width_entry = tk.Entry(root)
width_entry.pack(pady=2)
tk.Label(root, text="Alto:").pack(pady=2)
height_entry = tk.Entry(root)
height_entry.pack(pady=2)
btn_resize = tk.Button(root, text="Redimensionar", command=resize_image)
btn_resize.pack(pady=5)

# Botón para recortar imagen
btn_crop = tk.Button(root, text="Recortar Imagen", command=crop_image)
btn_crop.pack(pady=5)

# Control para ajustar brillo
tk.Label(root, text="Ajustar Brillo:").pack(pady=2)
brightness_scale = tk.Scale(root, from_=0.1, to=2.0, resolution=0.1, orient=tk.HORIZONTAL)
brightness_scale.set(1.0)
brightness_scale.pack(pady=2)
btn_brightness = tk.Button(root, text="Aplicar Brillo", command=adjust_brightness)
btn_brightness.pack(pady=5)

# Botón para convertir a escala de grises
btn_gray = tk.Button(root, text="Convertir a Escala de Grises", command=convert_to_grayscale)
btn_gray.pack(pady=5)

# Botón para aplicar desenfoque
btn_blur = tk.Button(root, text="Aplicar Desenfoque", command=apply_blur)
btn_blur.pack(pady=5)

# Iniciar la interfaz gráfica
root.mainloop()
