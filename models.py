class InvalidParticipantError(Exception):
    def __init__(self, message="Participant not found in group."):
        super().__init__(message)

class Expense:
    def __init__(self, amount, payer, participants):
        self.amount = amount
        self.payer = payer
        self.participants = participants

    def split_amount(self):
        if not self.participants:
            raise ValueError("No participants to split expense among.")
        share = self.amount / len(self.participants)
        return {p: share for p in self.participants}

class Group:
    def __init__(self, members):
        self.members = members
        self.expenses = []

    def add_expense(self, expense):
        if expense.payer not in self.members:
            raise InvalidParticipantError(f"Payer '{expense.payer}' not in group.")
        if not all(p in self.members for p in expense.participants):
            raise InvalidParticipantError("One or more participants not in group.")
        self.expenses.append(expense)

    def compute_balances(self):
        balances = {m: 0 for m in self.members}
        for exp in self.expenses:
            shares = exp.split_amount()
            for p, s in shares.items():
                balances[p] -= s
            balances[exp.payer] += exp.amount
        return balances
