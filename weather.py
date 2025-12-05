import requests

API_KEY = "f04cf394fc3c5092294506a52f858f28"

def task_1_daily_diff():
    url1 = f"http://api.openweathermap.org/data/2.5/forecast?zip=94203,us&appid={API_KEY}&units=imperial"
    url2 = f"http://api.openweathermap.org/data/2.5/forecast?zip=94102,us&appid={API_KEY}&units=imperial"
    
    data1 = requests.get(url1).json()
    data2 = requests.get(url2).json()
    
    sum1 = 0
    sum2 = 0
    for i in range(8):
        sum1 += data1["list"][i]["main"]["temp"]
        sum2 += data2["list"][i]["main"]["temp"]
        
    avg1 = sum1 / 8
    avg2 = sum2 / 8
    diff = abs(avg1 - avg2)
    
    print(f"Task 1: {abs(diff)} F difference between {data1['city']['name']} and {data2['city']['name']}")

def task_2_hourly_diff():
    url1 = f"http://api.openweathermap.org/data/2.5/forecast?zip=94203,us&appid={API_KEY}&units=metric"
    url2 = f"http://api.openweathermap.org/data/2.5/forecast?zip=94102,us&appid={API_KEY}&units=metric"
    
    data1 = requests.get(url1).json()
    data2 = requests.get(url2).json()
    
    temp1 = data1["list"][0]["main"]["temp"]
    temp2 = data2["list"][0]["main"]["temp"]
    diff = temp1 - temp2
    
    print(f"Task 2: Difference is {diff} Celsius for the upcoming hour")

def task_3_combined_metrics():
    url1 = f"http://api.openweathermap.org/data/2.5/forecast?zip=94203,us&appid={API_KEY}"
    url2 = f"http://api.openweathermap.org/data/2.5/forecast?zip=94102,us&appid={API_KEY}"
    
    data1 = requests.get(url1).json()
    data2 = requests.get(url2).json()
    
    print("Task 3: Combined Forecast")
    for i in range(len(data1["list"])):
        item1 = data1["list"][i]
        item2 = data2["list"][i]
        time = item1["dt_txt"]
        
        temp_avg = (item1["main"]["temp"] + item2["main"]["temp"]) / 2
        hum_avg = (item1["main"]["humidity"] + item2["main"]["humidity"]) / 2
        cloud_avg = (item1["clouds"]["all"] + item2["clouds"]["all"]) / 2
        
        if "12:00:00" in time:
            print(f"{time} (Day) - Temp: {temp_avg}K, Hum: {hum_avg}%, Cloud: {cloud_avg}%")
        elif "00:00:00" in time:
            print(f"{time} (Night) - Temp: {temp_avg}K")

task_1_daily_diff()
task_2_hourly_diff()
task_3_combined_metrics()