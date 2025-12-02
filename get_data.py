import requests
import json
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os

# Calculate dates

today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)

start_date = week_ago.strftime('%Y-%m-%d')
end_date = today.strftime('%Y-%m-%d')

# Get Paris weather data for the last week
url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
response = requests.get(url)
data = response.json()
print(data)
print(start_date, end_date)

print(json.dumps(data, indent=4))

####### 

# Extract daily data
daily_data = data['daily']

# Create DaraFrame

df = pd.DataFrame({
    'date': daily_data['time'],
    'max': daily_data['temperature_2m_max'],
    'min': daily_data['temperature_2m_min']
})

df['date'] = pd.to_datetime(df['date'])
print(df)

##########




# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['max'], marker='o', label='Max Temp')
plt.plot(df['date'], df['min'], marker='o', label='Min Temp')

# Add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Paris Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig('weather_chart.png')
plt.show()


##########


# Create data folder if it doesn't exist
 