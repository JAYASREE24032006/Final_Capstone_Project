class Department:
    def __init__(self, department_id=None, name=""):
        self._department_id = department_id
        self._name = name

    @property
    def department_id(self):
        return self._department_id

    @department_id.setter
    def department_id(self, value):
        self._department_id = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value
