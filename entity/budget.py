from decimal import Decimal


class Budget:
    def __init__(self, budget_id=None, department_id=None, budget_month=None, amount=Decimal("0")):
        self._budget_id = budget_id
        self._department_id = department_id
        self._budget_month = budget_month
        self._amount = amount

    @property
    def budget_id(self):
        return self._budget_id

    @budget_id.setter
    def budget_id(self, value):
        self._budget_id = value

    @property
    def department_id(self):
        return self._department_id

    @department_id.setter
    def department_id(self, value):
        self._department_id = value

    @property
    def budget_month(self):
        return self._budget_month

    @budget_month.setter
    def budget_month(self, value):
        self._budget_month = value

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = value
