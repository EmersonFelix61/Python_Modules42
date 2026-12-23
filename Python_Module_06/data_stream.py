from typing import Any

from data_processor import (
    DataProcessor,
    LogProcessor,
    NumericProcessor,
    TextProcessor,
)


class DataStream:
    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for item in stream:
            for proc in self.processors:
                if proc.validate(item):
                    try:
                        proc.ingest(item)
                    except ValueError as e:
                        print(f"DataStream error: {e}")
                    break
            else:
                print(f"DataStream error - Can't process: {item}")

    def print_processors_stats(self) -> None:
        print("=== DataStream Statistics ===")

        if not self.processors:
            print("No processor found, no data")

        for proc in self.processors:
            print(
                f"{proc.__class__.__name__}: "
                f"total {proc.total_processed} items processed, "
                f"remaining {len(proc.items)} on processor"
            )


def main() -> None:
    print("=== Code Nexus - Data Stream ===\n")

    stream = DataStream()
    numeric = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()

    batch: list[Any] = [
        "Hello World",
        [3.14, -1, 2.71],
        [
            {"log_level": "WARNING", "log_message": "Use SSH"},
            {"log_level": "INFO", "log_message": "User connected"},
        ],
        42,
        ["Hi", "five"],
    ]
    stream.print_processors_stats()
    print("\n")

    print("Registering NumericProcessor\n")
    stream.register_processor(numeric)
    stream.process_stream(batch)
    print("\n")
    stream.print_processors_stats()

    print("Registering other data processor\n")
    stream.register_processor(text)
    stream.register_processor(log)
    stream.process_stream(batch)
    print("\n")
    stream.print_processors_stats()

    print("Consuming elements from processors\n")
    for _ in range(3):
        numeric.output()

    for _ in range(2):
        text.output()

    log.output()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
