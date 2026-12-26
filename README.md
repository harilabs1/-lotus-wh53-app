# lotus-wh53-app

A small Gradio app that counts even numbers in a comma-separated list.

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

## Example

Input:

```text
4,9,15,2
```

Output:

```json
{
  "code": "TDSH-ADB1D1",
  "count_even": 2
}
```

The Gradio API endpoint is named `calc`.
