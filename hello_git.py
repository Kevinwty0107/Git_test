"""TODO: taiyiw - DO NOT SUBMIT without one-line documentation for hello_git.

TODO: taiyiw - DO NOT SUBMIT without a detailed description of hello_git.
"""

from collections.abc import Sequence

from absl import app


def main(argv: Sequence[str]) -> None:
  print("Hello Git!")
  if len(argv) > 1:
    raise app.UsageError("Too many command-line arguments.")


if __name__ == "__main__":
  app.run(main)
