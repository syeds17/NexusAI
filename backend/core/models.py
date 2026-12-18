
from dataclasses import dataclass
from datetime import datetime


@dataclass
class ModelMetadata:
    """Stores metadata about an AI model."""

    name: str
    accuracy: float
    framework: str
    algorithm: str
    version: str = "1.0.0"
    status: str = "active"


@dataclass
class PredictionResult:
    """Stores the result of an AI model prediction."""

    model_name: str
    input_data: str
    prediction: str
    confidence: float
    timestamp: datetime


if __name__ == "__main__":

    # Create model metadata
    random_forest = ModelMetadata(
        name="Random Forest",
        accuracy=95.5,
        version="1.0.0",
        algorithm="Classification",
        framework="Random Forest",
        status="active",
    )
    
    xgboost = ModelMetadata(
        name="XGBoost",
        accuracy=96.1,
        version="1.0.0",
        algorithm="Classification",
        framework="XGBoost",
        status="active",
    )
    
    linear_regression = ModelMetadata(
        name="Linear Regression",
        accuracy=91.0,
        algorithm="Regression",
        framework="Scikit-learn",
    )

    print("--- MODEL METADATA ---")
    print(random_forest)
    print(xgboost)
    print(linear_regression)

    # Create prediction result
    result1 = PredictionResult(
        model_name="Random Forest",
        input_data="Customer transaction",
        prediction="High Risk",
        confidence=0.95,
        timestamp=datetime.now(),
    )
    
    result2 = PredictionResult(
        model_name="XGBoost",
        input_data="Customer transaction",
        prediction="High Risk",
        confidence=0.95,
        timestamp=datetime.now(),
    )

    print("\n--- PREDICTION RESULT ---")
    print(result1)
    print(result2)

    # Access individual fields
    print("\nModel name:", linear_regression.name)
    print("Model accuracy:", linear_regression.accuracy)

    # Compare two dataclass objects
    another_model1 = ModelMetadata(
        name="Random Forest",
        accuracy=95.5,
        version="1.0.0",
        algorithm="Classification",
        framework="Random Forest",
        status="active",
    )
    
    another_model2 = ModelMetadata(
        name="Linear Regression",
        accuracy=91.0,
        version="1.0.0",
        algorithm="Regression",
        framework="Scikit-learn",
        status="active",
    )

    print("\nAre both metadata objects equal?", random_forest == another_model1)
    print("\nAre both metadata objects equal?", random_forest == another_model2)
