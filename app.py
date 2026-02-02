from flask import Flask
import redis

app = Flask(__name__)

# Connect to Redis container
redis_client = redis.Redis(
    host="redis",      # <-- important: NOT localhost
    port=6379,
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
    app.run(host="0.0.0.0", port=5001)

