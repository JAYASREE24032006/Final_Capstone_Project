class PromptTemplate:
    def __init__(self, prompt_id=None, title="", content="", author_id=None, status="Draft"):
        self._prompt_id = prompt_id
        self._title = title
        self._content = content
        self._author_id = author_id
        self._status = status

    @property
    def prompt_id(self):
        return self._prompt_id

    @prompt_id.setter
    def prompt_id(self, value):
        self._prompt_id = value

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = value

    @property
    def content(self):
        return self._content

    @content.setter
    def content(self, value):
        self._content = value

    @property
    def author_id(self):
        return self._author_id

    @author_id.setter
    def author_id(self, value):
        self._author_id = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value
