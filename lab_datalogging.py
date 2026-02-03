import random
import time
import matplotlib.pyplot as plt

temps = []
humidity = []
times = []

try:
    
    with open("data.csv", "w") as f:
        f.write("Time,Temperature,Humidity\n")

    with open("data.txt", "w") as f:
        f.write("Time Temperature Humidity\n")
    for t in range(10):
        temp = 25 + random.uniform(-1, 1)     
        hum = 60 + random.uniform(-5, 5)      

        temps.append(temp)
        humidity.append(hum)
        times.append(t)

        with open("data.csv", "a") as f:
            f.write(f"{t},{temp},{hum}\n")

        with open("data.txt", "a") as f:
            f.write(f"{t} {temp} {hum}\n")

        time.sleep(0.5)

except IOError:
    print("Error: Unable to access file")
plt.plot(times, temps, label="Temperature (°C)")
plt.plot(times, humidity, label="Humidity (%)")

plt.xlabel("Time (s)")
plt.ylabel("Values")
plt.title("Temperature and Humidity Data Log")
plt.legend()
plt.grid(True)
plt.show()
