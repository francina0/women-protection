import tkinter as tk
from tkinter import messagebox
import winsound  # For alarm sound on Windows
import threading

# ---------- Simulated Data ----------
user_location = "Lat: 28.6139, Lon: 77.2090 (Simulated)"
contacts = ["Family", "Police", "Emergency Contact"]
alert_msg = "🚨 SOS ALERT SENT!"

# ---------- Functions ----------
def send_alert():
    # Simulate sending SMS
    for contact in contacts:
        print(f"Message sent to {contact}: {alert_msg}")  # Simulation
    
    # Play alarm
    threading.Thread(target=play_alarm).start()  # Run alarm in separate thread

    # Show SOS popup with simulated location
    messagebox.showwarning(
        "🚨 EMERGENCY ALERT",
        f"{alert_msg}\n\nLocation: {user_location}"
    )

def show_helpline():
     messagebox.showinfo(
        "📞 Helpline Numbers",
        "Police: 100\nWomen Helpline: 181\nAmbulance: 108\nDomestic Violence: 1091"
    )

def play_alarm():
    # Play beep sound 3 times
    for _ in range(3):
        winsound.Beep(1000, 800)  # frequency 1000Hz, duration 800ms

def flash_sos():
    # Flash SOS button color
    current_color = sos_btn.cget("bg")
    new_color = "#ff5252" if current_color == "#ffffff" else "#ffffff"
    sos_btn.config(bg=new_color)
    root.after(500, flash_sos)  # Repeat every 0.5 sec

# ---------- Main Window ----------
root = tk.Tk()
root.title("Women Protection App")
root.geometry("420x520")
root.config(bg="#fce4ec")
root.resizable(False, False)

# ---------- Header ----------
header = tk.Frame(root, bg="#ad1457", height=80)
header.pack(fill="x")

title = tk.Label(
    header,
    text="👩‍🦰 Women Protection App",
    bg="#ad1457",
    fg="white",
    font=("Helvetica", 18, "bold")
)
title.pack(pady=20)

# ---------- Card Frame ----------
card = tk.Frame(
    root,
    bg="white",
    width=360,
    height=360,
    highlightbackground="#ad1457",
    highlightthickness=2
)
card.pack(pady=30)
card.pack_propagate(False)

# ---------- Message ----------
msg = tk.Label(
    card,
    text="Your Safety Matters 💖\nPress SOS in Emergency",
    bg="white",
    fg="#880e4f",
    font=("Arial", 14),
    justify="center"
)
msg.pack(pady=25)

# ---------- SOS Button ----------
sos_btn = tk.Button(
    card,
    text="🚨 SOS",
    font=("Arial", 24, "bold"),
    bg="#ffffff",
    fg="red",
    width=8,
    height=2,
    relief="flat",
    command=send_alert
)
sos_btn.pack(pady=30)

# Start flashing SOS button
flash_sos()

# ---------- Helpline Button ----------
help_btn = tk.Button(
    card,
    text="📞 Helpline Numbers",
    font=("Arial", 14),
    bg="#6a1b9a",
    fg="white",
    width=20,
    relief="flat",
    command=show_helpline
)
help_btn.pack(pady=15)

# ---------- Footer ----------
footer = tk.Label(
    root,
    text="Stay Strong • Stay Safe • You Are Not Alone ❤️",
    bg="#fce4ec",
    fg="#880e4f",
    font=("Arial", 11)
)
footer.pack(side="bottom", pady=15)

# ---------- Run ----------
root.mainloop()