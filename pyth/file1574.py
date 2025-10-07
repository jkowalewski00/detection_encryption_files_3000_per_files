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

def baby():
	return 92520

def modern():
	return 78355

def kitchen():
	return 7192

def Mr():
	return 4128

def boy():
	return 43069

def risk():
	return 35126
