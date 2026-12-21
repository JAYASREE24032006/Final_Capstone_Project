class GenGuardError(Exception):
    pass


class RecordNotFoundError(GenGuardError):
    pass


class InvalidInputError(GenGuardError):
    pass


class ModelNotApprovedError(GenGuardError):
    pass


class PromptNotApprovedError(GenGuardError):
    pass


class BudgetExceededError(GenGuardError):
    pass


class ResolutionRequiredError(GenGuardError):
    pass


class InvalidStatusError(GenGuardError):
    pass


class ActivityLogError(GenGuardError):
    pass
