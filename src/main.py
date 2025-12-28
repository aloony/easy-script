import httpx as x
from argparse import ArgumentParser
from os import getenv
from pathlib import Path
import pyparsing as pp
from enum import Enum
from contextlib import suppress


def fetch(url: str) -> dict:
    return x.request("get", url).json()


# Constants
PWD: Path = Path(getenv("PWD") or "")


# Tokens
class Tokens:
    # Define URL components
    PROTOCOL = pp.Literal("http://") | pp.Literal("https://")
    DOMAIN = pp.Word(pp.alphas + pp.alphanums + ".")
    PORT = pp.Optional(
        pp.Suppress(":") + pp.Word(pp.alphanums)
    )  # Optionally match a port
    PATH_SEGMENT = pp.Word(pp.alphanums + "._-")
    PATH = pp.Optional(pp.ZeroOrMore("/" + PATH_SEGMENT))
    QUERY = pp.Optional(
        pp.Suppress("?") + pp.Word(pp.alphanums + "&=")
    )  # Match query parameters
    URL = pp.Combine(PROTOCOL + DOMAIN + PORT + PATH + QUERY)

    # Language tokens
    REQUEST = "request" + URL


ACTIONS = {Tokens.REQUEST: fetch}


def log(s: str):
    print(s)


def main():
    # Parsing args
    parser = ArgumentParser()
    parser.add_argument("filename")
    args = parser.parse_args()

    # Reading the file
    with open(args.filename, "r") as file:
        lines = file.readlines()
        for i, line in enumerate(lines, start=1):
            log(f"{i}: {line.strip()}")

            # Fetch url
            with suppress(pp.ParseException):
                tokens = Tokens.REQUEST.parse_string(line)
                url = tokens[1]
                response = ACTIONS[Tokens.REQUEST](url)
                log(f"{Tokens.REQUEST}: {response}")


if __name__ == "__main__":
    main()
