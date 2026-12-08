
class BankAccount:

    def __init__(self, name, balance):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.name = name
        self.__balance = balance  # Private attribute

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.__balance += amount
        return self.get_balance()

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.__balance:
            raise ValueError("Insufficient funds")

        self.__balance -= amount
        return self.get_balance()

    def get_balance(self):
        return self.__balance


# Create an account
account = BankAccount("Ullas", 1000)

print(account.name)

# print("Account holder:", account.name)
print("Initial balance:", account.get_balance())

# # Multiple deposits
# print("After deposit:", account.deposit(500))
# print("After deposit:", account.deposit(200))

# # Successful withdrawals
# print("After withdrawal:", account.withdraw(300))
# print("After withdrawal:", account.withdraw(400))

# # Insufficient funds
# try:
#     account.withdraw(2000)
# except ValueError as e:
#     print("Error:", e)

# # Invalid deposit
# try:
#     account.deposit(-100)
# except ValueError as e:
#     print("Error:", e)

# # Invalid withdrawal
# try:
#     account.withdraw(0)
# except ValueError as e:
#     print("Error:", e)

# # Final balance
# print("Final balance:", account.get_balance())

# # Try accessing the private attribute
# try:
#     print(account.__balance)
# except AttributeError as e:
#     print("Private access error:", e)
