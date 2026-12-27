from typing import Any, Protocol

from data_processor import (
    LogProcessor,
    NumericProcessor,
    TextProcessor,
)
from data_stream import DataStream as BaseDataStream


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class CSVPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        values = []

        for index, value in data:
            if (
                "," in value
                or '"' in value
                or "\n" in value
                or "\r" in value
                or not value
            ):
                value = '"' + value.replace('"', '""') + '"'
            values.append(value)

        print("CSV Output:")
        print(",".join(values))


class JSONPlugin:
    def escape(self, value: str) -> str:
        result = ""

        for char in value:
            if char == '"' or char == "\\":
                result += "\\" + char
            elif ord(char) < 32:
                result += f"\\u{ord(char):04x}"
            else:
                result += char

        return result

    def process_output(self, data: list[tuple[int, str]]) -> None:
        values = []

        for index, value in data:
            values.append(f'"item_{index}": "{self.escape(value)}"')

        print("JSON Output:")
        print("{" + ", ".join(values) + "}")


class DataStream(BaseDataStream):
    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self.processors:
            data: list[tuple[int, str]] = []

            for _ in range(nb):
                if not proc.items:
                    break
                data.append(proc.output())

            if data:
                plugin.process_output(data)


def main() -> None:
    print("=== Code Nexus - Data Pipeline ===")

    print("\nInitialize Data Stream...\n")
    stream = DataStream()
    stream.print_processors_stats()

    print("\nRegistering Processors")
    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())

    batch: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {"log_level": "WARNING", "log_message":
             "Telnet access! Use ssh instead"},
            {"log_level": "INFO", "log_message": "User wil is connected"},
        ],
        42,
        ["Hi", "five"],
    ]

    print(f"\nSend first batch of data on stream: {batch}\n")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    stream.output_pipeline(3, CSVPlugin())
    stream.print_processors_stats()

    batch = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {"log_level": "ERROR", "log_message": "500 server crash"},
            {"log_level": "NOTICE", "log_message":
             "Certificate expires in 10 days"},
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello",
    ]

    print(f"\nSend another batch of data: {batch}")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nSend 5 processed data from each processor to a JSON plugin:")
    stream.output_pipeline(5, JSONPlugin())
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
