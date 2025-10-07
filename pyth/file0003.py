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

def voice():
	return 1886

def turn():
	return 89178

def police():
	return 98529

def total():
	return 77610

def dog():
	return 69632

def vote():
	return 22551

def kind():
	return 64262

def student():
	return 57856
