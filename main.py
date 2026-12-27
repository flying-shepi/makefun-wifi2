MESSAGE = "The last 1% went to the doorbell camera, which needed to see you carry in the package it already saw."

assert len(MESSAGE) <= 180, "Message exceeds 180 characters"
assert "\n" not in MESSAGE, "Message contains newline"

print(MESSAGE)

import os
out_dir = os.getenv('MAKEFUN_OUTPUT_DIR')
if out_dir:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(MESSAGE)
