class Settlement:
    @staticmethod
    def compute_settlements(balances):
        debtors = []
        creditors = []
        settlements = []

        for person, balance in balances.items():
            if balance < 0:
                debtors.append([person, -balance])
            elif balance > 0:
                creditors.append([person, balance])

        i, j = 0, 0
        while i < len(debtors) and j < len(creditors):
            debtor, debt_amt = debtors[i]
            creditor, cred_amt = creditors[j]
            settled = min(debt_amt, cred_amt)

            settlements.append(f"{debtor} owes {creditor} ₦{settled:.2f}")
            debtors[i][1] -= settled
            creditors[j][1] -= settled

            if debtors[i][1] == 0:
                i += 1
            if creditors[j][1] == 0:
                j += 1
        return settlements
