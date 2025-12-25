#!/usr/bin/env python3

import time 
from datetime import datetime

current_time = time.time()
struct_time = f"{current_time:,.4f}"
S_time = f"{current_time:.2e}"
print("Seconds since January 1, 1970:",struct_time,"or",S_time,"in scientific notation")
print(datetime.fromtimestamp(current_time).strftime("%b %d %Y"))
