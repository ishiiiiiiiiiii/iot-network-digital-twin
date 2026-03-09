# IoT Network Digital Twin

This is a machine learning powered digital twin that simulates IoT network traffic and predicts network latency.

## Inspiration for this project
I wanted to explore how system simulation and machine learning can work together to  model real-world infrastructure. This project combines SimPy-based network simulation with a machine learning model to create a simple digital twin that predicts network latency under varying traffic conditions.The goal is to model system 
conditions and predict latency under different workloads, helping demonstrate how predictive monitoring could assist in managing network performance, since modern IoT systems often experience network congestion due to fluctuating device traffic.

## Features
- IoT network traffic simulation using SimPy
- Machine learning latency prediction
- Interactive Streamlit dashboard
- Congestion detection
- Real-time traffic simulation

## Tech Stack Used
Python  
SimPy  
Scikit-learn  
Streamlit  
Pandas  
Matplotlib

## How to Run
Clone the repository:
git clone https://github.com/YOUR_USERNAME/iot-network-digital-twin.git

Install dependencies:
pip install -r requirements.txt

Run the dashboard:
streamlit run app.py

## Project Architecture
Simulation -> Dataset -> ML Model -> Digital Twin Dashboard



## Example Output
The dashboard predicts network latency based on:
- device ID
- queue length
- processing time
and visualises system behavior.

## Made By
Saumyaa Sharma
