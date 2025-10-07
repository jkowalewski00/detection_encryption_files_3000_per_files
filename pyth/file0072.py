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

def term():
	return 37526

def chair():
	return 40669

def record():
	return 39261

def structure():
	return 36552

def defense():
	return 17214
