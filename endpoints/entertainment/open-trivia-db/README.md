# Open Trivia DB

Multiple-choice trivia questions.

Source: [opentdb.com](https://opentdb.com/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 opentdb.py --amount 1
python3 opentdb.py --amount 1 --json
```



## Library

```python
from opentdb import get_questions

data = get_questions(amount=1)
```

## Output shape

```json
{
  "response_code": 0,
  "results": [{
    "question": "...",
    "correct_answer": "...",
    "incorrect_answers": ["..."]
  }]
}
```
