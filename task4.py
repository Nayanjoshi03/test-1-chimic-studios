from logger import Log
from os.path import exists
from sys import exit
import pandas as pd

logger=Log(name=__file__,file_name='1.log')

class LogProcessor():
    def __init__(self,file_name=None):
        try:
            if file_name==None or file_name=='':
                raise TypeError
            self.load_file(file_name=file_name)
        except Exception as e:
            logger.info("filename is empty")
            exit()
     
    @staticmethod
    def file_check(file_name):
        try:
            if not exists(file_name):
                raise Exception(FileNotFoundError)
            return True
        except Exception as e:
            logger.error(f"{file_name} not found")
    
    def load_file(self,file_name):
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
        logger.info("starting the processing")
        data=[]
        for record in self.data:
            data.append(record.split('/'))    
        self.df=pd.DataFrame(data)
        self.df.columns=['Datetime','filename','Type','message']
        self.df.Datetime=pd.to_datetime(self.df.Datetime,format="%Y-%m-%d %H:%M:%S,%f")
        logger.info("processing completed")
    
    def to_csv(self,file_name,index=False):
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
    def __len__(self):
        r,c=self.df.shape
        return r
    def calculate_stats(self):
        print(self.df['Type'].value_counts())
        print(self.df.describe())
    
    def generate_report(self):
        with open('report.txt','w') as f:
            f.write(f"Total number of Records : {str(len(self))}\n")
            f.write(str(self.df['Type'].value_counts()))
            
                
l1=LogProcessor('app.log')
l1.calculate_stats()
l1.generate_report()

       