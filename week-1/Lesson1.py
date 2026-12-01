trade_id = "123456789"
counter_party_name = "Max Enterprises"
notional_amount ="2500000.00"
fx_rate = 1.2674
is_trade_settled = True
maturity_date = None

print(type(trade_id))
print(type(counter_party_name))
print(type(fx_rate))
print(type(is_trade_settled))
print(type(maturity_date))
print(type(notional_amount))
notional_amount = float(notional_amount)
notional_amount_usd = notional_amount * fx_rate
print(type(notional_amount_usd))
print(type(notional_amount))
print(f"Trade {trade_id} with {counter_party_name}: £{notional_amount} = ${notional_amount_usd} USD")