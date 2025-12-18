from datetime import datetime
date1 = datetime(2024, 1, 1)
date2 = datetime(2024, 2, 1)
date3 = date2 - date1
print(f"{date3.days} день")