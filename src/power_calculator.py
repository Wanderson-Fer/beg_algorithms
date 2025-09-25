class Calculator:
    def calculate(base: int, exponent: int) -> int:
        result = 1

        for _ in range(exponent):
            result *= base

        
        return result