import importlib


def check_packages() -> None:
    print("REAGENT STATUS: Loading reagents...\n")
    packages = {
        "numpy": "Numeric computation ready",
        "pandas": "Data manipulation ready",
    }
    print("Checking dependencies:\n")
    all_presents = True
    for package, description in packages.items():
        try:
            module = importlib.import_module(package)
            print(f"[OK] {package} ({module.__version__}) - {description}\n")
        except ImportError:
            all_presents = False
            print(f"Missing {package}")
            print(f"Install with pip: pip install {package}")
            print("Install with Poetry (from ex0/): poetry install\n")

    print("pip vs Poetry:")
    print(
        " requirements.txt declares what to install; "
        "pip resolves it at install time."
    )
    print(
        " pyproject.toml declares the same constraints,"
        " and Poetry pins the resolved"
        " versions in poetry.lock so every install is identical.\n"
    )
    if all_presents:
        print("All reagents present and accounted for.")


check_packages()
