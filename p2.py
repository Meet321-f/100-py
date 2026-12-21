import tkinter as tk
from importlib import import_module
import time

try:
    Image = import_module("PIL.Image")
    ImageTk = import_module("PIL.ImageTk")
except ModuleNotFoundError as exc:
    if exc.name == "PIL":
        raise SystemExit("Pillow is required. Install it with: python -m pip install Pillow") from exc
    raise


root=tk.Tk()
root.title("Image slide show")
root.geometry("900x1600")

# List of image paths
image_paths =[
    r"E:\141 to ---\210.jpeg",
    r"E:\141 to ---\209.jpeg",
    r"E:\141 to ---\156.png",
    r"E:\141 to ---\199.jpeg",
    r"E:\141 to ---\203.jpeg"

]

image_size = (800, 600)  # Resize images to this size
images=[]
for path in image_paths:
    img = Image.open(path)
    img = img.resize(image_size)
    images.append(img)      # Add each image in the list

# convert PIL image in to TK image
final_img = []
for image in images:
    photo = ImageTk.PhotoImage(image)
    final_img.append(photo)  # Add each TK image in the list
    
# Label  widget to keep photuuuuuuuuu
image_label = tk.Label(root)
image_label.pack(pady=30)

# Slide show
def slide_show():
    for photo in final_img:
        image_label.config(image=photo)
        image_label.image = photo  # Keep a reference to avoid garbage collection
        root.update()  # Update the GUI to display the image
        time.sleep(2)  # Display each image for 2 seconds


# Button to start the slide show
play_button= tk.Button(
    root,
    text="PLay The Slide Show",
    font=("Arial", 16),
    command=slide_show
)
play_button.pack(pady=20)

root.mainloop()