from pathlib import Path
from .dekorator import timer
import csv
import json


@timer
def read_csv(path):
    """CSV dosyasını okur ve liste (dict) döner."""
    with Path(path).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))  # her satırı sözlük olarak döner


@timer
def write_json(path, obj):
    """Nesneyi JSON formatında yazar."""
    with Path(path).open("w", encoding="utf-8") as f:
        json.dump(obj, f, indent=4, ensure_ascii=False)


@timer
def write_text(path, text):
    """Metin verisini .txt dosyasına yazar."""
    Path(path).write_text(text, encoding="utf-8")
