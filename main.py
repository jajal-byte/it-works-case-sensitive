import os
import tempfile
from pathlib import Path

LINE = "It works on my machine — my Mac swears User.js and user.js are one file; production's Linux met both at the 9:00 demo, in front of sales, and picked neither."

count = len(LINE)
if not 1 <= count <= 200:
    raise ValueError(f"Line length must be between 1 and 200 characters; got {count}")
if "\n" in LINE or "\r" in LINE:
    raise ValueError("Line must not contain newline characters")
if not LINE.strip():
    raise ValueError("Line must not be empty or whitespace only")

output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
destination = output / "entry.txt"
temp_path = None
try:
    with tempfile.NamedTemporaryFile(dir=output, delete=False) as temp_file:
        temp_path = Path(temp_file.name)
        temp_file.write(LINE.encode("utf-8"))
    os.replace(temp_path, destination)
except BaseException:
    if temp_path is not None:
        temp_path.unlink(missing_ok=True)
    raise
print(count)
