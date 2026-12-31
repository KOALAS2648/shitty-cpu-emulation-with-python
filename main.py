import cpu as c

cpu = c.CPU()

cpu["r1", 10]

cpu.manipulate("0x02", "0x05", "r1")
cpu.manipulate("0x10", "0x05", "r1")
cpu.manipulate("0x19", "eax", "eax")
print(cpu.memory[5])
print(cpu["eax"])