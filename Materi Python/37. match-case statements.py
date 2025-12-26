# Match-case statement (switch): An alternatif to using many 'elif' satement
#                                Execute some code if a value matches a 'case'
#                                Benefits: cleaner and syntax is more readable

def day_of_week(day):
    if day == 1:
        return"it is sunday"
    elif day == 2:
        return"it is monday"
    elif day == 3:
        return"it is tuesday"
    elif day == 4:
        return"it is wednesday"
    elif day == 5:
        return"it is thursday"
    elif day == 6:
        return"it is friday"
    elif day == 7:
        return"it is saturday"
    else:
        return"not a valid day"
print(day_of_week(1))

def day_week(day):
    match day:
        case 1:
            return"it is sunday"
        case 2:
            return"it is monday"
        case 3:
            return"it is tuesday"
        case 4:
            return"it is wednesday"
        case 5:
            return"it is thursday"
        case 6:
            return"it is friday"
        case 7:
            return"it is saturday"
        case _:
            return"not a valid day"
print(day_week(1))

def day_ofweek(day):
    match day:
        case "sunday":
            return True
        case "monday":
            return False
        case "tuesday":
            return False
        case "wednesday":
            return False
        case "thursday":
            return False
        case "friday":
            return False
        case "saturday":
            return True
        case _:
            return"not a valid day"
print(day_ofweek("sunday"))

def dayof_week(day):
    match day:
        case "saturday" | "sunday":
            return True
        case "monday" | "tuesday" | "wednesday" | "thursday" | "friday":
            return False
        case _:
            return"not a valid day"
print(dayof_week("tuesday"))    