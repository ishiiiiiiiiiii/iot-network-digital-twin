import streamlit as st
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# LOADING TRAINED MODEL
model = joblib.load("latency_model.pkl")

st.title("IoT Network Digital Twin")
st.write("Predict network latency based on system conditions")


# USER INPUT CONTROLS
st.header("Manual Network Configuration")

device_id = st.slider("Device ID", 0, 4, 1)
queue_length = st.slider("Queue Length", 0, 400, 50)
processing_time = st.slider("Processing Time", 1, 3, 2)


# DEFAULT VALUES (MANUAL INPUT)
sim_device = device_id
sim_queue = queue_length
sim_process = processing_time


# SIMULATED NETWORK TRAFFIC
st.header("Network Traffic Simulation")

if st.button("Simulate Network Traffic"):

    sim_device = np.random.randint(0,5)
    sim_queue = np.random.randint(0,400)
    sim_process = np.random.randint(1,4)

    st.subheader("Simulated Conditions")

    st.write("Device ID:", sim_device)
    st.write("Queue Length:", sim_queue)
    st.write("Processing Time:", sim_process)


# REAL-TIME NETWORK SIMULATION
st.header("Real-Time Simulation")

run_simulation = st.checkbox("Run Continuous Simulation")

if run_simulation:
    
    sim_device = np.random.randint(0,5)
    sim_queue = np.random.randint(0,400)
    sim_process = np.random.randint(1,4)

    st.write("Live Device ID:", sim_device)
    st.write("Live Queue Length:", sim_queue)
    st.write("Live Processing Time:", sim_process)


# PREPARING INPUT DATA FOR MODEL
input_data = pd.DataFrame(
    [[sim_device, sim_queue, sim_process]],
    columns=["device_id", "queue_length", "processing_time"]
)


# LATENCY PREDICTION
st.header("Predicted Network Performance")

prediction = model.predict(input_data)[0]

st.subheader("Network Health Indicator")

health = min(prediction / 200, 1.0)
st.progress(health)
st.metric("Predicted Latency", round(prediction,2))


if prediction < 50:
    st.success("Network Status: Healthy")

elif prediction < 120:
    st.warning("Network Status: Moderate Congestion")

else:
    st.error("Network Status: High Congestion")


# LATENCY VS QUEUE LENGTH ANALYSIS
st.header("Latency vs Queue Length Prediction")

queue_values = np.arange(0, 400, 10)
latencies = []


for q in queue_values:

    input_data = pd.DataFrame(
        [[sim_device, q, sim_process]],
        columns=["device_id","queue_length","processing_time"]
    )

    pred = model.predict(input_data)[0]

    latencies.append(pred)


# CURRENT NETWORK STATE
st.header("Current Network State")

state_df = pd.DataFrame({
    "Metric": ["Device ID", "Queue Length", "Processing Time", "Predicted Latency"],
    "Value": [sim_device, sim_queue, sim_process, round(prediction,2)]
})

st.table(state_df)


# VISUALISATION
fig, ax = plt.subplots()

# Prediction curve
ax.plot(queue_values, latencies, label="Predicted Latency Curve")

# Current system state
ax.scatter(sim_queue, prediction, s=120)

ax.set_xlabel("Queue Length")
ax.set_ylabel("Predicted Latency")
ax.set_title("Digital Twin Latency Prediction")

ax.grid(True)
ax.legend()

st.pyplot(fig)