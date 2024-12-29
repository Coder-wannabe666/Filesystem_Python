from struktura import FileSystem


def test_tree():
    file_system = FileSystem()
    file_system.create_file(name="kaczka", file_type="py", size=60)
    file_system.create_folder("Rzym")
    file_system.create_folder(name="Bazyl")
    file_system.change_current_folder("Bazyl")
    file_system.create_file("ziuta", "py", 90)
    file_system.create_file("komiks", "py", 50)
    file_system.create_folder("mapa")
    file_system.change_current_folder("..")
    file_system.create_folder("manga")
    file_system.tree()


test_tree()
