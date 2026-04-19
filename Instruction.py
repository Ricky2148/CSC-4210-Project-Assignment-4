def make_program():
    return [
        {"operation": "AND", "dest": "t4", "src1": "t0", "src2": "t1"},

        {"operation": "AND", "dest": "t6", "src1": "t2", "src2": "t3", "invert_src1": True},

        {"operation": "OR", "dest": "t0", "src1": "t4", "src2": "t6"}
    ]