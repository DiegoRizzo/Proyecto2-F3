# -- Proyecto 2: Simulación de Comportamiento de un Tubo de Rayos Catódicos (CRT) --
# Universidad del Valle de Guatemala
# Laboratorio Física 3 - Sección 20
# Adrián López - 231361
# Diego Sandoval - 231977
# Andrés Chivalán - 21534
# Diego Rizzo - 22955
import math
import tkinter
import customtkinter as ctk
import turtle
import threading
import sys
from tkdial import Dial
from widgets.spinbox import CTkSpinbox
from widgets.tooltip import ToolTip

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

HEIGHT = 430
WIDTH = 840

cbt = {}
Value1 = 1
Value2 = 1
onLoop = True

def description():
    tools = {
        Label1: "This is the window refreshed rate, this can lead to quality render but slower drawing time, or a short drawing time but sharp renders",
        Label2: "It effectively makes the electron travel faster, making the image brighter",
        Label3: "Move the plates in relation to each other in an angle from 0 to 180 degrees",
        Label4: "Choose between some plate frequency relations optimized for Lissajous curves",
        custom: "Manually enter the frequency relation",
        color_btn._canvas: "Change the electron beam color",
        reset_btn: "Clear the canvas",
        checkbox: "Lock-Mode"
    }
    for i in tools:
        ToolTip(
            i,
            msg = tools[i],
            delay = 0.7,
            follow = True,
            bg = ctk.ThemeManager.theme["CTkFrame"]["top_fg_color"][1],
            fg = ctk.ThemeManager.theme["CTkLabel"]["text_color"][1]
            )

def change_value():
    global Value1, Value2
    if custom.get() == 1:
        Value1 = int(spinbox1.get())
        Value2 = int(spinbox2.get())
    else:
        val_list = var.get().split(",")
        Value1 = int(val_list[0])
        Value2 = int(val_list[1])

def lockmode():
    global Value1, Value2
    if checkbox.get() == 1:
        Value1 = 0
        Value2 = 0
    else:
        Value1 = 1
        Value2 = 1

def frequency_mode():
    spinbox1.place_forget()
    spinbox2.place_forget()
    radiobtn1.place_forget()
    radiobtn2.place_forget()
    radiobtn3.place_forget()
    radiobtn4.place_forget()

    if custom.get() == 1:
        spinbox1.place(x = 20, y = 345)
        spinbox2.place(x = 155, y = 345)
        change_value()
    else:
        radiobtn1.place(x = 25, y = 350)
        radiobtn2.place(x = 85, y = 350)
        radiobtn3.place(x = 145, y = 350)
        radiobtn4.place(x = 205, y = 350)
        change_value()

def color():
    def change_color(i = 7):
        if i == 7:
            color_btn.configure(fg_color = "white", state = "normal")
            knob2.configure(color_gradient = ("black", "white"))
        else:
            color_btn.configure(fg_color = cbt[i].cget("fg_color"), state = "normal")
            if cbt[i].cget("fg_color") == "chartreuse":
                cbt[i].configure(fg_color = "green")
            elif cbt[i].cget("fg_color") == "magenta":
                cbt[i].configure(fg_color = "pink")
            knob2.configure(color_gradient = ("black", cbt[i].cget("fg_color")))
        win2.destroy()

    color_btn.configure(state = "disabled")
    colors = ["red", "chartreuse", "blue", "cyan", "yellow", "magenta"]
    win2 = ctk.CTkToplevel()
    win2.maxsize(180, 75)
    win2.minsize(180, 75)
    win2.title("")
    win2.protocol("WM_DELETE_WINDOW", change_color)

    x = 0
    for i in range(6):
        cbt[x] = ctk.CTkButton(master = win2, width = 50, hover = False, text = "", fg_color = colors[x], command = lambda i = i: change_color(i))
        if i < 3:
            cbt[x].grid(row = 0, column = i, padx = 5, pady = (5, 0))
        else:
            cbt[x].grid(row = 1, column = 5 - i, padx = 5, pady = 5)
        x += 1

