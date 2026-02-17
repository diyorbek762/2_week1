class BankAccount:
    bank_name = 'Urgench Bank'
    total_accounts = 0 
    min_balance = 10
    def __init__(self, owner, initial_balance):
        self.owner = owner
        self.balance = initial_balance
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f'Deposited {amount}. New balance: {self.balance} ')
    def withdraw(self, amount):
        if self.balance - amount >= BankAccount.min_balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Insufficient funds or below minimum balance")
    def display_account_info(self):
        print(f"Owner: {self.owner}, Balance: {self.balance}, Bank: {BankAccount.bank_name}")
    
ali = BankAccount('Ali', 100)
vali = BankAccount('Vali', 50)
ali.display_account_info()
ali.deposit(50)
ali.withdraw(80)
vali.display_account_info()
vali.withdraw(100)
print(f'Total accounts created: {BankAccount.total_accounts}')
