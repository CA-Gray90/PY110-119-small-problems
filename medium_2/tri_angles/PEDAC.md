'''
Problem:
Write a function that takes the three angles of a triangle as arguments and
returns one of the following four strings representing the triangle's
classification: 'right', 'acute', 'obtuse', or 'invalid'.

I:
- 3 angles as numbers (ints)
O:
- returns string with classification

RULES:
Ex:
- args will be ints
- args are in degrees
- all angles must add up to 180
- right angle trianlg ehas one angle that is 90 degrees
- acute - all angles are less than 90 degrees
- obtuse one angle is greater than 90 degress

Im:
- an angle of 0 is invalid

Qs:

Examples:
print(triangle(60, 70, 50) == "acute")      # True
print(triangle(30, 90, 60) == "right")      # True
print(triangle(120, 50, 10) == "obtuse")    # True
print(triangle(0, 90, 90) == "invalid")     # True
print(triangle(50, 50, 50) == "invalid")    # True

D/S:

Notes:

A:
1. Check if 0 is in the angles, thenit is invlid
2. if the total of all angles is greater than 180, it is invalid
3. if one angle is 90 then it is a 'right'
4. if one angle is larger than 90 it is obtuse
5. otherwise it is acute
    
'''