def input_error(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return str(e)
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter correct arguments."
    return wrapper


def parse_input(user_input):
    parts = user_input.strip().split()
    return parts[0].lower(), parts[1:]