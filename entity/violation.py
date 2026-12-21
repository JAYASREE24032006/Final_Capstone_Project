class Violation:
    def __init__(self, violation_id=None, usage_id=None, violation_type="", description="", status="Open", reviewer_id=None, resolution_note=None):
        self._violation_id = violation_id
        self._usage_id = usage_id
        self._violation_type = violation_type
        self._description = description
        self._status = status
        self._reviewer_id = reviewer_id
        self._resolution_note = resolution_note

    @property
    def violation_id(self):
        return self._violation_id

    @violation_id.setter
    def violation_id(self, value):
        self._violation_id = value

    @property
    def usage_id(self):
        return self._usage_id

    @usage_id.setter
    def usage_id(self, value):
        self._usage_id = value

    @property
    def violation_type(self):
        return self._violation_type

    @violation_type.setter
    def violation_type(self, value):
        self._violation_type = value

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value

    @property
    def reviewer_id(self):
        return self._reviewer_id

    @reviewer_id.setter
    def reviewer_id(self, value):
        self._reviewer_id = value

    @property
    def resolution_note(self):
        return self._resolution_note

    @resolution_note.setter
    def resolution_note(self, value):
        self._resolution_note = value
