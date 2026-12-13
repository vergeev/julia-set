# Project Overview

- This project uses Python 3.14, as specified in `.python-version`.
- The Julia iteration implementation is in the `julia_set` package.
- The project uses `uv` as its package and dependency manager.

## Testing

- Write tests in arrange-act-assert structure, with each section separated by a blank line.
- Parametrize similar tests.
- Do not use comments in tests.

## Formatting

- Run `uv run ruff check .` to check Python code for lint errors.
- Run `uv run ruff check --fix .` to automatically fix supported lint issues.
- Use `uv run ruff format` to format Python code.

## Type Checking

- Use `uv run pyrefly check` in strict mode for type checking; tests are not a substitute for type checking.

## Git Hooks

- After cloning, enable the repository's pre-commit hook for that clone with `git config --local core.hooksPath .githooks`.

## Commit Messages

- Use the Conventional Commits format: `<type>(<scope>): <description>`, with the scope optional.
- Use a concise, imperative description; capitalize neither the type nor the description's first word.
- Choose a type that describes the change, such as `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, or `chore`.
- Mark breaking changes with `!` after the type or scope and explain them in the commit body or footer.
- Examples: `feat: add orbit caching`, `fix(plots): preserve profiling loop`.

## Protected Files

- Do not modify, rename, delete, or regenerate any file named `study_notes.txt`.