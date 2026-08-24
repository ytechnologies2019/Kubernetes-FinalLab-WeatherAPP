🌤️ Kubernetes Final Lab — Weather App

This guide explains how to run the Weather App manually inside a Python Docker container.

No Dockerfile is required.

The process is:

GitHub Repository
       ↓
     git clone
       ↓
Pull Python Docker Image
       ↓
Run Python Container
       ↓
     sleep infinity
       ↓
Copy project into container
       ↓
Login to container
       ↓
cd Kubernetes-FinalLab-WeatherAPP
       ↓
pip install flask requests
       ↓
flask run --host=0.0.0.0

Prerequisites

Install:

Git
Docker

Check Git:

git --version


Check Docker:

docker --version

1. Clone the GitHub Repository

Clone the project:

git clone https://github.com/ytechnologies2019/Kubernetes-FinalLab-WeatherAPP.git


Enter the directory:

cd Kubernetes-FinalLab-WeatherAPP


Check the files:

ls


You should see the project files.

Go back to the parent directory:

cd ..


Your directory should now look similar to:

.
└── Kubernetes-FinalLab-WeatherAPP/
    ├── app.py
    ├── templates/
    ├── static/
    └── ...

2. Pull the Python Container Image

Pull the official Python image:

docker pull python:3.12-slim


Check the image:

docker images


You should see:

REPOSITORY   TAG
python       3.12-slim

3. Run the Python Container

Start a Python container with sleep infinity:

docker run -d \
  --name weather-app \
  -p 5000:5000 \
  python:3.12-slim \
  sleep infinity

Why sleep infinity?

The container needs a process that stays alive.

Without it, the container would start and immediately stop.

python:3.12-slim
       │
       └── sleep infinity
                │
                └── Container stays running


Check the running container:

docker ps


You should see:

CONTAINER ID   IMAGE              COMMAND            STATUS
xxxxxxxxxxxx   python:3.12-slim   "sleep infinity"   Up ...

4. Copy the Project into the Container

Copy the cloned project directory into the container:

docker cp Kubernetes-FinalLab-WeatherAPP weather-app:/Kubernetes-FinalLab-WeatherAPP


The project is now inside the container:

Container
│
├── /Kubernetes-FinalLab-WeatherAPP
│   ├── app.py
│   ├── templates/
│   ├── static/
│   └── ...
│
└── ...


You can verify the copy:

docker exec weather-app ls /


You should see:

Kubernetes-FinalLab-WeatherAPP

5. Login to the Container

Open a shell inside the running container:

docker exec -it weather-app bash


You should now see something similar to:

root@xxxxxxxxxxxx:/#


You are now inside the Python container.

6. Enter the Application Directory

Inside the container:

cd /Kubernetes-FinalLab-WeatherAPP


Check the files:

ls


You should see the application files.

For example:

app.py
templates
static
...

7. Install Flask and Requests

Inside the container:

pip install flask requests


Verify the installation:

pip list


You should see packages including:

Flask
requests

8. Run the Flask Application

Start Flask:

flask run --host=0.0.0.0


You should see something similar to:

* Serving Flask app 'app'
* Running on all addresses (0.0.0.0)
* Running on http://127.0.0.1:5000
* Running on http://172.x.x.x:5000


The important part is:

0.0.0.0


This allows the Flask application to accept connections through the Docker port mapping.

9. Open the Application

Because we started the container with:

-p 5000:5000


you can access the application from your host machine at:

http://localhost:5000


Open this URL in your browser.

10. Test the Weather App

Try searching for a city such as:

Yangon


The application should communicate with the Open-Meteo API and display the weather information.

11. Check the Container

Open another terminal on your host machine:

docker ps


You should see:

CONTAINER ID   IMAGE              COMMAND            STATUS
xxxxxxxxxxxx   python:3.12-slim   "sleep infinity"   Up ...


The container remains running because its main process is:

sleep infinity


The Flask process is running interactively inside the container.

12. Stop Flask

Inside the container, press:

Ctrl+C


This stops Flask.

The container itself will continue running because:

sleep infinity


is still running as the container's main process.

13. Login to the Container Again

If you exit the container shell:

exit


you can enter it again:

docker exec -it weather-app bash


Then:

cd /Kubernetes-FinalLab-WeatherAPP


The Python packages installed earlier remain available in this container.

Run Flask again:

flask run --host=0.0.0.0

14. Stop the Container

From the host machine:

docker stop weather-app


Check:

docker ps -a


The container should show:

Exited

15. Start the Same Container Again

You don't need to create a new container.

Start it:

docker start weather-app


Then enter it:

docker exec -it weather-app bash


Go to the application:

cd /Kubernetes-FinalLab-WeatherAPP


Run Flask:

flask run --host=0.0.0.0


Then open:

http://localhost:5000

16. Complete Command Sequence

If you want the shortest version of the whole procedure:

On the host
git clone https://github.com/ytechnologies2019/Kubernetes-FinalLab-WeatherAPP.git

docker pull python:3.12-slim

docker run -d \
  --name weather-app \
  -p 5000:5000 \
  python:3.12-slim \
  sleep infinity

docker cp Kubernetes-FinalLab-WeatherAPP weather-app:/Kubernetes-FinalLab-WeatherAPP

docker exec -it weather-app bash

Inside the container
cd /Kubernetes-FinalLab-WeatherAPP

pip install flask requests

flask run --host=0.0.0.0

On the host browser
http://localhost:5000

17. Useful Docker Commands

Check running containers:

docker ps


Check all containers:

docker ps -a


Enter the container:

docker exec -it weather-app bash


Stop the container:

docker stop weather-app


Start the container:

docker start weather-app


Remove the container:

docker rm weather-app


View container logs:

docker logs weather-app

Important Note

This method intentionally uses no Dockerfile and does not build a custom Docker image.

Everything is done manually:

docker pull
docker run
docker cp
docker exec
pip install
flask run


This is a good way to understand the individual Docker operations before automating the process with a Dockerfile or Kubernetes manifest.
