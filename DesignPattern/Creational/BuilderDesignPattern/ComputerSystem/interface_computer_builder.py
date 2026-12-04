from abc import ABC, abstractmethod

class ComputerBuilderInterface(ABC):
    @abstractmethod
    def set_cpu(self, cpu):
        pass

    @abstractmethod
    def set_memory(self, memory_gb):
        pass

    @abstractmethod
    def set_storage(self, storage_gb):
        pass

    @abstractmethod
    def set_operating_system(self, operating_system):
        pass

    @abstractmethod
    def set_graphics_card(self, graphic_card):
        pass

    @abstractmethod
    def build(self):
        pass