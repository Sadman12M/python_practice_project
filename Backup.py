import shutil
import os
import datetime

def backup_files(source,destination):
    today=datetime.date.today()
    backup_file_name= os.path.join(destination,f"backup_{today}.tar.gz")
    shutil.make_archive(backup_file_name.replace('tar.gz',''),'gztar')

source=r"C:\Users\hindu\OneDrive\Desktop\python-workshop-practice"
destination=r"C:\Users\hindu\OneDrive\Desktop\python-workshop-practice\backups"

backup_files(source,destination)