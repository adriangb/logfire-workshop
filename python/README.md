# Setup

Install [uv] and run `uv sync`.
This will create your virtual environment and install all the dependencies.

You'll need to start Postgres.
If you have Docker installed, you can run the following command to start a Postgres container:

```bash
docker run --name postgres -e POSTGRES_PASSWORD=postgres -p 5432:5432 postgres
```

Now you can run the example app with `uv run main.py`.

To send a request to the app, you can use curl:

```bash
curl -X POST http://localhost:8000/greet/adrian
```

[uv]: https://docs.astral.sh/uv/#installation
