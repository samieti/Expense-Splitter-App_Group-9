import tkinter as tk
from tkinter import messagebox, filedialog
from models import Expense, Group, InvalidParticipantError
from settlement import Settlement
from utils import export_to_file


class ExpenseSplitterGUI:
    def __init__(self, root):
        # === Main window setup ===
        self.root = root
        self.root.title("Expense Splitter App")
        self.root.config(bg="#006400")  # Deep green background
        self.group = None

        # Create a main frame for better alignment
        main_frame = tk.Frame(root, bg="#006400", padx=20, pady=20)
        main_frame.pack(fill="both", expand=True)

        # === Title ===
        title_label = tk.Label(
            main_frame,
            text="💰 Expense Splitter App",
            font=("Arial", 18, "bold"),
            fg="white",
            bg="#006400"
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 15), sticky="w")

        # === Group Members ===
        tk.Label(main_frame, text="Group Members (comma separated):", fg="white", bg="#006400").grid(row=1, column=0, sticky="w", pady=3)
        self.members_entry = tk.Entry(main_frame, width=50)
        self.members_entry.grid(row=1, column=1, sticky="w", pady=3)

        tk.Button(main_frame, text="Create Group", bg="#004d00", fg="white",
                  font=("Arial", 10, "bold"), command=self.create_group).grid(row=2, column=1, sticky="e", pady=8)

        # === Expense Details ===
        tk.Label(main_frame, text="Expense Amount (₦):", fg="white", bg="#006400").grid(row=3, column=0, sticky="w", pady=3)
        self.amount_entry = tk.Entry(main_frame)
        self.amount_entry.grid(row=3, column=1, sticky="w", pady=3)

        tk.Label(main_frame, text="Payer:", fg="white", bg="#006400").grid(row=4, column=0, sticky="w", pady=3)
        self.payer_entry = tk.Entry(main_frame)
        self.payer_entry.grid(row=4, column=1, sticky="w", pady=3)

        tk.Label(main_frame, text="Participants (comma separated):", fg="white", bg="#006400").grid(row=5, column=0, sticky="w", pady=3)
        self.participants_entry = tk.Entry(main_frame, width=50)
        self.participants_entry.grid(row=5, column=1, sticky="w", pady=3)

        tk.Button(main_frame, text="Add Expense", bg="#004d00", fg="white",
                  font=("Arial", 10, "bold"), command=self.add_expense).grid(row=6, column=1, sticky="e", pady=8)

        # === Results Text Box ===
        tk.Label(main_frame, text="Results:", fg="white", bg="#006400").grid(row=7, column=0, sticky="nw", pady=5)
        self.result_text = tk.Text(main_frame, height=12, width=60, bg="white", fg="black")
        self.result_text.grid(row=7, column=1, sticky="w", pady=5)

        # === Export Button ===
        tk.Button(main_frame, text="Export Balances", bg="#004d00", fg="white",
                  font=("Arial", 10, "bold"), command=self.export_balances).grid(row=8, column=1, sticky="e", pady=10)

        # Make columns expand nicely
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_columnconfigure(1, weight=3)

    # === Create Group Function ===
    def create_group(self):
        members = [m.strip() for m in self.members_entry.get().split(",") if m.strip()]
        if not members:
            messagebox.showerror("Error", "Please enter at least one member.")
            return
        self.group = Group(members)
        messagebox.showinfo("Success", "Group created successfully!")

    # === Add Expense Function ===
    def add_expense(self):
        if not self.group:
            messagebox.showerror("Error", "Create a group first!")
            return
        try:
            amount = float(self.amount_entry.get())
            payer = self.payer_entry.get().strip()
            participants = [p.strip() for p in self.participants_entry.get().split(",") if p.strip()]

            expense = Expense(amount, payer, participants)
            self.group.add_expense(expense)

            balances = self.group.compute_balances()
            settlements = Settlement.compute_settlements(balances)

            self.result_text.config(state=tk.NORMAL)
            self.result_text.delete(1.0, tk.END)

            # Configure color tags for Paid / Owed / Owes
            self.result_text.tag_config("paid", foreground="green")
            self.result_text.tag_config("owes", foreground="red")
            self.result_text.tag_config("owed", foreground="blue")

            self.result_text.insert(tk.END, "📊 Current Balances:\n", "bold")
            for m, b in balances.items():
                if abs(b) < 0.01:
                    status = "✅ Paid"
                    tag = "paid"
                elif b > 0:
                    status = "🟩 Owed"
                    tag = "owed"
                else:
                    status = "🟥 Owes"
                    tag = "owes"

                self.result_text.insert(tk.END, f"{m}: ₦{b:.2f} — {status}\n", tag)

            self.result_text.insert(tk.END, "\n🤝 Settlements:\n", "bold")
            for s in settlements:
                self.result_text.insert(tk.END, s + "\n")

            self.result_text.config(state=tk.DISABLED)

        except (ValueError, InvalidParticipantError) as e:
            messagebox.showerror("Error", str(e))


    # === Export Balances Function ===
    def export_balances(self):
        if not self.group:
            messagebox.showerror("Error", "No group created yet.")
            return
        file = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
        if file:
            balances = self.group.compute_balances()
            settlements = Settlement.compute_settlements(balances)
            export_to_file(file, balances, settlements)
            messagebox.showinfo("Export", "Balances exported successfully!")


# === Run App ===
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseSplitterGUI(root)
    root.mainloop()
