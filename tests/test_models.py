
from backend.core.models import ModelMetadata
from backend.core.enums import ModelStatus


def test_model_metadata_creation():
    model = ModelMetadata(
        name="Random Forest",
        accuracy=95.5,
        framework="Scikit-learn",
        algorithm="Classification",
    )

    assert model.name == "Random Forest"
    assert model.accuracy == 95.5
    assert model.framework == "Scikit-learn"


def test_model_metadata_default_version():
    model = ModelMetadata(
        name="XGBoost",
        accuracy=96.1,
        framework="XGBoost",
        algorithm="Classification",
    )

    assert model.version == "1.0.0"


def test_model_metadata_default_status():
    model = ModelMetadata(
        name="Random Forest",
        accuracy=95.5,
        framework="Scikit-learn",
        algorithm="Classification",
    )

    assert model.status == ModelStatus.ACTIVE
    assert model.status.value == "active"


def test_model_metadata_equality():
    model1 = ModelMetadata(
        name="Random Forest",
        accuracy=95.5,
        framework="Scikit-learn",
        algorithm="Classification",
    )

    model2 = ModelMetadata(
        name="Random Forest",
        accuracy=95.5,
        framework="Scikit-learn",
        algorithm="Classification",
    )

    assert model1 == model2
