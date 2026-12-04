class Computer:
    def __init__(
            self,
            cpu,
            memory_gb,
            storage_gb,
            operating_system,
            graphic_card
    ):
        self.cpu = cpu
        self.memory_gb = memory_gb,
        self.storage_gb = storage_gb,
        self.operating_system = operating_system,
        self.graphic_card = graphic_card

    def details(self):
        graphic = self.graphic_card or 'integrated graphics'
        return (f"CPU : {self.cpu}, RAM: {self.memory_gb} BG, "
                f"Storage : {self.storage_gb} GB"
                f"OS:{self.operating_system}, Graphics:{graphic}"
        )

