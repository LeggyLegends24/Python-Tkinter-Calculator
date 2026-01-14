import tkinter as tk
import math
from PIL import ImageTk, Image
import winsound
import os

#Root Config
calculator_app = tk.Tk()
calculator_app.geometry("600x800")
calculator_app.title("Calculator")


#Extra
current_song = "No Song Selected"
current_option = tk.StringVar(value = current_song)

image_list = []

for image in os.listdir("images"):
    image_list.append(f"images/{image}")

song_list = []

for sound in os.listdir("songs/wav"):
    song_list.append(f"songs/wav/{sound}")

ImageToOpen = image_list[0]
current_image = tk.StringVar(value = ImageToOpen)

img = Image.open(ImageToOpen)
image = img.resize((1920,1080))
image = ImageTk.PhotoImage(image)

panel = tk.Label(calculator_app,
                 image = image)
panel.pack()

panel.place(relx = 0.5,
            rely = 0.5,
            anchor = "center")

#Extra - Commands

def play_song():
    song = current_option.get()
    winsound.PlaySound(str(song), winsound.SND_ASYNC)

def pause_song():
    winsound.PlaySound(None, 0)

def resize_image():
    new_img = Image.open(current_image.get())
    new_w = calculator_app.winfo_width()
    new_h = calculator_app.winfo_height()
    out = new_img.resize((new_w, new_h))
    out = ImageTk.PhotoImage(out)
    panel.configure(image = out)
    panel.image = out

#Commands

def float_test(number):
    try:
        float(number)
        digit = True
    except ValueError:
        digit = False
    return digit

def formatted(number):
    number = "{:,}".format(number)
    if str(number)[-2] ==  "." and str(number)[-1] ==  "0":
        number = format(number).removesuffix(".0")
    return number

def power(number1, number2):
    try:
        float(number1) ** float(number2)
        valid = True
    except OverflowError:
        valid = False
    if valid:
        float(number1) ** float(number2)
        result = float(number1) ** float(number2)
        result = formatted(result)
    else:
        result = "error - result too large"
    return result


def calculate(operation):
    num1 = number_entry_1.get()
    num2 = number_entry_2.get()
    if not float_test(num1) or not float_test(num2):
        results_list.insert(tk.END, "error")
        return

    if operation ==  "+":
        result = float(num1) + float(num2)
        result = formatted(result)
        if float(num1) == 9 and float(num2) == 10:
            result = 21
        results_list.insert(tk.END, f"{num1} + {num2} = {result}")

    elif operation ==  "-":
        result = float(num1) - float(num2)
        result = formatted(result)
        results_list.insert(tk.END, f"{num1} - {num2} = {result}")

    elif operation ==  "x":
        result = float(num1) * float(num2)
        result = formatted(result)
        results_list.insert(tk.END, f"{num1} x {num2} = {result}")

    elif operation ==  "÷":
        result = float(num1) / float(num2)
        result = formatted(result)
        results_list.insert(tk.END, f"{num1} ÷ {num2} = {result}")

    elif operation ==  "^":
        result = power(float(num1), float(num2))
        results_list.insert(tk.END, f"{num1} ^ {num2} = {result}")

    elif operation ==  "!":
        result = math.factorial(int(num1))
        result = formatted(result)
        results_list.insert(tk.END, f"!{num1} = {result}")

    elif operation ==  "√":
        result = math.sqrt(float(num1))
        result = formatted(result)
        results_list.insert(tk.END, f"√{num1} = {result}")

    elif operation ==  "3√":
        result = math.cbrt(float(num1))
        result = formatted(result)
        results_list.insert(tk.END, f"³√{num1} = {result}")

    elif operation ==  "//":
        result = float(num1) // float(num2)
        result = formatted(result)
        results_list.insert(tk.END, f"{num1} // {num2} = {result}")

    elif operation ==  "%":
        result = float(num1) % float(num2)
        result = formatted(result)
        results_list.insert(tk.END, f"{num1} % {num2} = {result}")

    elif operation ==  "sin":
        result = math.sin(float(num1))
        result = formatted(result)
        results_list.insert(tk.END, f"sin({num1}) = {result}")

    elif operation ==  "cos":
        result = math.cos(float(num1))
        result = formatted(result)
        results_list.insert(tk.END, f"cos({num1}) = {result}")

    elif operation ==  "tan":
        result = math.tan(float(num1))
        result = formatted(result)
        results_list.insert(tk.END, f"tan({num1}) = {result}")

    elif operation ==  "log":
        result = math.log(float(num2), float(num1))
        result = formatted(result)
        results_list.insert(tk.END, f"log({num1}, {num2}) = {result}")

    elif operation ==  "inv_sin":
        try:
            math.asin(float(num1))
            valid = True
        except ValueError:
            valid = False
        if valid:
            result = math.asin(float(num1))
            result = formatted(result)
        else:
            result = "error"

        results_list.insert(tk.END, f"sin⁻¹({num1}) = {result}")

    elif operation ==  "inv_cos":
        try:
            math.acos(float(num1))
            valid = True
        except ValueError:
            valid = False
        if valid:
            result = math.acos(float(num1))
            result = formatted(result)
        else:
            result = "error"

        results_list.insert(tk.END, f"cos⁻¹({num1}) = {result}")

    elif operation ==  "inv_tan":
        result = math.atan(float(num1))
        result = formatted(result)
        results_list.insert(tk.END, f"tan⁻¹({num1}) = {result}")

