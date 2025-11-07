import os
import json

def load_regulations():
    regs = []
    for root, _, files in os.walk("data/regulations"):
        for f in files:
            if f.endswith(".json"):  # предполагаем JSON-формат
                with open(os.path.join(root, f)) as fp:
                    regs.extend(json.load(fp))
    return regs