def x(t):
    return (slider_h.get() / 100) * math.cos((Value1 * t))

def y(t):
    return (slider_v.get() / 100) * math.cos((Value2 * t) + degrees_to_radians(slider.get()))

def degrees_to_radians(deg):
    return (deg * math.pi / 180)

def draw(t):
    try:
        x_axis = x(t * 0.1 * (int(knob1.value) / 50))
        y_axis = y(t * 0.1 * (int(knob1.value) / 50))

        x_value.goto(x_axis * 100, -300)
        y_value.goto(300, +y_axis * 100)
        screen_value.goto(x_axis * 215, y_axis * 150)

        if color_btn.cget("fg_color") == "red": screen_value.pencolor(int(knob2.value), 0, 0)
        elif color_btn.cget("fg_color") == "chartreuse": screen_value.pencolor(0, int(knob2.value), 0)
        elif color_btn.cget("fg_color") == "blue": screen_value.pencolor(0, 0, int(knob2.value))
        elif color_btn.cget("fg_color") == "cyan": screen_value.pencolor(0, int(knob2.value), int(knob2.value))
        elif color_btn.cget("fg_color") == "magenta": screen_value.pencolor(int(knob2.value), 0, int(knob2.value))
        elif color_btn.cget("fg_color") == "yellow": screen_value.pencolor(int(knob2.value), int(knob2.value), 0)
        elif color_btn.cget("fg_color") == "white": screen_value.pencolor(int(knob2.value), int(knob2.value), int(knob2.value))
        
        screen_value.pendown()
        y_value.pendown()
        x_value.pendown()
    except:
        pass

def reset():
    x_value.clear()
    y_value.clear()
    screen_value.clear()

def stop():
    global onLoop
    onLoop = False
    message = tkinter.messagebox.askquestion("Salir", "¿Seguro que deseas salir?")
    if message == "si":
        print("Saliendo... (Ignorar mensajes de error)")
        app.after(1000, app.destroy())
        sys.exit()
    else:
        onLoop = True
        main()

def main():
    t = 0
    while onLoop:
        draw(t)
        t += 1

# ----- Aplicación principal -----

app = ctk.CTk()
app.title("Simulación CRT - Física 3")
app.geometry((f"{WIDTH}x{HEIGHT}"))

app.grid_columnconfigure(0, weight = 1)
app.grid_rowconfigure(0, weight = 1)
app.protocol("WM_DELETE_WINDOW", stop)
app.resizable(width = False, height = False)
app.bind("<1>", lambda event: event.widget.focus_set())

frame1 = ctk.CTkFrame(master = app)
frame1.grid(padx = 20, pady = 20, sticky = "nsew")

Label = ctk.CTkLabel(master = frame1, text = "Simulación de un CRT", font = ("Arial", 33))
Label.grid(row = 0, padx = 10, pady = 10, sticky = "w")

bar = ctk.CTkProgressBar(master = frame1, width = 280, height = 5, corner_radius = 10, progress_color = ctk.ThemeManager.theme["CTkSlider"]["fg_color"][1])
bar.place(x = 10, y = 55)
bar.set(0)

var = tkinter.StringVar()

Label1 = ctk.CTkLabel(master = frame1, text = "Latencia")
Label1.grid(row = 1, padx = (55, 0), pady = (20, 0), sticky = "w")

knob1 = Dial(
    master = frame1,
    bg = ctk.ThemeManager.theme["CTkFrame"]["fg_color"][1],
    start = 1,
    end = 100,
    radius = 40,
    unit_length = 9,
    unit_width = 4,
    text_color = ctk.ThemeManager.theme["CTkLabel"]["text_color"][1],
    color_gradient = ("green", "cyan")
)
knob1.place(x = 25, y = 110)

Label2 = ctk.CTkLabel(master = frame1, text = "Voltaje")
Label2.grid(row = 1, padx = (190, 0), pady = (20, 0), sticky = "w")

