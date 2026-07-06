price = 100000
buyer_credit_is_good = False
if buyer_credit_is_good:
    Down_Payment = int(price) * 0.1
    print (f"Down_Payment: ${Down_Payment}")
else:
    Down_Payment  = int(price) * 0.2
    print (f"Down_Payment: ${Down_Payment}")