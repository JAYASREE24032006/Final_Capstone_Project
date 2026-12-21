from decimal import Decimal


class UsageEvent:
    def __init__(self, usage_id=None, user_id=None, model_id=None, prompt_id=None, budget_id=None, tokens=0, event_date=None, cost=Decimal("0")):
        self._usage_id = usage_id
        self._user_id = user_id
        self._model_id = model_id
        self._prompt_id = prompt_id
        self._budget_id = budget_id
        self._tokens = tokens
        self._event_date = event_date
        self._cost = cost

    @property
    def usage_id(self):
        return self._usage_id

    @usage_id.setter
    def usage_id(self, value):
        self._usage_id = value

    @property
    def user_id(self):
        return self._user_id

    @user_id.setter
    def user_id(self, value):
        self._user_id = value

    @property
    def model_id(self):
        return self._model_id

    @model_id.setter
    def model_id(self, value):
        self._model_id = value

    @property
    def prompt_id(self):
        return self._prompt_id

    @prompt_id.setter
    def prompt_id(self, value):
        self._prompt_id = value

    @property
    def budget_id(self):
        return self._budget_id

    @budget_id.setter
    def budget_id(self, value):
        self._budget_id = value

    @property
    def tokens(self):
        return self._tokens

    @tokens.setter
    def tokens(self, value):
        self._tokens = value

    @property
    def event_date(self):
        return self._event_date

    @event_date.setter
    def event_date(self, value):
        self._event_date = value

    @property
    def cost(self):
        return self._cost

    @cost.setter
    def cost(self, value):
        self._cost = value
