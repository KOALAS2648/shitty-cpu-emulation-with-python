import math



class Utils:
    def __init__(self):
        self.hexValues = {0:0,1:1,2:2,3:3,4:4,5:5,6:6,7:7,8:8,9:9,10:"A",11:"B",12:"C",13:"D",14:"E",15:"F"}
        self.hexValuesb = {"0":0,"1":1,"2":2,"3":3,"4":4, "5":5, "6":6, "7":7, "8":8,
        "9":9,"A":10,"B":11,"C":12, "D":13,"E":14, "F":15}
    def from_hex(self, hexVal:str="FF"):

        p = [i for i in hexVal[2:] if i in self.hexValuesb]

        f = (self.hexValuesb[p[0]]*16) + self.hexValuesb[p[1]] if len(p) ==2 else 0
        return f
    def to_hex(self,number:int) -> str:
        return str(self.hexValues[number//16]) + str(self.hexValues[math.fabs((16*(number//16))-number)])