from abc import ABC, abstractmethod


class IGenAIService(ABC):
    @abstractmethod
    def register_department(self, department):
        pass

    @abstractmethod
    def register_user(self, user):
        pass

    @abstractmethod
    def register_model(self, model):
        pass

    @abstractmethod
    def create_prompt(self, prompt):
        pass

    @abstractmethod
    def update_prompt(self, prompt_id, title, content):
        pass

    @abstractmethod
    def change_prompt_status(self, prompt_id, status):
        pass

    @abstractmethod
    def add_tag(self, tag):
        pass

    @abstractmethod
    def tag_prompt(self, prompt_id, tag_id):
        pass

    @abstractmethod
    def log_usage(self, event):
        pass

    @abstractmethod
    def set_budget(self, budget):
        pass

    @abstractmethod
    def flag_usage(self, violation):
        pass

    @abstractmethod
    def resolve_violation(self, violation_id, reviewer_id, note):
        pass

    @abstractmethod
    def cost_report(self):
        pass

    @abstractmethod
    def prompt_report(self):
        pass

    @abstractmethod
    def violation_report(self):
        pass
