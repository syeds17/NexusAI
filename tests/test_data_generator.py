
from data_engineering.data_generator import (
    generate_customer_records,
)


def test_generate_customer_records():
    records = list(generate_customer_records(10))

    assert len(records) == 5
    assert records[0]["customer_id"] == 2
    assert records[-1]["customer_id"] == 10


def test_generator_returns_iterator():
    records = generate_customer_records(10)

    assert iter(records) is records


def test_generator_produces_only_even_ids():
    records = list(generate_customer_records(10))

    ids = [record["customer_id"] for record in records]

    assert ids == [2, 4, 6, 8, 10]
