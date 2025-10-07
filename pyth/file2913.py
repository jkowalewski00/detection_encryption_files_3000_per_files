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

def place():
	return 23301

def practice():
	return 23874

def power():
	return 85948

def artist():
	return 10348

def eight():
	return 54303
