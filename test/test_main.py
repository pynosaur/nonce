#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.generate import (
    DEFAULT_SIZE,
    GENERATORS,
    PASSWORD_ALPHABET,
    generate,
)

UUID4 = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$"
)


class TestNonce(unittest.TestCase):

    def test_hex_length_and_charset(self):
        token = generate("hex", 16)
        self.assertEqual(len(token), 32)
        self.assertTrue(re.match(r"^[0-9a-f]+$", token))

    def test_b64_is_url_safe(self):
        token = generate("b64", 24)
        self.assertEqual(len(token), 32)
        self.assertTrue(re.match(r"^[A-Za-z0-9_-]+$", token))

    def test_password_length_and_alphabet(self):
        secret = generate("pass", 40)
        self.assertEqual(len(secret), 40)
        self.assertTrue(set(secret) <= set(PASSWORD_ALPHABET))

    def test_uuid_is_version_4(self):
        self.assertTrue(UUID4.match(generate("uuid", 0)))

    def test_values_do_not_repeat(self):
        for kind in GENERATORS:
            size = DEFAULT_SIZE[kind]
            values = {generate(kind, size) for _ in range(50)}
            self.assertEqual(len(values), 50, kind)

    def test_every_kind_has_a_default_size(self):
        self.assertEqual(set(GENERATORS), set(DEFAULT_SIZE))

    def test_unknown_kind(self):
        with self.assertRaises(ValueError):
            generate("dice", 4)

    def test_size_must_be_positive(self):
        for kind in ("hex", "b64", "pass"):
            with self.assertRaises(ValueError):
                generate(kind, 0)


if __name__ == "__main__":
    unittest.main()
