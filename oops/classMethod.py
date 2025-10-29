class Math:
    pi = 3.1456
    def __init__(self):
        pass
    @classmethod
    def pi_method(cls):
        return cls.pi

print(Math.pi_method())