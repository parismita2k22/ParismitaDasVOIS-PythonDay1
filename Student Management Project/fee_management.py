# fee_management.py

class Fee:
    def __init__(self, total_fee):
        self.total_fee = total_fee
        self.amount_paid = 0

    def pay_fee(self, amount):
        """This method will allow payment to be made and update the fee status."""
        if amount <= 0:
            print("Amount should be positive!")
            return
        if self.amount_paid + amount > self.total_fee:
            print(f"Amount exceeds the total fee! Remaining fee: {self.total_fee - self.amount_paid}")
        else:
            self.amount_paid += amount
            print(f"Payment of {amount} received. Total Paid: {self.amount_paid}, Remaining Fee: {self.total_fee - self.amount_paid}")

    def fee_status(self):
        return f"Fee Status: Paid {self.amount_paid} of {self.total_fee}"

    def get_fee_details(self):
        return f"Total Fee: {self.total_fee}, Paid: {self.amount_paid}, Remaining: {self.total_fee - self.amount_paid}"