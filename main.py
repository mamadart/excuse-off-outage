# excuse runner for one-line excuse-off, december 2026
# loads the outage excuse, saves it to /output, prints it once
import sys
import os

def load_excuse_outage():
    here_outage = os.path.dirname(os.path.abspath(__file__))
    excuse_path_outage = os.path.join(here_outage, "entry.txt")
    with open(excuse_path_outage, "r", encoding="utf-8") as fh_outage:
        return fh_outage.read().strip()

def save_excuse_outage(excuse_text_outage):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out_outage:
        out_outage.write(excuse_text_outage)
    return len(excuse_text_outage)

if __name__ == "__main__":
    excuse_text_outage = load_excuse_outage()
    save_excuse_outage(excuse_text_outage)
    sys.stdout.write(excuse_text_outage + "\n")
