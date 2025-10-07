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

def practice():
	return 42419

def require():
	return 94921

def respond():
	return 88815

def she():
	return 19393

def shake():
	return 35799
