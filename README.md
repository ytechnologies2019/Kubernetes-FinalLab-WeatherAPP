🌤️ Kubernetes Final Lab — Weather App
How to Run
1. Clone the Repository
git clone https://github.com/ytechnologies2019/Kubernetes-FinalLab-WeatherAPP.git

2. Pull the Python Image

Image Name:

python:latest

docker pull python:latest

3. Run the Python Container with Sleep Infinity
docker run -d --name weather-app -p 5000:5000 python:latest sleep infinity

4. Copy the Application into the Container

Application Directory:

Kubernetes-FinalLab-WeatherAPP

docker cp Kubernetes-FinalLab-WeatherAPP weather-app:/Kubernetes-FinalLab-WeatherAPP

5. Login to the Container
docker exec -it weather-app bash

6. Enter the Application Directory
cd /Kubernetes-FinalLab-WeatherAPP

7. Install Flask and Requests
pip install flask requests

8. Run the Flask Application
flask run --host=0.0.0.0

9. Open the Application

Open your browser:

http://IP:5000


Replace IP with the IP address of the machine running the Docker container.

Notes
No Dockerfile is required.
No API key or token is required.
The application uses the public Open-Meteo API.
The container is kept running with sleep infinity.
