class LibryManagerError(Exception):
    pass


class BookNotFoundError(LibryManagerError):
    pass


class ReaderNotFoundError(LibryManagerError):
    pass


class BookNotAvailableError(LibryManagerError):
    pass


class ReaderBlockedError(LibryManagerError):
    pass


class IssueLimitExceededError(LibryManagerError):
    pass


class DuplicateIssueError(LibryManagerError):
    pass


class IssueNotFoundError(LibryManagerError):
    pass


class AlreadyReturnedError(LibryManagerError):
    pass


class ValidationError(LibryManagerError):
    pass