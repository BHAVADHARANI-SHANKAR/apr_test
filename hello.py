# hello.py — A Python script that defines itself

class Hello:
    """A class that defines itself."""

    def __init__(self, name="World"):
        self.name = name

    def greet(self):
        return f"Hello, {self.name}!"

    def define_urself(self):
        definition = (
            f"I am an instance of the '{self.__class__.__name__}' class.\n"
            f"My purpose is to greet the world — or anyone you choose.\n"
            f"Currently, I am greeting: {self.name}\n"
            f"My attributes: {self.__dict__}\n"
            f"My methods: {[m for m in dir(self) if not m.startswith('_')]}\n"
            f"Defined in: {__file__}\n"
            f"Authored by: Bhavadharani Shankar"
        )
        return definition


if __name__ == "__main__":
    h = Hello("Bhavadharani Shankar")
    print(h.greet())
    print()
    print(h.define_urself())
