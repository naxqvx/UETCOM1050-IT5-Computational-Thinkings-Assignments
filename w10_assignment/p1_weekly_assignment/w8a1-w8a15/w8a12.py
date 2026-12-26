class ComplexNumber:
    def __init__(self, realPart, imaginaryPart):
        self.realPart = realPart
        self.imaginaryPart = imaginaryPart
    def multiply(self, other):
        new_realPart = self.realPart*other.realPart - self.imaginaryPart*other.imaginaryPart
        new_imaginartPart = self.realPart*other.imaginaryPart + other.realPart*self.imaginaryPart
        return new_realPart, new_imaginartPart
cmplx_nums = []
for i in range(2):
    re, im = map(int, input().split())
    z = ComplexNumber(re, im)
    cmplx_nums.append(z)
print(*ComplexNumber.multiply(*cmplx_nums))