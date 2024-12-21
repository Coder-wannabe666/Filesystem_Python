from struktura import File, Folder, NoSizeError, NoTypeError, EmptyNameError, NegativeSizeError, NoFileError, FileSystem
import pytest


def test_File_set_up():
    albatros = File(type="py", size=60, name="albatros")
    assert albatros.name == "albatros"
    assert albatros.size == 60
    assert albatros.type == "py"


def test_File_set_up_Empty_name():
    with pytest.raises(EmptyNameError):
        File(type="py", size=60)


def test_File_set_up_Empty_size():
    with pytest.raises(NoSizeError):
        File(type="py", name="albatros")


def test_File_set_up_Negative_size():
    with pytest.raises(NegativeSizeError):
        File(type="py", name="albatros", size=-100)


def test_File_set_up_No_Type():
    with pytest.raises(NoTypeError):
        File(name="albatros", size=100)


def test_File_str():
    albatros = File(type="py", size=60, name="albatros")
    assert str(albatros) == "albatros.py (60B)"


def test_File_eq():
    albatros = File(type="py", size=60, name="albatros")
    assert albatros == File(type="py", size=60, name="albatros")


def test_Folder_set_up():
    folder = Folder(name="Główny")
    assert folder.list_of_files == []
    assert folder.name == 'Główny'
    albatros = File(type="py", size=60, name="albatros")
    koczkodan = File(type="py", size=50, name="koczkodan")
    folder2 = Folder(name="Poboczny", list_of_files=[albatros, koczkodan])
    assert folder2.list_of_files == [albatros, koczkodan]
    assert folder2.name == 'Poboczny'


def test_Folder_set_up_empty_name():
    with pytest.raises(EmptyNameError):
        Folder()


def test_Folder_str():
    folder = Folder(name="Główny")
    assert str(folder) == "Folder: Główny"


def test_add_to_Folder():
    folder = Folder(name="Główny")
    albatros = File(type="py", size=60, name="albatros")
    folder.add_to_folder(albatros)
    assert folder.list_of_files == [albatros]
    koczkodan = File(type="py", size=50, name="koczkodan")
    folder2 = Folder(name="Poboczny", list_of_files=[albatros, koczkodan])
    folder.add_to_folder(folder2)
    assert folder.list_of_files == [albatros, folder2]


def test_add_to_Folder_No_File():
    folder = Folder(name="Główny")
    with pytest.raises(NoFileError):
        folder.add_to_folder()


def test_remove_from_Folder():
    folder = Folder(name="Główny")
    albatros = File(type="py", size=60, name="albatros")
    folder.add_to_folder(albatros)
    koczkodan = File(type="py", size=50, name="koczkodan")
    folder2 = Folder(name="Poboczny", list_of_files=[albatros, koczkodan])
    folder.add_to_folder(folder2)
    folder.remove_from_folder(albatros)
    assert folder.list_of_files == [folder2]
    folder.remove_from_folder(folder2)
    assert folder.list_of_files == []


def test_remove_from_Folder_No_file_to_remove():
    folder = Folder(name="Główny")
    with pytest.raises(NoFileError):
        folder.remove_from_folder()


def test_remove_from_Folder_No_such_file():
    folder = Folder(name="Główny")
    albatros = File(type="py", size=60, name="albatros")
    folder.add_to_folder(albatros)
    koczkodan = File(type="py", size=50, name="koczkodan")
    folder2 = Folder(name="Poboczny", list_of_files=[albatros, koczkodan])
    folder.add_to_folder(folder2)
    with pytest.raises(FileNotFoundError):
        folder.remove_from_folder(koczkodan)


def test_Folder_eq():
    folder = Folder(name="Główny")
    assert folder == Folder(name="Główny")


def test_File_System_set_up():
    file_system = FileSystem()
    folder_root = Folder("root")
    assert file_system.root == folder_root
    assert file_system.current_folder == folder_root
