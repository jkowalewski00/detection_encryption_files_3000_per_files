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

def lead():
	return 29671

def hundred():
	return 57882

def available():
	return 21256

def wear():
	return 44937

def evening():
	return 38741
