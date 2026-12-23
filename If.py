price = 1000000
good_credit=False

if good_credit:
    down_payment=0.1* price
    print(f'The down payment of the house for the buyer is ${down_payment}')
else:
    down_payment=0.2*price
    print(f'The down payment of the house for the buyer is ${down_payment}')