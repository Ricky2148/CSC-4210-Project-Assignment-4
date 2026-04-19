class ControlUnit:
    def decode(self, instruction):
        operation = instruction["operation"]

        control_signals = {
            "alu_operation": None,
            "invert1": False,
            "invert2": False,
            "register_write": True
        }

        if operation == "AND":
            control_signals["alu_operation"] = "AND"
        elif operation == "OR":
            control_signals["alu_operation"] = "OR"

        if instruction.get("invert_src1"):
            control_signals["invert1"] = True

        if instruction.get("invert_src2"):
            control_signals["invert2"] = True

        return control_signals