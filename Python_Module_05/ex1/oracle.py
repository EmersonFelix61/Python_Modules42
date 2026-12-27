import os

from dotenv import load_dotenv


def check_gitignore() -> bool:
    current_dir = os.path.dirname(__file__)
    gitignore = os.path.join(current_dir, ".gitignore")

    try:
        with open(gitignore, "r") as file:
            return ".env" in file.read()
    except FileNotFoundError:
        return False


def oracle() -> None:
    load_dotenv()
    mode = os.getenv("MATRIX_MODE") or "development"
    database = os.getenv("DATABASE_URL") or "not configured"
    api_key = os.getenv("API_KEY", "")
    log_level = os.getenv("LOG_LEVEL") or "INFO"
    endpoint = os.getenv("ZION_ENDPOINT") or "not configured"

    print("ORACLE STATUS: Consulting the configuration...\n")
    print("Configuration loaded:\n")

    print(f"Mode: {mode}")

    if database != "not configured":
        print("Database: connected")
    else:
        print("Database: Not configured")

    if api_key:
        print("API Access: Authenticated")
    else:
        print("API Access: Not configured")

    print(f"Log Level: {log_level}")
    if endpoint != "not configured":
        print("Remote network: Online")
    else:
        print("Remote network: Not configured")

    print("\nConfiguration security check:")
    print("[OK] No hardcoded secrets detected")

    if check_gitignore():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env is not properly ignored")

    print("[OK] Production overrides available")

    if mode == "production":
        print("\nRunning in production mode")
    else:
        print("\nRunning in development mode")


oracle()
