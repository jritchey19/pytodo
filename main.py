import argparse
import logging
import sys

from modules import todo
from pathlib import Path

logger = logging.getLogger(__name__)

ROOT_DIR = Path(".")
TODO_DIR = ROOT_DIR / 'data'
TODO_CSV = TODO_DIR / 'todo.csv'

if not TODO_DIR.exists():
    TODO_DIR.mkdir(mode=0o755)

def main():
    parser = argparse.ArgumentParser(
        prog="pytodo",
        description="A cli todo app."
    )
    
    parser.add_argument(
        "-a",
        "--add",
        action="store_true",
        help="Add an entry to the todo list."
    )
    parser.add_argument(
        "-e",
        "--edit",
        action="store_true",
        help="Edit an entry in the todo list."
    )
    parser.add_argument(
        "-d",
        "--delete",
        action="store_true",
        help="Delete an entry in the todo list."
    )
    parser.add_argument(
        "-f",
        "--find",
        action="store_true",
        help="Find a given entry."
    )
    parser.add_argument(
        "-i",
        "--icon",
        default="\U0001f4D3",
        type=str,
        help="Emoji to use for todo entry. (Defaults to \U0001f4D3)"
    )
    parser.add_argument(
        "-l",
        "--list",
        action="store_true",
        help="List entries in the todo list."
    )
    parser.add_argument(
        "--logLevel",
        default="INFO", 
        help="Sets the logLevel of the app. Values include: INFO, WARNING, DEBUG, ERROR, CRITICAL"
    )
    parser.add_argument(
        "-n",
        "--name",
        type=str,
        help="Given name string of entry."
    )
    parser.add_argument(
        "-r",
        "--record",
        type=str,
        help="todo entry text."
    )
    parser.add_argument(
        "-s",
        "--show",
        action="store_true",
        help="Shows a todo entry."
    )

    args = parser.parse_args()

    match (args.logLevel):
        case "INFO":
            loglevel = logging.INFO
        case "WARNING":
            loglevel = logging.WARNING
        case "DEBUG":
            loglevel = logging.DEBUG
        case "ERROR":
            loglevel = logging.ERROR
        case "CRITICAL":
            loglevel = logging.CRITICAL
        case _:
            print("::ERROR, Unknown logLevel::")
            parser.print_help()
            sys.exit(1)

    logging.basicConfig(
        filename="pytodo.log",
        level=loglevel,
        format="{asctime} [{levelname}] -> {message}",
        style="{",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    logging.info(f"starting pytodo: loglevel->{loglevel}")
    if args.add:
        if args.icon and args.name and args.record:
            logging.info(f"appending to {TODO_CSV}")
            logging.debug(f"values given:\npath: {TODO_CSV}\nicon: {args.icon}\nname: {args.name}\nrecord: {args.record}")
            todo.append_entry(TODO_CSV, todo.Entry(args.icon, args.name, args.record))



if __name__ == "__main__":
    main()
