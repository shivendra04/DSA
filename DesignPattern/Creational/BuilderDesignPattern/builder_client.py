from ComputerSystem.computer_builder import ComputerBuilder
from ComputerSystem.computer_director import ComputerDirector

gaming_computer = ComputerDirector.build_gaming_computer(ComputerBuilder())
office_computer = ComputerDirector.build_office_computer(ComputerBuilder())
custom_computer = (
    ComputerBuilder()
    .set_cpu("Mid range CPU")
    .set_memory(16)
    .set_storage(1000)
    .set_operating_system("Linux")
    .set_graphics_card(None)
    .build()
)

print("Gaming:", gaming_computer.details())
print("Office:", office_computer.details())
print("Custom:", custom_computer.details())