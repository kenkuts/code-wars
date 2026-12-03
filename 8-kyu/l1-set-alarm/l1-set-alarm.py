def set_alarm(employed, vacation):
    if employed == False:
        return False
    else:
        return employed ^ vacation