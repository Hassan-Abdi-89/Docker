from flask import Flask
import redis
import os 

app = Flask(__name__)

FLASK_PORT = int(os.environ.get("FLASK_PORT", 5000))

REDIS_HOST = os.environ.get("REDIS_HOST", "redis")
REDIS_PORT = int(os.environ.get("REDIS_PORT", 6379))


# Connect to Redis container
redis_client = redis.Redis(
    host=REDIS_HOST,      # <-- important: NOT localhost
    port=REDIS_PORT,
    decode_responses=True
)

@app.route("/")
def home():
    return "<h1>Welcome to Flask + Redis 🚀</h1>"

@app.route("/count")
def count():
    visits = redis_client.incr("visits")  # Redis handles counting
    return f"Visit count: {visits}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=FLASK_PORT)

