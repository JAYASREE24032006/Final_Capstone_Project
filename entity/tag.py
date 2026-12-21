class Tag:
    def __init__(self, tag_id=None, name=""):
        self._tag_id = tag_id
        self._name = name

    @property
    def tag_id(self):
        return self._tag_id

    @tag_id.setter
    def tag_id(self, value):
        self._tag_id = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value
