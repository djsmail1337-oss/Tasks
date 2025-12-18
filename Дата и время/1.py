from datetime import datetime
import locale
today = datetime.now()
ftoday = today.strftime("%d %B %Y года, %H:%M:%S")
print(ftoday)