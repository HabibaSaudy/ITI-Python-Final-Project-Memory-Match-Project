def validate_name(name):
    name = name.strip()
    if name == "":
        return "Please enter a name"

    if len(name) < 2 or len(name) > 15 :
        return "Name must be between 2-15 characters"

    if not name[0].isalpha():
        return "Name must start with letter"

    if not name.replace(" ","").isalnum():
        return "Only letters, digits and spaces are allowed"

    return None