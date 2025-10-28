import os
import unittest
from gui import ExpenseSplitterGUI
import tkinter as tk

def run_gui():
    """Launch the main Expense Splitter GUI."""
    root = tk.Tk()
    app = ExpenseSplitterGUI(root)
    root.mainloop()

def run_tests():
    """Run all unit tests from test_logic.py."""
    loader = unittest.TestLoader()
    suite = loader.discover('.', pattern='test_logic.py')
    runner = unittest.TextTestRunner()
    runner.run(suite)

def main_menu():
    """Menu for testing or running the GUI."""
    while True:
        print("\n=== Expense Splitter App ===")
        print("1. Run GUI")
        print("2. Run Tests")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            run_gui()
        elif choice == '2':
            run_tests()
        elif choice == '3':
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == '__main__':
    main_menu()
