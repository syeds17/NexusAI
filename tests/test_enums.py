from backend.core.enums import (
    ModelStatus,
    TaskType,
    PredictionStatus,
)


def test_model_status_values():
    assert ModelStatus.ACTIVE.value == "active"
    assert ModelStatus.DEPLOYED.value == "deployed"


def test_task_type_values():
    assert TaskType.CLASSIFICATION.value == "classification"
    assert TaskType.DEEP_LEARNING.value == "deep_learning"


def test_prediction_status():
    assert PredictionStatus.PENDING.name == "PENDING"
    assert PredictionStatus.PENDING.value == "pending"


def test_enum_comparison():
    assert ModelStatus.ACTIVE != ModelStatus.FAILED