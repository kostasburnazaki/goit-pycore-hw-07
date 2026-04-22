from datetime import datetime, timedelta
from utils import input_error
from models import Record


@input_error
def add_contact(args, book):
    name, phone, *_ = args
    record = book.find(name)

    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    else:
        message = "Contact updated."

    record.add_phone(phone)
    return message


@input_error
def change_contact(args, book):
    name, old, new = args
    record = book.find(name)

    if not record:
        raise KeyError

    record.edit_phone(old, new)
    return "Phone updated."


@input_error
def show_phone(args, book):
    name = args[0]
    record = book.find(name)

    if not record:
        raise KeyError

    return "; ".join(p.value for p in record.phones)


@input_error
def show_all(book):
    return "\n".join(str(r) for r in book.data.values())


@input_error
def add_birthday(args, book):
    name, bday = args
    record = book.find(name)

    if not record:
        raise KeyError

    record.add_birthday(bday)
    return "Birthday added."


@input_error
def show_birthday(args, book):
    name = args[0]
    record = book.find(name)

    if not record:
        raise KeyError

    if not record.birthday:
        return "Birthday not set."

    return record.birthday.value.strftime("%d.%m.%Y")


def get_upcoming_birthdays(book):
    today = datetime.today().date()
    result = []

    for record in book.data.values():
        if not record.birthday:
            continue

        bday = record.birthday.value.replace(year=today.year)

        if bday < today:
            bday = bday.replace(year=today.year + 1)

        delta = (bday - today).days

        if 0 <= delta <= 7:
            if bday.weekday() >= 5:
                bday += timedelta(days=(7 - bday.weekday()))

            result.append(f"{record.name.value} -> {bday.strftime('%d.%m.%Y')}")

    return result


@input_error
def birthdays(book):
    data = get_upcoming_birthdays(book)

    if not data:
        return "No upcoming birthdays."

    return "\n".join(data)