"""exceptions.py - custom exceptions for the OOP system."""


class AcademicError(Exception):
    """Base class for all application errors."""


class InvalidMarksError(AcademicError, ValueError):
    pass


class InvalidAttendanceError(AcademicError, ValueError):
    pass


class RecordNotFoundError(AcademicError, KeyError):
    pass


class DuplicateRecordError(AcademicError, ValueError):
    pass


class StorageError(AcademicError, OSError):
    """Raised when a data file cannot be read or written."""
