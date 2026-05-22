from datetime import datetime
import random as r
def generer_date_transaction(start_date):
    end_date = datetime.now()
    date_random = datetime.fromtimestamp(r.randint(int(start_date.timestamp()), int(end_date.timestamp())))
    date_random = date_random.strftime("%d/%m/%Y")
    return date_random