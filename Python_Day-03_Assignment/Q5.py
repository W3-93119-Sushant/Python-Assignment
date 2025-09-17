#  You have sensor readings (some may be faulty):
#    - readings = [12, 15, 11, 120, 14, 16, 13, 200, 12, 15]
#    - Remove the top 2 and bottom 2 values (assume the list is large, and slicing helps).


readings = [12, 15, 11, 120, 14, 16, 13, 200, 12, 15]

# r1,r2,*_,r3,r4 = readings
# readings.remove(r1)
# readings.remove(r2)
# readings.remove(r3)
# readings.remove(r4)
# print(readings)


l1 = readings[0:2]
l2 = readings[len(readings):len(readings)-3:-1]
 
for i in l1 :
    readings.remove(i)

for i in l2 :
    readings.remove(i)
 
print(readings)

