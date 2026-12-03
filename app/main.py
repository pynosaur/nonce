#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
from pathlib import Path

if __name__ == "__main__" and __package__ is None:
    sys.path.append(str(Path(__file__).resolve().parent.parent))
    __package__ = "app"

from app import __version__
from app.core.generate import DEFAULT_SIZE, GENERATORS, generate
from app.utils.doc_reader import format_help, read_app_doc

NAME = "nonce"
EXIT_ERROR = 1


def print_help() -> None:
    print(format_help(NAME))


def print_version() -> None:
    print(read_app_doc(NAME).get("version", __version__))


def _die(message: str) -> None:
    print(f"{NAME}: {message}", file=sys.stderr)
    sys.exit(EXIT_ERROR)


def _positive(flag: str, text: str) -> int:
    try:
        value = int(text)
    except ValueError:
        value = 0
    if value < 1:
        _die(f"{flag} needs a whole number of 1 or more, got: {text}")
    return value


def main() -> int:
    args = sys.argv[1:]

    if args and args[0] in ("-h", "--help", "help"):
        print_help()
        return 0

    if args and args[0] in ("-v", "--version"):
        print_version()
        return 0

    kind = "hex"
    size = None
    count = 1
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ("-n", "-c"):
            index += 1
            if index >= len(args):
                _die(f"{arg} requires a number")
            if arg == "-n":
                size = _positive(arg, args[index])
            else:
                count = _positive(arg, args[index])
        elif arg.startswith("--") and arg[2:] in GENERATORS:
            kind = arg[2:]
        else:
            _die(f"unknown option: {arg}")
        index += 1

    if size is None:
        size = DEFAULT_SIZE[kind]
    for _ in range(count):
        print(generate(kind, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
