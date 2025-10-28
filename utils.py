import re

def parse_receipt_text(text):
    # Optional regex-based parser for receipt text
    match = re.findall(r"(\w+) paid ₦?(\d+)", text)
    if not match:
        return None
    return [(payer, float(amount)) for payer, amount in match]

def export_to_file(filename, balances, settlements):
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("📊 Current Balances:\n")
        for m, b in balances.items():
            if abs(b) < 0.01:
                status = "✅ Paid"
            elif b > 0:
                status = "🟩 Owed"
            else:
                status = "🟥 Owes"
            f.write(f"{m}: ₦{b:.2f} — {status}\n")

        f.write("\n🤝 Settlements:\n")
        for s in settlements:
            f.write(s + "\n")
