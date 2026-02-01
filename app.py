from flask import Flask # pyright: ignore[reportMissingImports]
import redis


app = Flask(__name__)
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


visits = 0

@app.route("/")
def home ():
    return "some html"


@app.route("/count")
def count():
    visits = redis_client.incr("visits")
    return f"Visit count: {visits}"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

