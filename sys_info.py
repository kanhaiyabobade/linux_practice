import os, platform, subprocess

print("User:", os.getenv("USER"))
print("Platform:", platform.platform())
print("Python version:", platform.python_version())

print("\nDisk usage:")
subprocess.run(["df", "-h"])
