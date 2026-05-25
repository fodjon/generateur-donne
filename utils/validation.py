from datetime import datetime
def int_verif(text = "", text_error = "Incorrect value"):
    while True:
        try:
            value = int(input(text))
            break
        except ValueError:
            print(text_error)
    return value

#return date calculable
def StrToCalculableDate(date, text = "", text_error = f"Incorrect format", date_format = "%d/%m/%Y"):
    while True:
        try:
            date = datetime.strptime(input(text), date_format)
            break
        except ValueError:
            print(text_error)
    return date