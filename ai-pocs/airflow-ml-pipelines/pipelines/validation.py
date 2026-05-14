def validate(status):
    if status != "DB Updated":
        raise Exception("Validation Failed")
    return "Success"