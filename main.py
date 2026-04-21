import tkinter as tk

app = tk.Tk()
app.title("Make Money V1")
app.config(bg="#459e42")
app.iconbitmap("assets/logo.ico")
# Set the window width and height
width = 250
height = 350
app.geometry(f"{width}x{height}")

def save():
    global money, invested_money
    with open("DATA/money.mm", "w") as f:
        f.write(str(money))
    with open("DATA/invested.mm", "w") as f:
        f.write(str(invested_money))

def load():
    global money, invested_money
    with open("DATA/money.mm", "r") as f:
        money = f.read()
        money = float(money)
    with open("DATA/invested.mm", "r") as f:
        invested_money = f.read()
        invested_money = float(invested_money)

# Variables
money = 0.00 # The amount of money the player currently has
invested_money = 0 # The money being invested

load()

def earn():
    global money
    money += 1
    label.config(text=f"${money}")

def invest_command():
    global money, invested_money
    invested_money += money
    money = 0

    label.config(text=f"${money}")
    invested_label.config(text=f"Money Invested: ${invested_money}")

# To invest your money with the right %, works as a save function too
def double_invest():
    global invested_money
    invested_money *= 1.0001
    invested_label.config(text=f"Money Invested: ${invested_money:.2f}")

    app.after(1000, double_invest, )
    save()

def claim_money():
    global money, invested_money
    money += invested_money
    invested_money = 0
    label.config(text=f"${money:.2f}")
    invested_label.config(text=f"Money Invested: ${invested_money:.2f}")


# Button to earn money
button = tk.Button(app, text='Earn', width=14, height=5, bg="green", relief="flat", command=earn) # Line 38?
button.place(x=width / 2, y=125, anchor='center')

# Button to "claim" your cash
claim_button = tk.Button(app, text='Collect', width=8, height=1, bg="green", relief="flat", command=claim_money)
claim_button.place(x=140, y=275)

# Button to invest
invest = tk.Button(app, text='Invest Money', width=12, height=1, bg="green", relief="flat", command=invest_command) # Line 38?
invest.place(x=20, y=275)


label = tk.Label(app, text=f'${money}', font=("Arial", 13))
label.place(x=width/2, y=10, anchor="center")

invested_label = tk.Label(app, text=f'Money Invested: ${money}', font=("Arial", 10))
invested_label.place(x=125, y=330, anchor="center")

def on_exit():
    app.destroy()
    save()

app.protocol("WM_DELETE_WINDOW", on_exit)

double_invest()
app.mainloop()