knob2 = Dial(
    master = frame1,
    bg = ctk.ThemeManager.theme["CTkFrame"]["fg_color"][1],
    start = 0,
    end = 255,
    radius = 40,
    unit_length = 9,
    unit_width = 4,
    text = "V: ",
    integer = True,
    text_color = ctk.ThemeManager.theme["CTkLabel"]["text_color"][1],
    color_gradient = ("black", "cyan")
)
knob2.set(255)
knob2.place(x = 160, y = 110)

Label3 = ctk.CTkLabel(master = frame1, text = "Desfase: 0.0", anchor = "w")
Label3.place(x = 25, y = 250)

slider = ctk.CTkSlider(
    master = frame1,
    width = 240,
    from_ = 0,
    to = 180,
    number_of_steps = 180,
    button_color = "white",
    button_hover_color = None,
    command = lambda event: Label3.configure(text = "Desfase: " + str(slider.get()))
)
slider.place(x = 20, y = 285)
slider.set(0)

Label4 = ctk.CTkLabel(master = frame1, text = "Frecuencia", anchor = "w")
Label4.place(x = 25, y = 310)

radiobtn1 = ctk.CTkRadioButton(master = frame1, variable = var, value = "1,1", text = "1:1", command = change_value)
radiobtn2 = ctk.CTkRadioButton(master = frame1, variable = var, value = "1,2", text = "1:2", command = change_value)
radiobtn3 = ctk.CTkRadioButton(master = frame1, variable = var, value = "1,3", text = "1:3", command = change_value)
radiobtn4 = ctk.CTkRadioButton(master = frame1, variable = var, value = "2,3", text = "2:3", command = change_value)
radiobtn1.select()

slider_h = ctk.CTkSlider(
    master = frame1,
    from_ = -100,
    to = 100,
    number_of_steps = 200,
    width = 460,
    progress_color = None
)
slider_h.place(x = 295, y = 350)

slider_v = ctk.CTkSlider(
    master = frame1,
    from_ = -100,
    to = 100,
    number_of_steps = 200,
    height = 320,
    orientation = "vertical",
    progress_color = None
)
slider_v.place(x = 765, y = 5)

checkbox = ctk.CTkCheckBox(master = frame1, text = "", command = lockmode)
checkbox.place(x = 760, y = 340)

color_btn = ctk.CTkButton(master = frame1, width = 30, hover = False, fg_color = "cyan", text = "", command = color)
color_btn.place(x = 125, y = 215)

custom = ctk.CTkSwitch(master = frame1, width = 30, text = "Custom", command = frequency_mode)
custom.place(x = 170, y = 315)

spinbox1 = CTkSpinbox(master = frame1, min_value = 0, max_value = 99, command = change_value)
spinbox2 = CTkSpinbox(master = frame1, min_value = 0, max_value = 99, command = change_value)
frequency_mode()

# ----- Área de dibujo -----

canvas = tkinter.Canvas(master = frame1, bg = "black", relief = "flat", highlightthickness = 0, width = 450, height = 320)
canvas.place(x = 300, y = 10)

screen = turtle.TurtleScreen(canvas)
screen.bgcolor("black")
screen.colormode(255)

x_value = turtle.RawTurtle(screen)
y_value = turtle.RawTurtle(screen)
screen_value = turtle.RawTurtle(screen)

x_value.shape("circle")
y_value.shape("circle")
screen_value.shape("circle")

x_value.color(ctk.ThemeManager.theme["CTkButton"]["fg_color"][1])
y_value.color(ctk.ThemeManager.theme["CTkButton"]["fg_color"][1])

x_value.penup()
y_value.penup()
screen_value.penup()

screen_value.turtlesize(0.5)
screen_value.pensize(5)

reset_btn = ctk.CTkButton(
    master = frame1,
    width = 1,
    height = 1,
    fg_color = "black",
    bg_color = "black",
    hover = False,
    command = reset,
    text = "↻",
    text_color = "white"
)
reset_btn.place(x = 730, y = 10)

description()

if __name__ == "__main__":
    threading.Thread(target = main).start()
    app.mainloop()