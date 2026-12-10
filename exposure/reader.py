from .interpret import read_exposure
from .raster import measured_cells
from .receipt import Receipt
from .window import FrameWindow
from .wire import image_bytes


class Reader:
    def __init__(self):
        self.window = FrameWindow()

    def feed(self, fragment):
        self.window.append(fragment)

    def end(self):
        frame = self.window.close()
        if frame is None:
            return Receipt.rejected()
        try:
            cells = measured_cells(image_bytes(frame))
        except ValueError:
            return Receipt.rejected()
        return Receipt.accepted(read_exposure(cells))
