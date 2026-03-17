from tkinter import *
from PIL import ImageTk, Image
import tkinter.messagebox as tkMessageBox
import ctypes
import json
import subprocess
import os
import time
from tqdm import tqdm

home = Tk()
home.title("Keylogger Detector")

directory = "./"

img = Image.open(directory + "/images/home.png")
img = ImageTk.PhotoImage(img)

panel = Label(home, image=img)
panel.pack(side="top", fill="both", expand="yes")

user32 = ctypes.windll.user32
user32.SetProcessDPIAware()

w = user32.GetSystemMetrics(0)
h = user32.GetSystemMetrics(1)

a = str(w//2 - 425)
b = str(h//2 - 325)

home.geometry("850x650+" + a + "+" + b)
home.resizable(0,0)


def get_process_list():

    process_list = []

    output = subprocess.check_output("tasklist", shell=True).decode()

    lines = output.splitlines()[3:]

    for line in lines:

        parts = line.split()

        if len(parts) >= 2:

            process_name = parts[0]
            pid = parts[1]

            process_list.append((process_name, pid))

    return process_list


def kill_keylogger(proc_name):

    try:
        subprocess.run(
            ["taskkill", "/F", "/T", "/IM", proc_name],
            capture_output=True,
            text=True
        )
        return True
    except:
        return False


def detectmain():

    os.system("cls")

    result = tkMessageBox.askquestion(
        "Anti Keylogger Tool",
        "Do you wish to scan the system?"
    )

    if result != "yes":
        return

    process_list = get_process_list()

    print("Searching for Keyloggers...")

    for i in tqdm(range(50), desc="Scanning", ncols=90):
        time.sleep(0.05)

    print("Scanning Completed.")

    with open("ioc.json") as f:
        ioc_list = json.load(f)

    detected = False

    for proc_name, pid in process_list:

        for ioc in ioc_list:

            if ioc["name"].lower() in proc_name.lower():

                detected = True

                tkMessageBox.showinfo(
                    "Keylogger Detected",
                    f"Suspicious Process Found\n\nProcess: {proc_name}\nPID: {pid}"
                )

                kill = tkMessageBox.askquestion(
                    "Terminate",
                    "Do you want to terminate this keylogger?"
                )

                if kill == "yes":

                    success = kill_keylogger(proc_name)

                    if success:
                        tkMessageBox.showinfo(
                            "Success",
                            f"{proc_name} terminated successfully."
                        )
                    else:
                        tkMessageBox.showerror(
                            "Error",
                            "Failed to terminate process.\nRun program as Administrator."
                        )

    if not detected:
        tkMessageBox.showinfo("Result","No Keylogger Detected")


def Exit():

    result = tkMessageBox.askquestion(
        "Keylogger Detector",
        "Are you sure you want to exit?",
        icon="warning"
    )

    if result == "yes":
        home.destroy()


Button(
    home,
    font=("",15),
    fg="white",
    bg="#a81728",
    width=25,
    text="Detect Keylogger",
    command=detectmain
).place(x=5,y=142)

Button(
    home,
    font=("",15),
    fg="white",
    bg="#a81728",
    width=25,
    text="Exit",
    command=Exit
).place(x=571,y=142)

home.mainloop()