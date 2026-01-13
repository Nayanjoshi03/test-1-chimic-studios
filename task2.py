import os 
from sys import exit
import pandas as pd

#Accepts a log file name as input
#Reads the file line by line
#Stores records using appropriate data types and data structures

file_name=input('Enter file path : ')
#file_name='app.log'
if not(os.path.exists(file_name)): # check if the give file exist ,if not exit the program
    print("File not found ")
    exit()
with open(file=file_name,mode='tr') as file:
    log_data=file.readlines()

log_data=list(map(lambda s : s.replace("\n",''),log_data))  # removing the \n at the end of each record

## split the data 
data=[]
for record in log_data:
    data.append(record.split('/'))    
## convert it into format 
df=pd.DataFrame(data)
df.columns=['Datetime','filename','Type','message']
df.Datetime=pd.to_datetime(df.Datetime,format="%Y-%m-%d %H:%M:%S,%f")
df.to_csv("log.csv",index=False)