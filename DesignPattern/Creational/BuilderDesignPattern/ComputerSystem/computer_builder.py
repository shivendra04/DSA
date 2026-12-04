from .computer import Computer
from .interface_computer_builder import ComputerBuilderInterface

class ComputerBuilder(ComputerBuilderInterface):
    def __init__(self):
        self.cpu = None
        self.memory_gb = None
        self.storage_gb = None
        self.operating_system = None
        self.graphic_card = None

    def set_cpu(self, cpu):
        self.cpu = cpu
        return self

    def set_memory(self, memory_gb):
        self.memory_gb = memory_gb
        return self

    def set_storage(self, storage_gb):
        self.storage_gb = storage_gb
        return self

    def set_operating_system(self, operating_system):
        self.operating_system = operating_system
        return self

    def set_graphics_card(self, graphic_card):
        self.graphic_card = graphic_card
        return self

    def build(self):
        if(self.cpu is None
           or self.memory_gb is None
           or self.storage_gb is None
           or self.operating_system is None
           ):
            raise ValueError("CPU, Memory, storage and operating system are needed")
        if self.memory_gb<=0 or self.storage_gb<0:
            raise ValueError("Memory and storage must be positive")

        return Computer(
            self.cpu,
            self.memory_gb,
            self.storage_gb,
            self.operating_system,
            self.graphic_card
        )
