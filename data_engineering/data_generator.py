from typing import Iterator


def generate_customer_records(
    total_records: int,
) -> Iterator[dict[str, object]]:
    """Generate only even-numbered customer records."""

    for record_id in range(1, total_records + 1):

        if record_id % 2 == 0:
            yield {
                "customer_id": record_id,
                "age": 20 + (record_id % 40),
                "purchase_amount": float(record_id * 10),
            }


if __name__ == "__main__":

    records = generate_customer_records(10)

    print("--- GENERATED CUSTOMER RECORDS ---")

    for record in records:
        print(record)