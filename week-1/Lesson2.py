raw_trade_ref = "  trd-gb-2026-00412 "
raw_trade_ref_clean = raw_trade_ref.strip().upper()
raw_counterparty = "   BARCLAYS bank plc"
raw_counterparty_clean = raw_counterparty.strip().title()
raw_amount = "£2,500,000.00"
raw_amount_clean = float(raw_amount.replace("£", "").replace(",", ""))
raw_currency = " gbp"
raw_currency_clean = raw_currency.strip().upper()
counterparty_year = raw_trade_ref_clean[7:11]
counterparty_countrycode = raw_trade_ref_clean[4:6]
raw_counterparty_split = raw_trade_ref_clean.split("-")
year = raw_counterparty_split[2]
code = raw_counterparty_split[-1]
print(f"{year} | {code}")
print(raw_trade_ref_clean.startswith("TRD"))
print(len((raw_trade_ref_clean)) == 17)
print(f"{raw_trade_ref_clean} | {raw_counterparty_clean} | {counterparty_countrycode} | {counterparty_year} | {raw_currency_clean} {raw_amount_clean:,.2f}")