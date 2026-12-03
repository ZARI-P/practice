account_holder = "zahra"
balance =800

print("--- welcome to the banking system ---")
print(f"welcome {account_holder} dear")
deposit_amount = 200
balance += deposit_amount
print(f"amount {deposit_amount}toman was deposited. ")
withdraw_amount = 600

if withdraw_amount <= balance:
    balance -= withdraw_amount
    print(f"amount {withdraw_amount} toman was successfully withdrawn. ")
else:
    print("your inventory is insufficient. ")
print("---------------------------------")
print(f"your final balances: {balance} toman. ")
print("---------------------------------------")
