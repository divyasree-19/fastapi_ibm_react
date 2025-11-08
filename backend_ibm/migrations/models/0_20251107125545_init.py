from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "user" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "username" VARCHAR(255) NOT NULL UNIQUE,
    "api_key" VARCHAR(255) NOT NULL,
    "token" VARCHAR(500)
);
CREATE TABLE IF NOT EXISTS "aerich" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "version" VARCHAR(255) NOT NULL,
    "app" VARCHAR(100) NOT NULL,
    "content" JSON NOT NULL
);"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "eJztlWFr2zAQhv9K8KcWutFkyVr2LQ2MbWwpdOsYlGIUW7GFZcmVzltD8X+fTrYjxUlDUg"
    "ZZoN+c996T7p5IuqcglzHl+u2tpir40HsKBMmp+VjRz3oBKQqnogBkxq2xbB0zDYpEYLQ5"
    "4ZoaKaY6UqwAJoVRRck5ijIyRiYSJ5WCPZQ0BJlQSG0dd/dGZiKmj1S3P4ssnDPK45UyWY"
    "x7Wz2ERWG1zwI+WiPuNgsjyctcOHOxgFSKpZsJQDWhgioCFJcHVWL5WF3TZdtRXamz1CV6"
    "OTGdk5KD1+6ODCIpkJ+pRtsGE9zlzaA/vBhevns/vDQWW8lSuajq9lzvdaIlMP0RVDZOgN"
    "QOi9Fxw3/Nfq/Rm6REbcbn53QgmtK7EFtkB6WYk8eQU5FAiuhGoy3Mfo5vJp/GNyfGdYq9"
    "SHOY6xM+bUKDOoZgHUhSsDCji304ein/BmMrOI7uBh4NSJAZFftgXCa8CGJz0g7GcHR+vg"
    "ND43qWoY1VFT6N88y75CjMSJT9ISoO1yJyIJ/zrofyQd5ViCCJxYNNYgfNoBhTxaJ00whp"
    "IluHCHGe1zFyRGPkN1UaS9rj2nopr6+fN0aK/UZIcbwA+zs9ff0tT1+/fvp8gGZHoPUdXI"
    "X45fv1dDNEL6UD8laYBu9iFsFZjzMN9/8n1i0UsWssOtf6gfvwTr6Nf3W5Tr5eX1kKUkOi"
    "7Cp2gatDj5fqL4Z7BEE="
)
