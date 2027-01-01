# test floor-division and modulo of operands that use the full 32 bits of a viper int
# requires: int-big viper


@micropython.viper
def div(x: int, y: int) -> int:
    return x // y


@micropython.viper
def mod(x: int, y: int) -> int:
    return x % y


for x in (-0x80000000, -0x7FFFFFFF, -2000000000, 2000000000, 0x7FFFFFFF):
    for y in (-0x7FFFFFFF, -200000000, -3, -2, 1, 2, 3, 200000000, 0x7FFFFFFF):
        print(x, y, div(x, y), mod(x, y))
