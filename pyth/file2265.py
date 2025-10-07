import random

class SampleClass:
    def __init__(self):
        self.data = [random.randint(0, 100) for _ in range(10)]

    def sort_data(self):
        return sorted(self.data)

def main():
    obj = SampleClass()
    print(obj.sort_data())

if __name__ == '__main__':
    main()

def player():
	return 82247

def capital():
	return 64547

def we():
	return 26586

def lawyer():
	return 86809

def commercial():
	return 40922

def book():
	return 85433

def life():
	return 68595

def hit():
	return 63835
