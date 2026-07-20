import os 

import datetime

def check_ram(command):
    print(os.system(command))
def check_cpu(command):
    print(os.system(command))
def check_uptime(command):
    print(os.system(command))
def check_date(command):
    print(os.system(command))
check_uptime("uptime")
def show_date():
     return datetime.datetime.today()
today =show_date()
print(today)
