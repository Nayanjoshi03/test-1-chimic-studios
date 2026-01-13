# Refactor the script to:
# Move logic into functions
# Handle invalid file paths using try-except
# Use the with statement for file handling
# Log errors into a separate file
from logger import Log
from os.path import exists
from sys import exit
import pandas as pd

logger=Log(name=__file__,file_name='1.log') # custom logger 

class LogProcessor():
    """ This class can process a log file """
    def __init__(self,file_name=None):
        try:
            if file_name==None or file_name=='':
                raise TypeError
            self.load_data(file_name=file_name)
        except Exception as e:
            logger.info("filename is empty")
            exit()
     
    @staticmethod
    def file_check(file_name):
        """ this function check a file exist in the directory or not ,
        if not dit will raise an exception and log it 
        if file exist it return true 
        """
        try:
            if not exists(file_name):
                raise Exception(FileNotFoundError)
            return True
        except Exception as e:
            logger.error(f"{file_name} not found")
    
    def load_data(self,file_name):
        """This function load the data from a log file """
        self.file_name=file_name
        logger.info(f"starting the {file_name} check")
        if LogProcessor.file_check(self.file_name) :
            logger.info(f'{self.file_name} check completed')
            try:
                logger.info("starting data reading")
                with open(self.file_name,mode='r') as file:
                    data=file.readlines()
                logger.info("Data reading completed")
                self.data=list(map(lambda s : s.replace("\n",''),data))
            except Exception as e:
                logger.error(f"fail to open the {self.file_name} {e}")
        self.processor()
    
    def processor(self):
        """this function is use to convet the data into dataframe """
        logger.info("starting the processing")
        data=[]
        for record in self.data:
            data.append(record.split('/'))    
        self.df=pd.DataFrame(data)
        self.df.columns=['Datetime','filename','Type','message']
        self.df.Datetime=pd.to_datetime(self.df.Datetime,format="%Y-%m-%d %H:%M:%S,%f")
        logger.info("processing completed")
    
    def to_csv(self,file_name,index=False):
        """convert the data frame into csv"""
        self.df.to_csv(file_name,index=index)
        logger.info(f"data is saved in csv in {file_name}")
        
    def __str__(self):
        s=''
        s+="    |".join(self.df.columns.values)+"\n"
        s+='-'*80+"\n"
        for row,i in self.df.iterrows():
            s+=f"|{str(i['Datetime'])} | {str(i['filename'])} | {str(i['Type'])} | {str(i['message'])} |\n"
            s+='-'*80 +'\n'
        return s
                
l1=LogProcessor('app.log')
print(l1)
l1.to_csv(file_name="data.csv")
       