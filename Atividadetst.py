import customtkinter as ctk
from PIL import Image

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue") 

app = ctk.CTk()
app.geometry("400x400")
app.title("Atividade bete")

image_path = "senac-seeklogo.png"
pil_image = Image.open(image_path)
pil_image = pil_image.resize((150, 150))

ctk_image = ctk.CTkImage(light_image=pil_image, dark_image=pil_image, size=(150, 150))

image_label = ctk.CTkLabel(app, image=ctk_image, text="")
image_label.pack(pady=10)
ctk.CTkLabel(app, text="Atividade")

button = ctk.CTkButton(app, text="Cadastro")
button2 = ctk.CTkButton(app, text="login")
button.pack(pady=5)
button2.pack(pady=5)

app.mainloop()
