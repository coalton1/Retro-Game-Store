import json
import os
from retrogameclass import RetroGame
import tkinter as tk
from tkinter import messagebox

class InventoryManager:
    def __init__(self, data_file="inventory.json"):
        self.data_file = data_file
        self.inventory = self.load_inventory()

    def load_inventory(self):
        if not os.path.exists(self.data_file):
            start_games = [
                RetroGame("Super Mario 64", "N64", 54.99, 4, "Good"),
                RetroGame("Kingdom Hearts", "PS2", 14.99, 2, "Great"),
                RetroGame("The Legend of Zelda: Ocarina of Time", "N64", 89.99, 1, "Okay")
            ]
            self.inventory = start_games
            self.save_inventory()
            return start_games

        with open(self.data_file, "r",) as file:
            raw_data = json.load(file)
            return [
                RetroGame(
                    item["title"],
                    item["console"],
                    item["price"],
                    item["stock"],
                    item["condition"]
                )
                for item in raw_data
            ]

    def save_inventory(self):
        data_to_save = [game.to_dict() for game in self.inventory]
        with open(self.data_file, "w", encoding="utf-8") as file:
            json.dump(data_to_save, file, indent=4)

    def add_game(self, title, console, price, stock, condition):
        if not title.strip() or not console.strip():
            return False, "Title and console cannot be empty."
        if price <= 0:
            return False, "Price must be above zero."
        if stock < 0:
            return False, "Stock cannot be negative."
        new_game = RetroGame(
        title.strip(), console.strip(), price, stock, condition.strip()
        )
        self.inventory.append(new_game)
        self.save_inventory()
        copies = "copy" if new_game.stock == 1 else "copies"
        return True, f"'{new_game.title}' added for {new_game.console} at {new_game.price} with {new_game.stock} {copies}."

    def sell_game(self, index, quantity=1):
        if not (0 <= index < len(self.inventory)):
            return False, "Invalid game selection."

        game = self.inventory[index]
        if game.sell_copy(quantity):
            self.save_inventory()
            return True, f"Sold {quantity} { 'copy' if quantity == 1 else 'copies' } of {game.title}. Remaining stock: {game.stock}"
        return False, "Out of stock! Cannot complete sale."

    def restock_game(self, index, quantity):
        if not (0 <= index < len(self.inventory)):
            return False, "Invalid game selection."
        if quantity <= 0:
            return False, "Restock quantity must be greater than zero."

        game = self.inventory[index]
        game.restock(quantity)
        self.save_inventory()
        return True, f"Updated stock for {game.title}: {game.stock}"

    def search_by_console(self, target_console):
        target = target_console.strip().lower()
        return [
            game for game in self.inventory 
            if target in game.console.lower()
        ]
manager = InventoryManager()

root = tk.Tk()
root.title("Retro Game Inventory")
root.geometry("620x550")

def update_list(games_to_show=None):
    game_listbox.delete(0, tk.END)
    if games_to_show is None:
        games_to_show = manager.inventory

    for game in games_to_show:
        game_listbox.insert(tk.END, str(game))

def sell_button_click():
    selected = game_listbox.curselection()
    if not selected:
        messagebox.showwarning("Oops", "Select a game from the list first!")
        return

    index = selected[0]
    success, message = manager.sell_game(index, 1)
    status_label.config(text=message)
    update_list()


def restock_button_click():
    selected = game_listbox.curselection()
    if not selected:
        messagebox.showwarning("Oops", "Select a game from the list first!")
        return

    index = selected[0]
    success, message = manager.restock_game(index, 1)
    status_label.config(text=message)
    update_list()


def search_button_click():
    console_name = search_entry.get()
    results = manager.search_by_console(console_name)
    update_list(results)
    status_label.config(text=f"Showing results for '{console_name}'")


def show_all_click():
    search_entry.delete(0, tk.END)
    update_list()
    status_label.config(text="Showing all games")


def add_button_click():
    try:
        price = float(price_entry.get())
        stock = int(stock_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Price and Stock must be numbers!")
        return

    success, message = manager.add_game(
        title_entry.get(),
        console_entry.get(),
        price,
        stock,
        condition_entry.get()
    )

    if success:
        title_entry.delete(0, tk.END)
        console_entry.delete(0, tk.END)
        price_entry.delete(0, tk.END)
        stock_entry.delete(0, tk.END)
        condition_entry.delete(0, tk.END)
        condition_entry.insert(0, "Good")
        update_list()

    status_label.config(text=message)

tk.Label(root, text="Search by Console:").pack(pady=(10, 0))
search_frame = tk.Frame(root)
search_frame.pack(pady=5)

search_entry = tk.Entry(search_frame, width=20)
search_entry.pack(side="left", padx=5)
tk.Button(search_frame, text="Search", command=search_button_click).pack(side="left")
tk.Button(search_frame, text="Show All", command=show_all_click).pack(side="left", padx=5)

game_listbox = tk.Listbox(root, width=65, height=10)
game_listbox.pack(pady=10, padx=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Sell 1 Copy", command=sell_button_click).pack(side="left", padx=10)
tk.Button(btn_frame, text="Restock +1", command=restock_button_click).pack(side="left", padx=10)

status_label = tk.Label(root, text="Welcome!", fg="blue")
status_label.pack(pady=5)

tk.Label(root, text="--- Add a New Game ---").pack(pady=(10, 5))

form_frame = tk.Frame(root)
form_frame.pack()

tk.Label(form_frame, text="Title:").grid(row=0, column=0, sticky="e")
title_entry = tk.Entry(form_frame)
title_entry.grid(row=0, column=1, pady=2)

tk.Label(form_frame, text="Console:").grid(row=1, column=0, sticky="e")
console_entry = tk.Entry(form_frame)
console_entry.grid(row=1, column=1, pady=2)

tk.Label(form_frame, text="Price:").grid(row=2, column=0, sticky="e")
price_entry = tk.Entry(form_frame)
price_entry.grid(row=2, column=1, pady=2)

tk.Label(form_frame, text="Stock:").grid(row=3, column=0, sticky="e")
stock_entry = tk.Entry(form_frame)
stock_entry.grid(row=3, column=1, pady=2)

tk.Label(form_frame, text="Condition:").grid(row=4, column=0, sticky="e")
condition_entry = tk.Entry(form_frame)
condition_entry.insert(0, "Good")
condition_entry.grid(row=4, column=1, pady=2)

tk.Button(root, text="Add Game", command=add_button_click).pack(pady=10)

update_list()
root.mainloop()

if __name__ == "__main__":
    manager = InventoryManager()

