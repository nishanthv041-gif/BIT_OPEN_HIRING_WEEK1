"""Display key details about the active Python environment."""

import importlib.metadata
import subprocess
import sys


def run_command(command):
    """Return command output or an error message."""
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except (OSError, subprocess.CalledProcessError) as error:
        return f"Unable to run command: {error}"


print("Python Environment Verification")
print("=" * 35)
print(f"Python version: {sys.version.replace(chr(10), ' ')}")
print(f"Python executable: {sys.executable}")
print(f"Pip version: {run_command([sys.executable, '-m', 'pip', '--version'])}")

print("\nPython execution test:")
number_one = 10
number_two = 5
print(f"{number_one} + {number_two} = {number_one + number_two}")

print("\nInstalled packages:")
packages = sorted(
    importlib.metadata.distributions(),
    key=lambda package: (package.metadata["Name"] or "").lower(),
)
for package in packages:
    name = package.metadata["Name"] or "Unknown"
    print(f"- {name}=={package.version}")
