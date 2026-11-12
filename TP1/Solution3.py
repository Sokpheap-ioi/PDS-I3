def celsius_to_fahrenheit (celsious, round_to=1):   
    temperature = celsious * 9/5 + 32
    return temperature

def fahrenheit_to_celsious(farenheit,round=1):
    temperature = (farenheit - 32) * 5/9
    return temperature 

calculated_temperature = celsius_to_fahrenheit(100) 
print ("Result: ", calculated_temperature,"F")
print(f"Result:{calculated_temperature}F")

for i in range(0 , 101, 20):
    print (f"{i} | {celsius_to_fahrenheit (i)}")

