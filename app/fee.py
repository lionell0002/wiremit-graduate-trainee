from decimal import Decimal, ROUND_HALF_UP

#function to calculate our fee per transfer
def calculate_fee(amount):
    amount = Decimal(str(amount)) #turns the amount into decimal

    fee = amount * Decimal('0.03') #finds 3% of the transfer amount

    if fee < Decimal('2.00'):
        fee = Decimal('2.00') #compares 3% of amount with 2 and if less, replaces it with 2.00

    return fee.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP) #rounds the fee to 2 decimal places and rounds up