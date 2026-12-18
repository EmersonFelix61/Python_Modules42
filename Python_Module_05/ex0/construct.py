#!/usr/bin/env python3

import sys
import site
import os

def test_environment() -> None:
    if sys.prefix != sys.base_prefix:
        print("LABORATORY STATUS: The laboratory is sealed\n")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        print(f"Environment path: {sys.prefix}\n")
        print("SUCCSESS: You are working in the isolate environment!")
        print("Safe to install reagents without affecting global system\n")
        print(f"Reagent instalation path:\n {site.getsitepackages()[0]}")
    else:
        print("LABORATORY STATUS: You are working in the open\n")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected\n")
        print("WARNING: You are in the global environment!")
        print("To seal the laboratory, run:")
        print("python3 -m venv lab_venv")
        print("source lab_venv/bin/activate # On linux")
        print("lab_env\\Scripts\\activate # On Windows\n")
        print("Then run this program again.")

test_environment()
