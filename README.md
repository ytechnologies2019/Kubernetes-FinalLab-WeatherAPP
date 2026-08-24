🌤️ Kubernetes Final Lab — Weather App
How to Run

Clone the repository

git clone https://github.com/ytechnologies2019/Kubernetes-FinalLab-WeatherAPP.git


Pull the Python image

Image Name : python:latest


Run the Python container with Sleep Infinity


Copy the application into the container

Kubernetes-FinalLab-WeatherAPP


Login to the container


Enter the application directory

cd /Kubernetes-FinalLab-WeatherAPP


Install Flask and Requests

pip install flask requests


Run the Flask application

flask run --host=0.0.0.0


Open the application

Open your browser:

http://IP:5000 

Notes
No Dockerfile is required.
No API key or token is required.
The application uses the public Open-Meteo API.
The container is kept running with sleep infinity.
