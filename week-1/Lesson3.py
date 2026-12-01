trade_ref = "TRD-GB-2026-00412"
counterparty = "Barclays Bank Plc"
amount = 2500000.00
currency = "YPN"
is_settled = True
maturity_date = None

if amount >= 10000000:
    print("Large")
elif amount >= 1000000:
    print("Medium")
elif amount < 1000000:
    print("Small")
if not trade_ref.startswith("TRD") or len(trade_ref) != 17:
    print("REJECTED: invalid trade reference")
elif counterparty is None or counterparty.strip() == "":
    print("REJECTED: counterparty missing")
elif amount <= 0:
    print("REJECTED: amount must be positive")
elif currency not in ["USD", "GBP", "EUR"]:
    print("REJECTED: unsupported currency")
else:
    print("Valid")
if is_settled:
    print("Settled")
elif is_settled == False and maturity_date is None:
    print(f"Pending: Maturity date missing")
else:
    print("Pending")