
from backend.core.ai_model import (
    AIModel,
    ClassificationModel,
    RegressionModel,
)


class AIModelEngine:
    """Manages multiple AI model objects."""

    def __init__(self) -> None:
        self.models: list[AIModel] = []

    def add_model(self, model: AIModel) -> None:
        """Register an AI model."""

        if not isinstance(model, AIModel):
            raise TypeError("Only AIModel instances are allowed.")

        self.models.append(model)
        print(f"Registered model: {model.model_name}")

    def get_model_names(self) -> list[str]:
        """Return the names of all registered models."""

        return [model.model_name for model in self.models]

    def display_models(self) -> None:
        """Display information about registered models."""

        for model in self.models:
            model.display_info()
            print("-" * 30)

    def run_predictions(self, input_data: str) -> list[str]:
        """Run predictions and return all results."""

        results: list[str] = []

        for model in self.models:
            result: str = model.predict(input_data)
            results.append(result)
            print(result)

        return results


if __name__ == "__main__":

    classifier = ClassificationModel(
        "Random Forest", 95.5, 3
    )

    regressor = RegressionModel(
        "Linear Regression", 91.0
    )

    engine = AIModelEngine()

    engine.add_model(classifier)
    engine.add_model(regressor)

    print("\n--- MODEL NAMES ---")
    names: list[str] = engine.get_model_names()
    print(names)

    print("\n--- REGISTERED MODELS ---")
    engine.display_models()

    print("\n--- PREDICTIONS ---")
    predictions: list[str] = engine.run_predictions(
        "Customer dataset"
    )

    print("\nTotal predictions:", len(predictions))
