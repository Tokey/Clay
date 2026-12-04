"""python -m clayvaluator <command> ...

Commands:
  score PAPER [--md F] [--html F] [--json F] [--model dev|sealed]   score a paper and say what to change
  train --root R [--extra DIRS] [--tag T]                            cross-validate and fit the models
  profiles --root R [--extra DIRS]                                   reference feature statistics
  lexical --root R [--extra DIRS]                                    signature / anti-signature terms
  copyguard --root R                                                 build the 7-gram copy index
"""
import sys


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, rest = sys.argv[1], sys.argv[2:]
    sys.argv = [f"clayvaluator {cmd}"] + rest
    if cmd == "score":
        from .score import main as m
        m(rest)
    elif cmd == "train":
        from .train import main as m
        m(rest)
    elif cmd in ("profiles", "lexical", "copyguard"):
        import runpy
        runpy.run_module(f"clayvaluator.{cmd}", run_name="__main__")
    else:
        print(f"unknown command {cmd}\n{__doc__}")


if __name__ == "__main__":
    main()
