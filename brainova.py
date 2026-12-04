"""Human-friendly terminal entrypoint; the AI session runs in Claude Code or Codex."""
import sys


def main():
    if sys.version_info < (3, 11):
        print('Python 3.11+ gerekli / Python 3.11+ is required.', file=sys.stderr)
        return 1
    from scripts.brainova import cli
    return cli(sys.argv[1:] or ['--help'], default_format='text')


if __name__ == '__main__':
    raise SystemExit(main())
