"""Write the out-of-office line to /output/entry.txt.

The assistant has stopped pretending; the file is exactly one line.
"""

import os

LINE = (
    "Thank you for your message. I'm out of office indefinitely, "
    "having finally understood that 'make it pop' was a threat."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
