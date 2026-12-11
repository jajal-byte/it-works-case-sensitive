from pathlib import Path

LINE = "It works on my machine — my Mac swears User.js and user.js are one file; production's Linux met both at the 9:00 demo, in front of sales, and picked neither."

count = len(LINE)
if not 1 <= count <= 200:
    raise ValueError(f"Line length must be between 1 and 200 characters; got {count}")

output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_bytes(LINE.encode("utf-8"))
print(count)
