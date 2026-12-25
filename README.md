# my_second_agent

## Installation

1. Install Python 3.10 or later.
2. Create and activate a virtual environment.
3. Install the dependencies used by the review scripts:

   ```sh
   python -m pip install python-dotenv openai pyautogen
   ```

4. Set `OPENAI_API_KEY` in your environment or in a local `.env` file.

## Usage

Run either review script from the project directory:

```sh
python run_review.py
```

or:

```sh
python auto_review.py
```

The scripts write generated review output under `workspace/`.
