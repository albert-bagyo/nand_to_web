__conceptual__check__ = True

class Component():
    def __init__(self):
        self.input = []
        self.output = []





class Nand(Component):
    def __init__(self):
        super().__init__()
        self.input.append(0);
        self.input.append(0);
        self.output.append(0);
    
    def eval(self):
        if not (self.input[0] and self.input[1] ):
            self.output[0] = 1
        else:
            self.output[0] = 0
           



class Not(Component):
    def __init__(self):
        super().__init__();
        self.input.append(0);
        self.output.append(0);
        self.nand1 = Nand()

    def eval(self):
        self.nand1.input[0] = self.nand1.input[1] = self.input[0]
        self.nand1.eval()
        self.output[0] = self.nand1.output[0]


class And(Component):
    def __init__(self):
        super().__init__();
        self.input.append(0);
        self.input.append(0);
        self.output.append(0);
        self.nand1 = Nand()
        self.not1 = Not()

    def eval(self):
        self.nand1.input[0] =  self.input[0]
        self.nand1.input[1] =  self.input[1]
        self.nand1.eval()
        self.not1.input[0] = self.nand1.output[0]
        self.not1.eval()
        self.output[0] = self.not1.output[0]

class Or(Component):
    def __init__(self):
        super().__init__();
        self.input.append(0);
        self.input.append(0);
        self.output.append(0);
        self.nand1 = Nand()
        self.not1 = Not()
        self.not2 = Not()

    def eval(self):
        self.not1.input[0] = self.input[0]
        self.not2.input[0] = self.input[1]
        self.not1.eval()
        self.not2.eval()
        self.nand1.input[0] =  self.not1.output[0]
        self.nand1.input[1] =  self.not2.output[0]
        self.nand1.eval()
        self.output[0] = self.nand1.output[0]


if __name__ == '__main__':
    print("Testing NAND")

    n1 = Nand()
    n1.input[0] = 0
    n1.input[1] = 0

    n1.eval()
    print(0, 0, n1.output[0])
    
    n1.input[0] = 1
    n1.input[1] = 0

    n1.eval()
    print(1, 0, n1.output[0])

    n1.input[0] = 0
    n1.input[1] = 1

    n1.eval()
    print(0, 1, n1.output[0])


    n1.input[0] = 1
    n1.input[0] = 1

    n1.eval()
    print(1, 1, n1.output[0])


    print("Testing NOT")

    not1 = Not()
    not1.input[0] = 0
    not1.eval()

    print(0 , not1.output[0])

    
    not1.input[0] = 1
    not1.eval()

    print(1 , not1.output[0])

    print("Testing AND")

    n1 = And()
    n1.input[0] = 0
    n1.input[1] = 0

    n1.eval()
    print(0, 0, n1.output[0])
    
    n1.input[0] = 1
    n1.input[1] = 0

    n1.eval()
    print(1, 0, n1.output[0])

    n1.input[0] = 0
    n1.input[1] = 1

    n1.eval()
    print(0, 1, n1.output[0])


    n1.input[0] = 1
    n1.input[0] = 1

    n1.eval()
    print(1, 1, n1.output[0])

    print("Testing OR")

    n1 = Or()
    n1.input[0] = 0
    n1.input[1] = 0

    n1.eval()
    print(0, 0, n1.output[0])
    
    n1.input[0] = 1
    n1.input[1] = 0

    n1.eval()
    print(1, 0, n1.output[0])

    n1.input[0] = 0
    n1.input[1] = 1

    n1.eval()
    print(0, 1, n1.output[0])


    n1.input[0] = 1
    n1.input[0] = 1

    n1.eval()
    print(1, 1, n1.output[0])


