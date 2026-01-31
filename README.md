# offer

`offer` is a command-line tool to quickly serve a file to a mobile device in the same network.


## Installation

Install it with `uv tool`.

```bash
uv tool install git+https://github.com/slezica/offer
```

Uninstall with `uv tool uninstall offer`, upgrade with `uv tool install --upgrade offer`.


## Usage

Run `offer` with a file path to start a web server and show a QR code and a download link.

```bash
offer path/to/my/file
```
```
Offering path/to/my/file at http://192.168.0.215:8088

▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
█ ▄▄▄▄▄ █▀▀ ██    ▀ ▄▄█  ▀█ ▄▄▄▄▄ █
█ █   █ █▄▀██▀███ ▄█▀▀█▀▄██ █   █ █
█ █▄▄▄█ █ ▄ █  ▀ █▀█▀▀ ▀▄▄█ █▄▄▄█ █
█▄▄▄▄▄▄▄█ █ ▀▄█▄█▄▀ █ ▀ ▀ █▄▄▄▄▄▄▄█
█  ▀ ▀█▄ █▀█  ▄███ ██ ▄█▄▀▀ ▄▄▀  ▀█
█ ▀██▀ ▄▄▄▀▀  ▀▀▀▄█  ▄▀▀▀ ▀ ▄▀ ▄█▄█
█ ▄█▄█▄▄██▀▄ ▄▄ █▀ ▄▀▀ ▀▄ ▄ ▀▀▄██▀█
█▄ ▄▄▀█▄  █▀ █▀▀█  ▀▀█▀▀ ▀▄█▄▀▄█▀██
█▀▀█ ▀▀▄▄▄▀▄▀█▀▄▄█▄ █▄▄▄▀ █▄█▄▄▀▄▄█
█▀▀ ▀▄ ▄▄▀▀ ▀▄▄██  ▄█▀ ▀▀▀▄ ▀  ▄▄▄█
██▀ █▀█▄██▄███ ▀██ █▄▄ ▀█  ▀▄█▀▀█ █
█▄ ▄  █▄▄▄ ▀█▄▀█▀▄▄█ ▄▀▄█▄█ ▀▀███ █
█▄██▄██▄▄ ▄▄██▄▄▄▀ ▄  ▄ █ ▄▄▄ █▀▄ █
█ ▄▄▄▄▄ █▄█▀ ▄▀ ▀█ ▀██ ▀█ █▄█ ▀█ ██
█ █   █ █▀ ▄ █▀▄█▄▄ ▄█▄▀▀ ▄ ▄ ▀▀ ▀█
█ █▄▄▄█ █▀▄▄▀█▄ █▄ ▄█▀ █ ▀▀▀▄ ▄█▄▄█
█▄▄▄▄▄▄▄█▄▄▄▄▄█▄█▄▄██▄▄██▄██▄▄▄█▄██
```

