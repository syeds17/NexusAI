
import pytest

from backend.core.exceptions import (
    NexusAIException,
    ConfigurationError,
    DataValidationError,
    ModelError,
    DatabaseError,
)


def test_custom_exception_inheritance():
    error = DataValidationError("Invalid input")

    assert isinstance(error, NexusAIException)
    assert isinstance(error, Exception)


def test_configuration_error():
    with pytest.raises(ConfigurationError):
        raise ConfigurationError("Invalid configuration")


def test_data_validation_error():
    with pytest.raises(DataValidationError):
        raise DataValidationError("Missing columns")


def test_model_error():
    with pytest.raises(ModelError):
        raise ModelError("Model loading failed")


def test_database_error():
    with pytest.raises(DatabaseError):
        raise DatabaseError("Database connection failed")


def test_exception_message():
    error = DataValidationError("Invalid CSV")

    assert str(error) == "Invalid CSV"
