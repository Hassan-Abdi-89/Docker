# Docker
Building docker files and containers

A Beginner-Friendly DevOps Project (with Real Debugging Lessons)

This project is a containerized Flask web application backed by Redis for state management and fronted by NGINX for reverse proxy and load balancing.

It was built as part of my DevOps learning journey, focusing not just on “making it work” but understanding how containers communicate, fail, and get debugged in real life.

## 📌 What This Project Does

Displays a welcome webpage (/)

Tracks visit count using Redis (/count)

Uses Docker to containerize services

Uses Docker Compose to orchestrate multiple containers

Uses Redis with persistent storage

Uses NGINX as a reverse proxy (and load balancer-ready)

Uses environment variables for configuration


## 🛠 Tech Stack

Python (Flask)

Redis

Docker

Docker Compose

NGINX

HTML + CSS (Orange/Black DevOps theme)

```
myapp/
├── app.py
├── Dockerfile
├── docker-compose.yml
├── nginx.conf
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── README.md
```
⚠️ Important Flask convention:
Take note of the file structure or you may incur erros during deployment

After cloning the repo use the following commmands to run the container:
```
docker compose up --build

```
Docker will:

Build the Flask image

Pull Redis

Start NGINX

Create a Docker network

Create a persistent Redis volume
## Other Docker Commands 

```
docker run -p 5000:5000 myapp-web

```

Runs the Flask container and exposes port 5000 to the host for testing.

```
docker compose up
```
Starts Flask, Redis, and NGINX containers together using docker-compose.yml.

```
docker compose up --build
```
Forces Docker to rebuild images before starting containers.

```
docker compose up -d
```
Starts all services in detached mode.

```
docker compose logs
```
Displays logs from all running containers.

```
docker compose down
```
Stops all running containers and removes them.

```
docker ps
```
Lists all currently running containers.

You can check out this cheat sheet to guide you when building Docker images and Containers.
![](2026-02-02-15-34-21.png)

You can access the project by running :
👉 http://localhost:5000

👉 http://localhost:5000/count

Flask running smoothly 
![](2026-02-01-19-56-47.png)


Visit count as shown below
![](2026-02-01-19-54-44.png)



## 🧠 Debugging & Errors We Faced
Error 1: redis-server is not recognized

Cause:
Tried running Redis locally on Windows.

Lesson Learned:
In Dockerized systems, services run in containers, not on the host.

Fix:
Used the official Redis Docker image

Error 2: Flask 500 Internal Server Error

Cause:
Flask couldn’t find index.html.

Fix:
Renamed template → templates.

Error 3: NGINX 502 Bad Gateway

Cause:
NGINX was proxying to a Flask container that wasn’t reachable due to:

Wrong port

Flask not binding to 0.0.0.0

Fix:
Ensured Flask ran with:

```
app.run(host="0.0.0.0", port=5000)
```
Error 4: Redis connection failing inside Docker

Cause:
Used localhost as Redis host.

Lesson Learned:
Inside Docker, services talk via service names, not localhost.

Fix:
```
host="redis"
```

final touches
 ![](2026-02-02-00-48-52.png)

![](2026-02-02-00-50-27.png)

![](2026-02-02-00-51-00.png)