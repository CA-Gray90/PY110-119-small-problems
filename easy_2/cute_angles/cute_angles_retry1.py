def dms(degrees_flt):
    MINUTES_IN_DEGREES, SECONDS_IN_MINUTES = 60, 60
    TOTAL_DEGREES = 360
    DEGREES = "\u00B0"
    
    if degrees_flt > TOTAL_DEGREES or degrees_flt < 0:
        degrees_flt = degrees_flt % 360
    
    degrees = int(degrees_flt)
    minutes_float = (degrees_flt - degrees) * MINUTES_IN_DEGREES
    minutes_int = int(minutes_float)
    seconds = int((minutes_float - minutes_int) * SECONDS_IN_MINUTES)

    return f"{degrees}{DEGREES}{minutes_int:02d}'{seconds:02d}\""

# Test Cases:
# All of these examples should print True
print(dms(30) == "30°00'00\"")
print(dms(76.73) == "76°43'48\"")
print(dms(254.6) == "254°35'59\"" or dms(254.6) == "254°36'00\"")
print(dms(93.034773) == "93°02'05\"")
print(dms(0) == "0°00'00\"")
print(dms(360) == "360°00'00\"" or dms(360) == "0°00'00\"")
print(dms(-1.5))   # 358°30'00"
print(dms(400.4))  # 40°00'00"
print(dms(-40))  # 320°00'00"
print(dms(-420)) # 300°00'00"