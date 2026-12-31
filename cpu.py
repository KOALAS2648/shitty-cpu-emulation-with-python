import memory
from utils import *

class CPU:
    def __init__(self) -> None:
        self.registers = {"r1":0, "r2":0, "eax":0}
        self.memory = memory.Mem()
        self.jump_flag = False
        self.PC = 0
        self.tools = Utils()
        self.stack = []
        self.program_halted = False
    def reset(self):
        self.memory = memory.Mem()
        self.PC = 0
        self.jump_flag = False
        for i in self.registers:
            self.registers[i] =0
        self.program_halted = False
    def manipulate(self, *args):
        instruction = args[0]
        p1 = args[1] if len(args) > 1 else None
        p2 = args[2] if len(args) > 2 else None
        self.tem = 0
        if type(p1) is str and p1 not in self.registers:
            p1fh = self.tools.from_hex(p1) 
        else:
            p1fh = None if p1 == None else -1
        if type(p2) is str and p2 not in self.registers:
            p2fh = self.tools.from_hex(p2) 
        else:
            p2fh = None if p2 == None else -1
        p1mem = self.memory[p1fh]  if p1 is not None else -1
        p2mem = self.memory[p2fh] if p2 is not None else -1
        match instruction:
            case "0x01": # they can only be instructions anyway
                self.registers[p1] = self.registers[p2]
            case "0x02": # register -> address or address -> register
                if p1 in self.registers: # if p1 is a register then set that to the value at the p2fh memory location
                    self.registers[p1] = self.memory[p2fh]
                if p2 in self.registers: #if p2 is a register then set that to the value at the p1fh memory location
                     self.memory[p1fh] = self.registers[p2]
            case "0x10": # add
                if p1 in self.registers:
                    self.registers["eax"] = self.registers[p1]
                else:
                    self.registers["eax"] =  p1mem
                if p2 in self.registers:
                    self.registers["eax"] +=  self.registers[p2]
                else:
                    self.registers["eax"] +=  p2mem
            case "0x11": # subtract
                if p1 in self.registers:
                    self.registers["eax"] = self.registers[p1]
                else:
                    self.registers["eax"] =  p1mem
                if p2 in self.registers:
                    self.registers["eax"] -=  self.registers[p2]
                else:
                    self.registers["eax"] -=  p2mem
            case "0x12": # fuh knows
                if p1 in self.registers:
                    self.registers["eax"] = self.registers[p1]
                else:
                    self.registers["eax"] =  p1mem
                if p2 in self.registers:
                    self.registers["eax"] +=  self.registers[p2]
                else:
                    self.registers["eax"] +=  p2mem
            case "0x13": # multiply
                if p1 in self.registers:
                    self.registers["eax"] = self.registers[p1]
                else:
                    self.registers["eax"] =  p1mem
                if p2 in self.registers:
                    self.registers["eax"] *=  self.registers[p2]
                else:
                    self.registers["eax"] *=  p2mem
            case "0x14": # mod
                if p1 in self.registers:
                    self.registers["eax"] = self.registers[p1]
                else:
                    self.registers["eax"] =  p1mem
                if p2 in self.registers:
                    self.registers["eax"] %=  self.registers[p2]
                else:
                    self.registers["eax"] %=  p2mem
            case "0x15": # expontent
                if p1 in self.registers:
                    self.registers["eax"] = self.registers[p1]
                else:
                    self.registers["eax"] =  p1mem
                if p2 in self.registers:
                    self.registers["eax"] **=  self.registers[p2]
                else:
                    self.registers["eax"] **=  p2mem
            case "0x16": # right shift
                if p1 in self.registers:
                    self.registers["eax"] = self.registers[p1]
                else:
                    self.registers["eax"] =  p1mem
                if p2 in self.registers:
                    self.registers["eax"] >>=  self.registers[p2]
                else:
                    self.registers["eax"] >>=  p2mem
            case "0x17": # left shift
                if p1 in self.registers:
                    self.registers["eax"] = self.registers[p1]
                else:
                    self.registers["eax"] =  p1mem
                if p2 in self.registers:
                    self.registers["eax"] <<=  self.registers[p2]
                else:
                    self.registers["eax"] <<=  p2mem
            case "0x18": # OR
                if p1 in self.registers:
                    self.registers["eax"] = self.registers[p1]
                else:
                    self.registers["eax"] =  p1mem
                if p2 in self.registers:
                    self.registers["eax"] |=  self.registers[p2]
                else:
                    self.registers["eax"] |=  p2mem


            case "0x19": # XOR
                if p1 in self.registers:
                    self.tem = self.registers[p1]
                else:
                    self.tem =  p1mem
                if p2 in self.registers:
                    self.registers["eax"] =  self.tem ^ self.registers[p2]
                else:
                    self.registers["eax"] =  self.tem ^ self.registers[p2]


            case "0x1A": # AND
                if p1 in self.registers:
                    self.registers["eax"] = self.registers[p1]
                else: # NOT
                    self.registers["eax"] =  p1mem
                if p2 in self.registers:
                    self.registers["eax"] &=  self.registers[p2]
                else:
                    self.registers["eax"] &=  p2mem
            case "0x1B": # NOT
                if p1 in self.registers:
                    self.registers["eax"] = self.registers[p1]
                else:
                    self.registers["eax"] =  p1mem
                self.registers["eax"] = ~self.registers["eax"]
            case "0x1C": # push onto the stack
                if p1 in self.registers:
                    self.stack.insert(0, self.registers[p1])
                else:
                    self.stack.insert(0,p1) # push, pop, peek
            case "0x1D": # pop from the stack
                if self.stack: 
                    self.registers["eax"] = self.stack.pop()
            case "0x1E": # peek at the stack
                print(self.stack[0])
            case "0x30": # jump to x
                if self.jump_flag:
                    self.PC = p1
            case "0x31": # compare
                if p1 in self.registers:
                    self.registers['eax'] = self.registers[p1]
                else:
                    self.registers['eax'] =  p1mem
            case "0x99":
                print(self.registers[p1])
            case "0xEA":
                print("empty instruction")
            case "0x00":
                self.PC = 999
            case _:
                print("not implemented")
    def run(self, source_code:list):
        while self.PC < len(source_code) and not self.program_halted:

            current_line = source_code[self.PC]
            if len(current_line) == 1:
                self.manipulate(current_line[0])
            elif len(current_line) == 2:
                self.manipulate(current_line[0], current_line[1])
            elif len(current_line) == 3:
                self.manipulate(current_line[0], current_line[1], current_line[2])
    def __getitem__(self, a):
        if type(a) is tuple:
            self.registers[a[0]] = a[1]
        if type(a) is str:
            return self.registers[a]
        else:
            return a
    def __repr__(self) -> str:
        return f"""r1:        {self.registers['r1']}\nr2:        {self.registers['r2']}\nacculator :{self.registers['eax']}"""