#Labels

title = tk.Label(text = "Tkinter Calculator",
                 font = ["Consolas",
                         20,
                         "bold",
                         "underline"],
                 bg = "pale turquoise",
                 fg = "black",
                 relief = "raised",
                 borderwidth = 5)
title.pack()

title.place (x = 0, y = 0)

number_entry_1 = tk.Entry(font = ("Consolas",10,"bold"),
                        bg = "pale turquoise",
                        fg = "black",
                        relief = "groove",
                        borderwidth = 5,
                        width = 37)
number_entry_1.pack()

number_entry_1.place (relx = 0.2775,
                    rely = 0.075,
                    anchor = "center")

number_entry_2 = tk.Entry(font = ("Consolas", 10, "bold"),
                          bg = "pale turquoise",
                          fg = "black",
                          relief = "groove",
                          borderwidth = 5,
                          width = 37)
number_entry_2.pack()

number_entry_2.place (relx = 0.7225,
                      rely = 0.075,
                      anchor = "center")

results_list = tk.Listbox(font = ("Consolas",10,"bold"),
                          bg = "pale turquoise",
                          fg = "black",
                          relief = "groove",
                          borderwidth = 5,
                          width = 75,
                          height = 35)
results_list.pack()

results_list.place (relx = 0.5,
                    rely = 0.45,
                    anchor = "center")

#Buttons

addition_button = tk.Button(text = "+",
                            font = ("Consolas",10,"bold"),
                            bg = "pale turquoise",
                            fg = "black",
                            relief = "groove",
                            borderwidth = 5,
                            width = 2,
                            height = 1,
                            command = lambda: calculate("+"))
addition_button.pack()

addition_button.place (relx = 0.1,
                       rely = 0.85,
                       anchor = "center")

subtraction_button = tk.Button(text = "-",
                               font = ("Consolas", 10, "bold"),
                               bg = "pale turquoise",
                               fg = "black",
                               relief = "groove",
                               borderwidth = 5,
                               width = 2,
                               height = 1,
                               command = lambda: calculate("-"))
subtraction_button.pack()

subtraction_button.place (relx = 0.2,
                          rely = 0.85,
                          anchor = "center")

multiplication_button = tk.Button(text = "x",
                                  font = ("Consolas", 10, "bold"),
                                  bg = "pale turquoise",
                                  fg = "black",
                                  relief = "groove",
                                  borderwidth = 5,
                                  width = 2,
                                  height = 1,
                                  command = lambda: calculate("x"))
