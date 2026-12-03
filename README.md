# nonce

Generate cryptographically secure random tokens, UUIDs, and passwords. A nonce is a number used once: API keys, session secrets, salts, and throwaway passwords. Randomness comes from the operating system through Python's secrets module. Pure Python, stdlib only.

Version: 0.1.0

## Install

```bash
pget install nonce
```

## Usage

```bash
nonce                 # 32 hex characters (128 bits)
nonce -n 32           # 64 hex characters (256 bits)
nonce --b64 -n 24     # URL-safe token from 24 bytes
nonce --uuid -c 5     # Five UUIDs
nonce --pass          # A 20 character password
nonce --pass -n 32    # A 32 character password
```

## Options

```
-h, --help        Show help message
-v, --version     Show version information
-n SIZE           Random bytes (hex, b64) or characters (pass)
-c COUNT          How many values to print (default: 1)
--hex             Hexadecimal token (default, 16 bytes)
--b64             URL-safe base64 token (16 bytes)
--uuid            Random version 4 UUID
--pass            Password of letters, digits, symbols (20 chars)
```

## Output

One value per line on stdout, nothing else, so it can be piped or captured in a shell variable. Exit code 0 on success, 1 on bad options.

## Notes

- Uses secrets (os.urandom), never the random module.
- Values are printed, not stored. Nothing is written to disk.
- Born from ttm2k: every handshake starts with fresh randomness.

## Tests

```bash
python -m unittest discover -s test -v
```
