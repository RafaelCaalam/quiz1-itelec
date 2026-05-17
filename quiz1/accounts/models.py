from django.db import models


class Account(models.Model):
    """A simple account model with protected balance handling."""

    name = models.CharField(max_length=255)
    _balance = models.FloatField(default=0.0)

    def display_info(self):
        """Return account information in a friendly sentence."""
        return f"Account of {self.name} has balance {self._balance}"

    def deposit(self, amount):
        """Deposit money into the account if the amount  is positive."""
        if amount > 0:
            self._balance += amount
            self.save(update_fields=["_balance"])
            return f"Deposit successful. New balance is {self._balance}"
        return "Deposit failed. Amount must be greater than 0."

    def withdraw(self, amount):
        """Withdraw money only when sufficient balance is available."""
        if amount <= 0:
            return "Withdrawal failed. Amount must be greater than 0."
        if amount <= self._balance:
            self._balance -= amount
            self.save(update_fields=["_balance"])
            return f"Withdrawal successful. New balance is {self._balance}"
        return "Withdrawal failed. Insufficient funds."

    def get_balance(self):
        """Return the current protected balance."""
        return self._balance

    def set_balance(self, amount):
        """Set a new balance only when the amount is not negative."""
        if amount >= 0:
            self._balance = amount
            self.save(update_fields=["_balance"])
            return f"Balance updated to {self._balance}"
        return "Balance update failed. Amount cannot be negative."