multiplication_button.pack()

multiplication_button.place (relx = 0.3,
                             rely = 0.85,
                             anchor = "center")

division_button = tk.Button(text = "÷",
                            font = ("Consolas", 10, "bold"),
                            bg = "pale turquoise",
                            fg = "black",
                            relief = "groove",
                            borderwidth = 5,
                            width = 2,
                            height = 1,
                            command = lambda: calculate("÷"))
division_button.pack()

division_button.place (relx = 0.4,
                       rely = 0.85,
                       anchor = "center")

power_button = tk.Button(text = "^",
                         font = ("Consolas", 10, "bold"),
                         bg = "pale turquoise",
                         fg = "black",
                         relief = "groove",
                         borderwidth = 5,
                         width = 2,
                         height = 1,
                         command = lambda: calculate("^"))
power_button.pack()

power_button.place (relx = 0.5,
                    rely = 0.85,
                    anchor = "center")

factorial_button = tk.Button(text = "!",
                             font = ("Consolas", 10, "bold"),
                             bg = "pale turquoise",
                             fg = "black",
                             relief = "groove",
                             borderwidth = 5,
                             width = 2,
                             height = 1,
                             command = lambda: calculate("!"))
factorial_button.pack()

factorial_button.place (relx = 0.6,
                        rely = 0.85,
                        anchor = "center")

square_root_button = tk.Button(text = "√",
                               font = ("Consolas", 10, "bold"),
                               bg = "pale turquoise",
                               fg = "black",
                               relief = "groove",
                               borderwidth = 5,
                               width = 2,
                               height = 1,
                               command = lambda: calculate("√"))
square_root_button.pack()

square_root_button.place (relx = 0.7,
                          rely = 0.85,
                          anchor = "center")

cube_root_button = tk.Button(text = "³√",
                             font = ("Consolas", 10, "bold"),
                             bg = "pale turquoise",
                             fg = "black",
                             relief = "groove",
                             borderwidth = 5,
                             width = 2,
                             height = 1,
                             command = lambda: calculate("3√"))
cube_root_button.pack()

cube_root_button.place (relx = 0.8,
                        rely = 0.85,
                        anchor = "center")

floor_button = tk.Button(text = "//",
                         font = ("Consolas", 10, "bold"),
                         bg = "pale turquoise",
                         fg = "black",
                         relief = "groove",
                         borderwidth = 5,
                         width = 2,
                         height = 1,
                         command = lambda: calculate("//"))
floor_button.pack()

floor_button.place (relx = 0.9,
                    rely = 0.85,
                    anchor = "center")

modulus_button = tk.Button(text = "%",
                           font = ("Consolas", 10, "bold"),
                           bg = "pale turquoise",
                           fg = "black",
                           relief = "groove",
                           borderwidth = 5,
                           width = 2,
                           height = 1,
                           command = lambda: calculate("%"))
modulus_button.pack()

modulus_button.place (relx = 0.1,
                      rely = 0.9,
                      anchor = "center")

sin_button = tk.Button(text = "sin",
                       font = ("Consolas", 10, "bold"),
                       bg = "pale turquoise",
                       fg = "black",
                       relief = "groove",
                       borderwidth = 5,
                       width = 2,
                       height = 1,
                       command = lambda: calculate("sin"))
sin_button.pack()

sin_button.place (relx = 0.2,
                  rely = 0.9,
                  anchor = "center")

cos_button = tk.Button(text = "cos",
                       font = ("Consolas", 10, "bold"),
                       bg = "pale turquoise",
                       fg = "black",
                       relief = "groove",
                       borderwidth = 5,
                       width = 2,
                       height = 1,
                       command = lambda: calculate("cos"))
cos_button.pack()

cos_button.place (relx = 0.3,
                  rely = 0.9,
                  anchor = "center")

