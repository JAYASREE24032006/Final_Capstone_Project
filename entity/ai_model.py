from decimal import Decimal


class AIModel:
    def __init__(self, model_id=None, name="", price_per_1000=Decimal("0"), approved=True):
        self._model_id = model_id
        self._name = name
        self._price_per_1000 = price_per_1000
        self._approved = approved

    @property
    def model_id(self):
        return self._model_id

    @model_id.setter
    def model_id(self, value):
        self._model_id = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def price_per_1000(self):
        return self._price_per_1000

    @price_per_1000.setter
    def price_per_1000(self, value):
        self._price_per_1000 = value

    @property
    def approved(self):
        return self._approved

    @approved.setter
    def approved(self, value):
        self._approved = value
