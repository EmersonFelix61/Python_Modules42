from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.items: list[str] = []
        self.total_processed: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        index = self.total_processed - len(self.items)
        return index, self.items.pop(0)

    def store(self, items: list[str]) -> None:
        self.items.extend(items)
        self.total_processed += len(items)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if not isinstance(data, list):
            data = [data]
        return all(isinstance(item, (int, float)) for item in data)

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if not isinstance(data, list):
            data = [data]
        self.store([str(item) for item in data])


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if not isinstance(data, list):
            data = [data]
        return all(isinstance(item, str) for item in data)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if not isinstance(data, list):
            data = [data]
        self.store(data)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if not isinstance(data, list):
            data = [data]
        for item in data:
            if not isinstance(item, dict):
                return False
            for key, value in item.items():
                if not isinstance(key, str):
                    return False
                if not isinstance(value, str):
                    return False

        return True

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if not isinstance(data, list):
            data = [data]
        for item in data:
            if "log_level" in item and "log_message" in item:
                self.store([f"{item['log_level']}: {item['log_message']}"])
            else:
                self.store([str(item)])


def main() -> None:
    print("=== Code Nexus - Data Processor ===\n")

    numeric = NumericProcessor()
    print("Testing Numeric Processor...")
    print(f"Trying to validate input '42': {numeric.validate(42)}")
    print("Trying to validate input 'Forty two': ", end="")
    print(numeric.validate("Forty two"))

    try:
        numeric.ingest("foo")
    except ValueError as e:
        print(f"Got exception: {e}")

    numeric.ingest([1, 2, 3, 4, 5])
    print("Extracting 3 values...")
    for _ in range(3):
        index, value = numeric.output()
        print(f"Numeric value {index}: {value}\n")

    text = TextProcessor()
    print("Testing Text Processor...")
    print("Trying to validate input 'Hello': ", end="")
    print(text.validate("Hello"))
    print("Trying to validate input '42': ", end="")
    print(text.validate(42))
    print("Processing data: ['Hello', 'Nexus', 'World']")

    text.ingest(["Hello", "Nexus", "World"])
    print("Extracting 1 value...")
    index, value = text.output()
    print(f"Text value: {index}: {value}\n")

    log = LogProcessor()
    print("Testing Log Processor...")
    logs = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    print("Trying to validate input 'Hello': ", end="")
    print(log.validate("Hello"))
    print(f"Processing data: {logs}: ", end="")
    print(log.validate(logs))

    log.ingest(logs)
    print("Extracting 2 values...")
    for _ in range(2):
        index, value = log.output()
        print(f"Log entry: {index}: {value}")


if __name__ == "__main__":
    main()
