# repopilot-playground

A tiny Python calculator library (`minicalc`) used as a safe sandbox for trying out
RepoPilot agent runs. The code is intentionally small and has a few rough edges, each
tracked as an open issue.

## Usage

```python
from minicalc import add, divide

add(2, 3)      # 5
divide(10, 4)  # 2.5
```

Command line:

```bash
python -m minicalc add 2 3
```

## Development

```bash
pip install -r requirements-dev.txt
pytest
```

## Contributing

Pick an issue, make a small change with a test, and open a pull request.