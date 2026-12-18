from enum import Enum


class ModelStatus(Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    TRAINING = "training"
    FAILED = "failed"
    DEPLOYED = "deployed"


class TaskType(Enum):
    CLASSIFICATION = "classification"
    REGRESSION = "regression"
    CLUSTERING = "clustering"
    DEEP_LEARNING = "deep_learning"


class PredictionStatus(Enum):
    SUCCESS = "success"
    FAILED = "failed"
    PENDING = "pending"


if __name__ == "__main__":
    print("\nModel status:", ModelStatus.ACTIVE.value)
    print("\nAll Task Types:")
    for task in TaskType:
        print(task.name, "=", task.value)
    print("\nPrediction status:", PredictionStatus.SUCCESS.value)
    print("\nChecking whether ModelStatus.ACTIVE equals ModelStatus.FAILED", ModelStatus.ACTIVE.value==ModelStatus.FAILED.value)
    print("\nPrinting the name and value of PredictionStatus.PENDING",PredictionStatus.PENDING.name, PredictionStatus.PENDING.value)

    print("\nAll model statuses:")

    for status in ModelStatus:
        print(status.name, "=", status.value)