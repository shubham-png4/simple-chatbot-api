# Simple Chatbot Template

A minimal Flask chatbot suitable for publishing on GitHub.

## Run

``` bash
pip install -r requirements.txt
python app.py
```

Then POST to `/chat`:

``` json
{"message":"Hello"}
```

Response:

``` json
{"reply":"You said: Hello"}
```

## Suggested repository structure

-   app.py
-   requirements.txt
-   LICENSE
-   README.md
-   .gitignore
