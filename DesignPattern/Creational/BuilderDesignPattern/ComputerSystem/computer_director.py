from .interface_computer_builder import ComputerBuilderInterface

class ComputerDirector:
    @staticmethod
    def build_gaming_computer(builder:ComputerBuilderInterface):
        builder.set_cpu("High performace cpu")
        builder.set_memory(32)
        builder.set_storage(2000)
        builder.set_operating_system("Window")
        builder.set_graphics_card("Dedicated Gaming GPU")
        return builder.build()

    @staticmethod
    def build_office_computer(builder:ComputerBuilderInterface):
        builder.set_cpu("Enery Efficient cpu")
        builder.set_memory(32)
        builder.set_storage(2000)
        builder.set_operating_system("Linjux")
        builder.set_graphics_card("None")
        return builder.build()