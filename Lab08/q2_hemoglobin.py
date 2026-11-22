# Q2: Hemoglobin (Hb) Level Checker Form (Tkinter)
import tkinter as tk
from tkinter import ttk
 
 
class LowHemoglobinException(Exception):
    """Raised when Hb is below the normal range."""
 
 
class HighHemoglobinException(Exception):
    """Raised when Hb is above the normal range."""
 
 
# Normal ranges in g/dL
RANGES = {
    "Man":   (13.5, 17.5),
    "Woman": (12.0, 15.5),
    "Child": (11.0, 16.0),
}
 
 
def check_hemoglobin(category, hb):
    low, high = RANGES[category]
    if hb < low:
        raise LowHemoglobinException(
            f"Low Hemoglobin! (Normal for {category}: {low} - {high} g/dL)")
    if hb > high:
        raise HighHemoglobinException(
            f"High Hemoglobin! (Normal for {category}: {low} - {high} g/dL)")
 
 
class HemoglobinForm(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hemoglobin (Hb) Level Checker")
        self.geometry("430x250")
        self.resizable(False, False)
 
        tk.Label(self, text="Patient Category:").place(x=20, y=25)
        self.category = ttk.Combobox(self, values=list(RANGES),
                                     state="readonly", width=24)
        self.category.current(0)
        self.category.place(x=160, y=25)
 
        tk.Label(self, text="Hb Level (g/dL):").place(x=20, y=65)
        self.hb_entry = tk.Entry(self, width=27)
        self.hb_entry.place(x=160, y=65)
 
        tk.Button(self, text="Check Hb Level", width=24,
                  command=self.on_check).place(x=160, y=105)
 
        self.result = tk.Label(self, text="", font=("Arial", 10, "bold"),
                               wraplength=390, justify="left")
        self.result.place(x=20, y=155)
 
    def on_check(self):
        try:
            hb = float(self.hb_entry.get())
            if hb <= 0:
                raise ValueError
        except ValueError:
            self.result.config(text="Please enter a valid Hb value.",
                               fg="dark orange")
            return
 
        try:
            check_hemoglobin(self.category.get(), hb)
            self.result.config(
                text="Normal: Hb level is within the normal range.",
                fg="green")
        except LowHemoglobinException as ex:
            self.result.config(text=str(ex), fg="red")
        except HighHemoglobinException as ex:
            self.result.config(text=str(ex), fg="red")
 
 
if __name__ == "__main__":
    HemoglobinForm().mainloop()