tan_button = tk.Button(text = "tan",
                       font = ("Consolas", 10, "bold"),
                       bg = "pale turquoise",
                       fg = "black",
                       relief = "groove",
                       borderwidth = 5,
                       width = 2,
                       height = 1,
                       command = lambda: calculate("tan"))
tan_button.pack()

tan_button.place (relx = 0.4,
                  rely = 0.9,
                  anchor = "center")

inv_sin_button = tk.Button(text = "s⁻¹",
                           font = ("Consolas", 10, "bold"),
                           bg = "pale turquoise",
                           fg = "black",
                           relief = "groove",
                           borderwidth = 5,
                           width = 2,
                           height = 1,
                           command = lambda: calculate("inv_sin"))
inv_sin_button.pack()

inv_sin_button.place (relx = 0.5,
                      rely = 0.9,
                      anchor = "center")

inv_cos_button = tk.Button(text = "c⁻¹",
                           font = ("Consolas", 10, "bold"),
                           bg = "pale turquoise",
                           fg = "black",
                           relief = "groove",
                           borderwidth = 5,
                           width = 2,
                           height = 1,
                           command = lambda: calculate("inv_cos"))
inv_cos_button.pack()

inv_cos_button.place (relx = 0.6,
                      rely = 0.9,
                      anchor = "center")

inv_tan_button = tk.Button (text = "t⁻¹",
                            font = ("Consolas", 10, "bold"),
                            bg = "pale turquoise",
                            fg = "black",
                            relief = "groove",
                            borderwidth = 5,
                            width = 2,
                            height = 1,
                            command = lambda: calculate("inv_tan"))
inv_tan_button.pack()

inv_tan_button.place (relx = 0.7,
                      rely = 0.9,
                      anchor = "center")

log_button = tk.Button(text = "log",
                       font = ("Consolas", 10, "bold"),
                       bg = "pale turquoise",
                       fg = "black",
                       relief = "groove",
                       borderwidth = 5,
                       width = 2,
                       height = 1,
                       command = lambda: calculate("log"))
log_button.pack()

log_button.place (relx = 0.8,
                  rely = 0.9,
                  anchor = "center")

image_refresh_button = tk.Button(text = "↻",
                                 font = ("Consolas", 10, "bold"),
                                 bg = "pale turquoise",
                                 fg = "black",
                                 relief = "groove",
                                 borderwidth = 5,
                                 width = 2,
                                 height = 1,
                                 command = lambda: resize_image())
image_refresh_button.pack()

image_refresh_button.place (relx = 0.975,
                            rely = 0.025,
                            anchor = "center")

music_play_button = tk.Button(text = "♪",
                              font = ("Consolas", 10, "bold"),
                              bg = "pale turquoise",
                              fg = "black",
                              relief = "groove",
                              borderwidth = 5,
                              width = 2,
                              height = 1,
                              command = lambda: play_song())
music_play_button.pack()

music_play_button.place (relx = 0.875,
                         rely = 0.025,
                         anchor = "center")

music_stop_button = tk.Button(text = "■",
                              font = ("Consolas", 10, "bold"),
                              bg = "pale turquoise",
                              fg = "black",
                              relief = "groove",
                              borderwidth = 5,
                              width = 2,
                              height = 1,
                              command = lambda: pause_song())
music_stop_button.pack()

music_stop_button.place (relx = 0.825,
                         rely = 0.025,
                         anchor = "center")

image_list_menu = tk.OptionMenu(calculator_app,
                               current_image,
                               *image_list)
image_list_menu.pack()

image_list_menu.place (relx = 0.65,
                      rely = 0.025,
                      width = 180,
                      anchor = "center")

song_list_menu = tk.OptionMenu(calculator_app,
                               current_option,
                               *song_list)
song_list_menu.pack()

song_list_menu.place (relx = 0.65,
                      rely = 0.050,
                      width = 180,
                      anchor = "center")

calculator_app.mainloop()