from .wire import SIZE


class FrameWindow:
    def __init__(self):
        self.data = bytearray()
        self.overflow = False

    def append(self, fragment):
        space = SIZE - len(self.data)
        self.data.extend(fragment[:space])
        if len(fragment) > space:
            self.overflow = True

    def close(self):
        result = None if self.overflow else bytes(self.data)
        self.data.clear()
        self.overflow = False
        return result
