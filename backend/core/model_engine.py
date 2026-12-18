
from backend.core.ai_model import (
    AIModel,
    ClassificationModel,
    RegressionModel,
)


class AIModelEngine:
    """Manages multiple AI model objects."""

    def __init__(self):
        self.models: list[AIModel] = []

    def add_model(self, model: AIModel) -> None:
        """Register a model with the engine."""

        if not isinstance(model, AIModel):
            raise TypeError("Only AIModel instances are allowed.")

        self.models.append(model)
        print(f"Registered model: {model.model_name}")

    def display_models(self) -> None:
        """Display all registered models."""

        for model in self.models:
            model.display_info()
            print("-" * 30)

    def run_predictions(self, input_data: str) -> None:
        """Run predictions using all registered models."""

        for model in self.models:
            result = model.predict(input_data)
            print(result)


if __name__ == "__main__":

    # Create model objects
    classifier1 = ClassificationModel(
        "Random Forest", 95.5, 3
    )

    regressor = RegressionModel(
        "Linear Regression", 91.0
    )
    
    classifier2 = ClassificationModel(
            "XGBoost", 96.1, 3
        )

    # Create the engine
    engine = AIModelEngine()

    # Add models to the engine
    engine.add_model(classifier1)
    engine.add_model(regressor)
    engine.add_model(classifier2)

    print("\n--- REGISTERED MODELS ---")
    engine.display_models()

    print("\n--- MODEL PREDICTIONS ---")
    engine.run_predictions("Customer dataset")
