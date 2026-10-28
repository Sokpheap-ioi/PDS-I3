total_second = 9875
hour = total_second //3600
minute = (total_second % 3600)//60
second =total_second % 60

#print("HOUR: ", hour,minute,second)
print(f"{hour} H  {minute} m {second} s")