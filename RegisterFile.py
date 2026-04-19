class RegisterFile:
    def __init__(self):
        self.Regs = {
            "t0": 0, "t1": 0, "t2": 0, "t3": 0,
            "t4": 0, "t5": 0, "t6": 0
        }

    def read(self, register):
        return self.Regs[register]

    def write(self, register, reg_val):
        self.Regs[register] = reg_val

    def dump(self):
        return self.Regs.copy()