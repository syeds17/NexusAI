
from backend.core.error_handler import handle_application_error
from backend.core.exceptions import DataValidationError


def test_error_handler_returns_message():
    error = DataValidationError("Invalid CSV file")

    result = handle_application_error(error)

    assert result == "Invalid CSV file"
