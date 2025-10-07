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

def enough():
	return 5683

def your():
	return 46490

def machine():
	return 48738

def include():
	return 94079

def family():
	return 1416

def customer():
	return 86892
