# my_second_agent

Two small scripts demonstrate an automated three-round coding/review conversation using an external OpenAI-compatible model. They are not offline tools and are not a security sandbox.

## What this clean copy contains

- `run_review.py`: calls the OpenAI chat completions API three times in sequence (Coder draft, Critic review, Coder final revision), prints the conversation, and writes `workspace/result.md`.
- `auto_review.py`: uses AutoGen `AssistantAgent` and `UserProxyAgent` roles, with `human_input_mode="NEVER"`, at most three automatic replies, and code execution configured for `workspace` with `use_docker=False`.
- `LICENSE`: Apache License 2.0.
- `.gitignore`: ignores `.env`, credentials, keys, logs, databases, and `workspace/`.

There is no `requirements.txt`, lock file, test directory, or pinned dependency version.

## Installation

The existing README specifies Python 3.10 or later. Create a virtual environment and install the packages named by the existing documentation:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install python-dotenv openai pyautogen
```

On Windows, activate the environment with `.venv\Scripts\activate` instead. The distribution name `pyautogen` and import name `autogen` are different; verify that your installed AutoGen version supports the APIs used by `auto_review.py`.

## Configuration

Both scripts call `load_dotenv()` and require `OPENAI_API_KEY` at startup. Set it in the environment or in a local `.env` file, for example with a placeholder such as `OPENAI_API_KEY=your-key-here`; never commit the real value.

The scripts use the hard-coded model `gpt-4o-mini` and temperature `0.2`. They require network access and authorization for external API calls. No API key is included in this repository.

## Run

Run either script from the repository root:

```sh
python run_review.py
```

or:

```sh
python auto_review.py
```

Both scripts execute at import/startup; there is no separate safe “import only” mode. `run_review.py` directly creates `workspace/result.md` after the three API calls. `auto_review.py` delegates the conversation and file operations to AutoGen; its controller is configured to use `workspace` and not Docker, so inspect all generated files and command output before using them.

## Tests and verification

There are no automated tests in this clean copy. `python3 -m unittest discover -v` finds 0 tests and exits with status 5; this is not a passing test suite. The scripts were not run because they require an API key, network access, and external API authorization.

Before using generated output, review it manually and run any appropriate checks in a separate trusted environment. Do not treat a model-generated review as proof that code is correct or safe.

## Common errors

- `ValueError: 錯誤：找不到 OPENAI_API_KEY...`: set the environment variable or local `.env` before starting either script.
- `ModuleNotFoundError` for `dotenv`, `openai`, or `autogen`: install the documented packages in the active environment and verify AutoGen compatibility.
- API authentication, rate-limit, timeout, or network errors: check the external provider's response and your authorization; no result is fabricated by this repository.
- Generated files or commands in `workspace/`: inspect them first. `use_docker=False` means the AutoGen configuration is not a container isolation boundary.

## License and third-party notices

The project license is **Apache License 2.0**; see `LICENSE`.

`python-dotenv`, `openai`, and `pyautogen`/AutoGen are third-party packages with their own licenses and notices. They are commonly distributed under BSD-3-Clause (python-dotenv) and Apache License 2.0 (OpenAI and AutoGen); verify the exact license files in the installed distributions. The OpenAI service has its own API terms, usage limits, and data-handling conditions. No API key, generated code, or external service content is licensed by this README.

## Limitations and safety

This is an experimental automation demo. It has no automated tests, dependency lock, persistent application state, human approval step, or OS/container isolation. External API calls can incur costs and send prompts to a third party. Use only non-sensitive tasks, keep credentials and generated data out of source control, and do not expose the scripts as a public service.
