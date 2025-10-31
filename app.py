# Class String Reverse

class StringReverse:
    def _init_(self):
        self.text = ""

    def get_string(self):
        self.text = input("Enter a string: ")

    def reverse_string(self):
        reversed_text = self.text[::-1]
        print("Reversed string:", reversed_text)


# Create object and run methods
obj = StringReverse()
obj.get_string()
obj.reverse_string()
