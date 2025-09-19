from abc import ABC, abstractmethod

class FileHandler(ABC):
    @abstractmethod
    def read(self):
        pass

    @abstractmethod
    def write(self, data):
        pass

class TextFileHandler(FileHandler):
    def read(self):
        print("Reading text file")

    def write(self, data):
        print(f"Writing '{data}' to text file")

class BinaryFileHandler(FileHandler):
    def read(self):
        print("Reading binary file")

    def write(self, data):
        print(f"Writing binary data: {data}")

# Example usage
txt = TextFileHandler()
bin = BinaryFileHandler()

txt.read()
txt.write("Hello")

bin.read()
bin.write(b'\x48\x69')