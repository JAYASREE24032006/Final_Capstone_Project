class User:
    def __init__(self, user_id=None, name="", email="", department_id=None, role="Employee"):
        self._user_id = user_id
        self._name = name
        self._email = email
        self._department_id = department_id
        self._role = role

    @property
    def user_id(self):
        return self._user_id

    @user_id.setter
    def user_id(self, value):
        self._user_id = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value

    @property
    def department_id(self):
        return self._department_id

    @department_id.setter
    def department_id(self, value):
        self._department_id = value

    @property
    def role(self):
        return self._role

    @role.setter
    def role(self, value):
        self._role = value
