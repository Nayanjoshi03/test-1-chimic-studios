import logging  
import os 

class Log:
    def __init__(self,name=__file__,file_name='app.log',level=logging.INFO):
        """This is a custom logger  
        """
        name = os.path.basename(name)
        self.logger=logging.getLogger(name)
        handler=logging.FileHandler(file_name)
        formatter=logging.Formatter('%(asctime)s/%(name)s/%(levelname)s/%(message)s')
        self.logger.setLevel(level)
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)
    def debug(self,msg):
        self.logger.debug(msg)
    def info(self,msg):
        self.logger.info(msg)
    def warning(self,msg):
        self.logger.warning(msg)
    def error(self,msg):
        self.logger.error(msg)
    def critical(self,msg):
        self.logger.critical(msg)

if __name__=="__main__":
    logger=Log(__name__)
    logger.info("this is a information")
    logger.warning("this is a warning")
    logger.debug("this is a debug")
    logger.error("this is a error")
    logger.critical("this is a critical")
    