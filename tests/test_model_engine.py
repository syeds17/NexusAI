
import pytest

from backend.core.ai_model import (
    ClassificationModel,
    RegressionModel,
)
from backend.core.model_engine import AIModelEngine


def test_add_classification_model():
    engine = AIModelEngine()
    model = ClassificationModel("Random Forest", 95.5, 3)

    engine.add_model(model)

    assert len(engine.models) == 1
    assert engine.models[0] is model


def test_add_regression_model():
    engine = AIModelEngine()
    model = RegressionModel("Linear Regression", 91.0)

    engine.add_model(model)

    assert len(engine.models) == 1
    assert engine.models[0] is model


def test_add_multiple_models():
    engine = AIModelEngine()

    engine.add_model(
        ClassificationModel("Random Forest", 95.5, 3)
    )
    engine.add_model(
        RegressionModel("Linear Regression", 91.0)
    )

    assert len(engine.models) == 2


def test_reject_invalid_model():
    engine = AIModelEngine()

    with pytest.raises(TypeError):
        engine.add_model("XGBoost")


def test_engine_predictions(capsys):
    engine = AIModelEngine()

    engine.add_model(
        ClassificationModel("Random Forest", 95.5, 3)
    )
    engine.add_model(
        RegressionModel("Linear Regression", 91.0)
    )

    engine.run_predictions("Customer dataset")

    output = capsys.readouterr().out

    assert "Random Forest classified" in output
    assert "Linear Regression predicted" in output
