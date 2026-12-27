# GitHub user

Public profile data for a GitHub user.

Source: [api.github.com](https://docs.github.com/en/rest/users/users) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 github.py <USERNAME>
python3 github.py <USERNAME> --json
```

Unauthenticated GitHub API is rate-limited to 60 requests/hour per IP.

## Library

```python
from github import get_user

data = get_user("<USERNAME>")
```

## Output shape

```json
{
  "login": "<USER>",
  "name": "<DISPLAY_NAME>",
  "public_repos": 0,
  "followers": 0
}
```
