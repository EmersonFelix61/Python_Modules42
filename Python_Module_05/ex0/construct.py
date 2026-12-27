#!/usr/bin/env python3

import os
import site
import sys


def test_environment() -> None:
    if sys.prefix != sys.base_prefix:
        print("LABORATORY STATUS: The laboratory is sealed\n")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        print(f"Environment path: {sys.prefix}\n")
        print("SUCCESS: You are working in the isolated environment!")
        print("Safe to install reagents without affecting global system\n")
        print(f"Reagent installation path:\n{site.getsitepackages()[0]}")
    else:
        print("LABORATORY STATUS: You are working in the open\n")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected\n")
        print("WARNING: You are in the global environment!")
        print("To seal the laboratory, run:")
        print("python3 -m venv lab_venv")
        print("source lab_venv/bin/activate # On Linux")
        print("lab_venv\\Scripts\\activate # On Windows\n")
        print("Then run this program again.")

    print("\nGlobal reagent installation paths:")
    for path in site.getsitepackages([sys.base_prefix]):
        print(path)


test_environment()
