import json
import runpy
import sys

from packaging.version import Version

from klaudeus import __version__


def main() -> None:
    hook_module, _, required_version = sys.argv[1:]
    if Version(__version__) < Version(required_version):
        message = (
            f"klaudeus {__version__} installed, this plugin requires at least {required_version}."
            " Run: uv tool upgrade klaudeus"
        )
        sys.stdout.write(json.dumps({"systemMessage": message}))
        return
    runpy.run_module(hook_module, run_name="__main__")


if __name__ == "__main__":
    main()
