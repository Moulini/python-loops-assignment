# Name: [Moulini Selvaraj]
# Roll Number: [****]
# Assignment: Python Loops & Automation - Subjective Question

def max_and_min(temperatures):
    high_temp=temperatures[0]
    low_temp=temperatures[0]

    for temp in temperatures[1:]:
        if temp > high_temp:
            high_temp=temp
        if temp < low_temp:
            low_temp=temp
            print(f"highest temperature is {high_temp}")
            print(f"lowest temperature is {low_temp}")

def hot_days(temperatures):
    hot_days_count=0
    for temp in temperatures:
        if temp<=30:
            continue
        hot_days_count=hot_days_count+1
    print(f"Hot days (>30C):{hot_days_count}")

def alerts(temperatures):
    hot_days = 0
    days = 0
    for temp in temperatures:
        days = days + 1
        if temp >= 40:
            print(f"Alert!Extreme temperature {temp}C detected on day {days}")
            break
        if temp >= 30:
            hot_days = hot_days + 1
    print(f"hot days before alert: {hot_days}")

if __name__ == "__main__":

    print("===== Task 1: Find Maximum and Minimum =====")
    temperatures = [28, 32, 35, 29, 31, 27, 30]
    max_and_min(temperatures)


    print("\n===== Task 2: Count Hot Days =====")
    temperatures = [28, 32, 35, 29, 31, 27, 30]
    hot_days(temperatures)


    print("\n===== Task 3: Alert System =====")
    temperatures = [28, 32, 35, 40, 31, 33, 30]
    alerts(temperatures)