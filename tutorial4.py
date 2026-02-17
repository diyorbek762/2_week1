class Thermostat:
    min_temp = 15.0
    max_temp = 30.0
    device_count = 0
    def __init__(self, location, current_temp): 
        self.location = location
        self.current_temp = current_temp
        self.recordings = []
        Thermostat.device_count += 1
        if current_temp >= self.min_temp and current_temp <= self.max_temp: 
            self.current_temp = current_temp
            print(f'Temp set to {self.current_temp}')
        else:
            self.current_temp = self.min_temp
            print(f'Invalid temp so set to min temp({self.min_temp})')
        self.recordings.append(self.current_temp)
    def set_temperature(self, new_temp):
        if new_temp >= self.min_temp and new_temp <= self.max_temp:    
            self.current_temp = new_temp
            self.recordings.append(new_temp)
            print(f'Temp set to {self.current_temp}')
        else:
            print(f'Invalid temp (not in between {self.min_temp} and {self.max_temp})')
    
    def get_average_temp(self):
        try:
            avg = sum(self.recordings)/len(self.recordings)
            return avg
        except ZeroDivisionError:
            print('No temp in the past')
    def display_status(self):
        print(f'Location: {self.location} | temp: {self.current_temp} | reading count: {len(self.recordings)} | avg: {self.get_average_temp()}')

    def is_comfortable(self):
        return 20 <= self.current_temp <= 25

# --- THE TEST SCENARIO ---

# 1. Create two thermostats
t1 = Thermostat("Living Room", 22.0)
t2 = Thermostat("Garage", 10.0)

# 2. Adjusting the Living Room
t1.set_temperature(26.5)

# 3. Attempting an out-of-range update
t1.set_temperature(35.0)

# 4. Displaying status for both devices
t1.display_status()
t2.display_status()

# 5. Checking comfort status of the Living Room
print(t1.is_comfortable())

# 6. Displaying the total thermostat count
print(Thermostat.device_count)

        




