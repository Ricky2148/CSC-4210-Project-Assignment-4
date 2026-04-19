from RegisterFile import RegisterFile
from ALU import ALU
from ControlUnit import ControlUnit
from Instruction import make_program


class Processor:
    def __init__(self):
        self.regFile = RegisterFile()
        self.alUnit = ALU()
        self.control = ControlUnit()

    def insert_inputs(self, A, B, C, D):
        self.regFile.write("t0", A)
        self.regFile.write("t1", B)
        self.regFile.write("t2", C)
        self.regFile.write("t3", D)

    def run(self, program):
        for i, instr in enumerate(program):
            print(f"instruction #{i+1}: {instr}")

            control = self.control.decode(instr)

            print("control signals:", control)

            register_value1 = self.regFile.read(instr["src1"])
            register_value2 = self.regFile.read(instr["src2"])

            result = self.alUnit.execute(
                control["alu_operation"],
                register_value1,
                register_value2,
                control["invert1"],
                control["invert2"]
            )

            if control["register_write"]:
                self.regFile.write(instr["dest"], result)

            print("registers:", self.regFile.dump())
            print("")

        print("Y =", self.regFile.read("t0"))


if __name__ == "__main__":
    Mockcpu = Processor()

    A, B, C, D = 1, 1, 0, 1

    Mockcpu.insert_inputs(A, B, C, D)

    program = make_program()
    Mockcpu.run(program)