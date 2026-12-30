def valid(saved, submitted, now):
    if saved != submitted:
        return False
    return now < saved["expires"]
