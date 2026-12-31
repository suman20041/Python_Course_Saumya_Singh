# pillow library use for image processing

import tkinter as tk
import time
from PIL import Image, ImageTk

# image sub module - image open and resize karne ke liye use hota hai
# imagetk sub module - convert PIL image to tkinter image

# Main Application Window
root = tk.Tk()
root.title("Photo Slideshow Album")
root.geometry("500x500")

# we use r because the path take as raw string and inside raw string whatever character we use that is not special character 
# Raw string: A raw string is a string in which escape characters (like \n or \t) are treated as normal text instead of special characters.The r tells Python to treat the string as raw text.
# pwd
# List of Image Paths
image_path = [
    r"C:\Users\DELL\OneDrive\Desktop\Album\img0.jpeg",
    r"C:\Users\DELL\OneDrive\Desktop\Album\img1.jpeg",
    r"C:\Users\DELL\OneDrive\Desktop\Album\img2.jpeg",
    r"C:\Users\DELL\OneDrive\Desktop\Album\img3.jpeg",
    r"C:\Users\DELL\OneDrive\Desktop\Album\img4.jpeg",
    r"C:\Users\DELL\OneDrive\Desktop\Album\img5.jpeg",
]

image_size = (700, 700)
images = [] #PIL compatible Image list
for path in image_path:
    img = Image.open(path)
    img = img.resize(image_size)
    images.append(img) #Adding each image in the list

# Covert PIL Images into Tkinter compatible Image 
final_images =  []
for img in images: #images list pai traverse kiye
    photo = ImageTk.PhotoImage(img) #convert PIL Images into Tkinter
    final_images.append(photo)   

# label widget to keep photuuu
image_label = tk.Label(root)
image_label.pack(pady=30) # pack() use -tkinter literally packs all the widgets one after the oter in a window...button window ke bahar nehi jata hai 
# pack() method is commonly used in Tkinter to arrange GUI widgets (such as buttons, labels, text boxes) inside a window.

# SlideShow Function
def start_slideshow():
    for photo in final_images:
        image_label.config(image=photo)
        image_label.image = photo
        root.update()
        time.sleep(2)

# Button   
play_button = tk.Button(
    root,
    text = "Play the slideshow",
    font=("Arial", 17),
    command=start_slideshow
)  

play_button.pack(pady=40)

root.mainloop()