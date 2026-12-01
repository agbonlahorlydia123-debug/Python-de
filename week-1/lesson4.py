currencies = ["GBP", "USD", "EUR", "JPY", "CHF"]
amounts = [2500000.0, 750000.0, 12000000.5, 4300000.0, 980000.99]
supported_currencies = 0
unsupported_currencies = 0
total_amount = 0
count = 0
#for currency in currencies:
#    print("Currency:", currency)
#for currency in currencies:
#    if currency in ["GBP", "USD", "EUR"]:
#        print(f"{currency}: Supported")
 #   else:
 #       print(f"{currency}: Not supported")
#for currency in currencies:
 #   if currency in ["GBP", "USD", "EUR"]:
 #       supported_currencies += 1
  #      print(f"{currency}: Supported")
  #  else: 
 #       unsupported_currencies += 1
 #       print(f"{currency}: Not supported")
#print(f"Supported: {supported_currencies}")
#print(f"Unsupported: {unsupported_currencies}")
#for amount in amounts:
  #  total_amount += amount
   # count += 1
   # print(f"£{amount:,.2f}")
#print(f"total of {total_amount}")
#print(f"Count: {count}")
#print (f"Average £{total_amount/count:,.2f}")
#for amount in amounts:
##    if amount >= 1000000.0:
#        total_amount += amount
#        count += 1
#        print(f" £{amount:,.2f}")
#print(f"£{total_amount:,.2f}")
#print(f"Count: {count}")
#print(f"Average: £{total_amount/count:,.2f}")
#for row, amount in enumerate(amounts, start =1):
#    if amount <= 1000000.0:
 #       print(f"Row {row}: £{amount:,.2f} below threshold")
 #   else:
 #       print(f"Row {row}: £{amount:,.2f}")
raw_amounts = ["2500000.00", "", "750000", "12000000.50", "   ", "4300000"]
skipped = 0 
total = 0
for row, raw in enumerate(raw_amounts, start =1):
    if raw.strip() == "":
        skipped += 1
        print(f"Row {row}: skipped, blank value")
        if skipped >= 2:
            print(f"ERROR: too many bad rows, stopping load and break.")
            break
        continue
    amount = float(raw)
    total += amount
    print(f"Row {row}: £{amount:,.2f}")
print(f"Skipped: {skipped}")
print(f"Total: £{total:,.2f}")
