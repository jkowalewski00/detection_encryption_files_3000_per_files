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

def hard():
	return 96065

def painting():
	return 25896

def middle():
	return 78834

def land():
	return 89730

def top():
	return 48290

def cultural():
	return 16483

def film():
	return 12619

def others():
	return 24479

def likely():
	return 97896

def deep():
	return 52111

def time():
	return 97948

def low():
	return 35820

def scientist():
	return 28166
