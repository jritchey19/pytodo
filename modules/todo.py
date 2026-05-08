import logging

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Iterator

logger = logging.getLogger(__name__)

def current_date() -> str:
    return datetime.now().strftime("%Y-%m-%d")

@dataclass
class Entry:
    icon: str
    name: str
    record: str
    date: str = field(default_factory=current_date)

def append_entry(filename: Path, entry: Entry) -> None:

    try:
        with open(filename, "a") as csvfile:
            csvfile.write(f"{entry.icon},{entry.name},{entry.record},{entry.date}")
    except FileNotFoundError:
        logger.error(f"todo csv not found: {filename}")
        print(f"::Todo csv not found: {filename}")

def delete_entry(filename: Path, name:str) -> None:
    todo_entries = list(fetch_entries(filename))
    new_todo_entries = []

    for t_e in todo_entries:
        if not t_e.name == name:
            new_todo_entries.append(t_e)

    write_entries(filename, new_todo_entries)

def edit_entry(filename: Path, name: str, record: str) -> None:
    
    todo_entries = list(fetch_entries(filename))

    for t_e in todo_entries:
        if t_e.name == name:
            t_e.record = record

    write_entries(filename, todo_entries)

def fetch_entries(filename: Path) -> Iterator[Entry]:

    try:
        with open(filename, "r") as csvfile:
            for line in csvfile:
                entry = line.strip().split(",")
                yield Entry(icon=entry[0], name=entry[1], record=entry[2], date=entry[3])
    except FileNotFoundError:
        logger.error(f"todo csv not found: {filename}")
        print(f"::Todo csv not found: {filename}")

def write_entries(filename: Path, todo_entries: list) -> None:
    
    with open(filename, "w") as csvfile:
        for line in todo_entries:
            csvfile.write(f"{line.icon},{line.name},{line.record},{line.date}")
