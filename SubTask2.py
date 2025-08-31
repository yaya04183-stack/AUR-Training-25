import time
from rich.console import Console
console = Console()
def send_Msg(msg):
    if isinstance(msg,BaseMsg):
        console.print(msg,style=msg.style)
    else :
        print(msg)

class BaseMsg:
    def __init__(self,data:str):
        self._data = data 

    @property 
    def style(self):
        return None 

    @property
    def data(self):
        return self._data 

    def __str__(self): 
        return self._data

    def __len__(self):
        return len(self._data)
    
    def __eq__(self,other):
        if isinstance(other,BaseMsg):
            return self.__str__ == other.__str__
        else :
            return False    

    def __add__(self,other):
        current_class = type(self)
        if isinstance(other,BaseMsg):
            new_data = self._data + other._data 
            return current_class(new_data)
        elif isinstance(other,str):
            new_data = self._data + other 
            current_class(new_data)
        else :
            TypeError 

class LogMsg(BaseMsg):
    def __init__(self,data):
        super().__init__(data)
        self._timestamp : int = time.time()    # type: ignore
    def __str__(self):
        return f"{self._timestamp} : {self._data}"
    @property 
    def style(self):    # type: ignore
        return "white on yellow"

class WarnMsg(LogMsg):
    def __str__(self):
        return f"[!WARN] {self._timestamp} : {self._data}"
    @property 
    def style(self):    # type: ignore
        return "white on red"

if __name__=='__main__':
 m1 = BaseMsg('Normal message')
 m2 = LogMsg('Log')
 m3 = WarnMsg('Warning')
 send_Msg(m1)
 send_Msg(m2)
 send_Msg(m3)     
    



       
       