
from abc import ABC, abstractmethod


class AIModel(ABC):
    """Abstract base class for NexusAI models."""

    platform = "NexusAI"

    def __init__(self, model_name: str, accuracy: float):
        self.model_name = model_name
        self._accuracy = 0.0
        self.accuracy = accuracy

    @property
    def accuracy(self) -> float:
        return self._accuracy

    @accuracy.setter
    def accuracy(self, value: float) -> None:
        if not 0 <= value <= 100:
            raise ValueError(
                "Accuracy must be between 0 and 100."
            )
        self._accuracy = value

    def display_info(self) -> None:
        print(f"Platform: {self.platform}")
        print(f"Model: {self.model_name}")
        print(f"Accuracy: {self.accuracy}%")

    @abstractmethod
    def predict(self, input_data: str) -> str:
        """Every child model must implement prediction."""
        pass


class ClassificationModel(AIModel):
    """Classification model."""

    def __init__(
        self,
        model_name: str,
        accuracy: float,
        num_classes: int,
    ):
        super().__init__(model_name, accuracy)
        self.num_classes = num_classes

    def predict(self, input_data: str) -> str:
        return (
            f"{self.model_name} classified "
            f"{input_data} into {self.num_classes} classes."
        )


class RegressionModel(AIModel):
    """Regression model."""

    def predict(self, input_data: str) -> str:
        return (
            f"{self.model_name} predicted a numerical "
            f"value for {input_data}."
        )


def run_predictions(models: list[AIModel], input_data: str) -> None:
    """Run predictions across different model types."""

    for model in models:
        print(model.predict(input_data))


if __name__ == "__main__":

    classifier = ClassificationModel(
        "Random Forest", 95.5, 3
    )

    regressor = RegressionModel(
        "Linear Regression", 91.0
    )

    print("--- CLASSIFICATION MODEL ---")
    classifier.display_info()

    print("\n--- REGRESSION MODEL ---")
    regressor.display_info()

    print("\n--- POLYMORPHISM ---")
    models = [classifier, regressor]
    run_predictions(models, "Customer dataset")

    print("\n--- ENCAPSULATION ---")
    try:
        classifier.accuracy = -10
    except ValueError as error:
        print("Validation error:", error)

    print("\n--- ABSTRACTION ---")
    try:
        generic_model = AIModel("Generic Model", 90)
    except TypeError as error:
        print("Abstract class error:", error)
