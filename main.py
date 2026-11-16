import json
import os
from retrogameclass import RetroGame
import tkinter as tk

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
        if price =< 0:
            return False, "Price must be above zero."
        if stock < 0:
            return False, "Stock cannot be negative."
        new_game = RetroGame(
        title.strip(), console.strip(), price, stock, condition.strip()
        )
        self.inventory.append(new_game)
        self.save(inventory)
        Return True, f"'{new_game.title}' added for {new_game.console} at {new_game.price} with {new_game.stock} copy."

    def sell_game(self, index, quantity=1):
        if not (0 <= index < len(self.inventory)):
            return False, "Invalid game selection."

        game = self.inventory[index]
        if game.sell_copy(quantity):
            self.save_inventory()
            return True, f"Sold {quantity} copy of {game.title}. Remaining stock: {game.stock}"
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

if __name__ == "__main__":
    manager = InventoryManager()

