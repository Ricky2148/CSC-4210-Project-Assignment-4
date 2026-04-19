class ALU:
    def execute(self, operation, input1, input2, invert1=False, invert2=False):
        if invert1:
            input1 = 1 - input1
        if invert2:
            input2 = 1 - input2

        if operation == "AND":
            return input1 & input2
        elif operation == "OR":
            return input1 | input2
        else:
            raise ValueError("wrong operation! (it's just not supported yet) (i'm trash)")