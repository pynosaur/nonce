#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

"""Random values from the operating system's secure generator."""

import secrets
import string
import uuid
from typing import Callable, Dict

PASSWORD_ALPHABET = string.ascii_letters + string.digits + "!@#$%^&*-_=+"


def token_hex(size: int) -> str:
    """size random bytes as 2 * size hexadecimal characters."""
    return secrets.token_hex(size)


def token_b64(size: int) -> str:
    """size random bytes as URL-safe base64, without padding."""
    return secrets.token_urlsafe(size)


def password(size: int) -> str:
    """size characters drawn from letters, digits and symbols."""
    return "".join(secrets.choice(PASSWORD_ALPHABET) for _ in range(size))


def uuid4(size: int = 0) -> str:
    """A random (version 4) UUID. The size is ignored: UUIDs are fixed."""
    return str(uuid.uuid4())


GENERATORS: Dict[str, Callable[[int], str]] = {
    "hex": token_hex,
    "b64": token_b64,
    "pass": password,
    "uuid": uuid4,
}

DEFAULT_SIZE = {"hex": 16, "b64": 16, "pass": 20, "uuid": 0}


def generate(kind: str, size: int) -> str:
    """Make one random value of the given kind."""
    if kind not in GENERATORS:
        raise ValueError(f"unknown kind '{kind}'")
    if size < 1 and kind != "uuid":
        raise ValueError("size must be 1 or more")
    return GENERATORS[kind](size)
