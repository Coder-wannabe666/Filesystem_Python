from struktura import File, Folder, NoFileError, FileSystem, ParentIsAFileError
from struktura import NoSizeError, NoTypeError
from struktura import EmptyNameError, NegativeSizeError
import pytest


def test_file_set_up():
    folder = Folder(name="Główny")
    albatros = File("py", 60, "albatros", folder)
    assert albatros.name == "albatros"
    assert albatros.size == 60
    assert albatros.file_type == "py"
    assert albatros.parent == folder


def test_file_set_up_empty_name():
    with pytest.raises(EmptyNameError):
        File(file_type="py", size=60)


def test_file_set_up_empty_size():
    with pytest.raises(NoSizeError):
        File(file_type="py", name="albatros")


def test_file_set_up_negative_size():
    with pytest.raises(NegativeSizeError):
        File(file_type="py", name="albatros", size=-100)


def test_file_set_up_no_type():
    with pytest.raises(NoTypeError):
        File(name="albatros", size=100, parent=None)


def test_file_set_up_file_parent():
    file = File(file_type="py", size=60, name="bociek")
    with pytest.raises(ParentIsAFileError):
        File(file_type="py", size=60, name="albatros", parent=file)


def test_file_str():
    albatros = File(file_type="py", size=60, name="albatros")
    assert str(albatros) == "albatros.py (60B)"


def test_file_eq():
    albatros = File(file_type="py", size=60, name="albatros")
    assert albatros == File(file_type="py", size=60, name="albatros")


def test_folder_set_up():
    folder = Folder(name="Główny")
    assert folder.list_of_files == []
    assert folder.name == 'Główny'
    albatros = File(file_type="py", size=60, name="albatros")
    koczkodan = File(file_type="py", size=50, name="koczkodan")
    folder2 = Folder("Poboczny", [albatros, koczkodan], parent=folder)
    assert folder2.list_of_files == [albatros, koczkodan]
    assert folder2.name == 'Poboczny'
    assert folder2.parent == folder


def test_folder_set_up_empty_name():
    with pytest.raises(EmptyNameError):
        Folder()


def test_folder_str():
    folder = Folder(name="Główny")
    assert str(folder) == "Folder: Główny"


def test_add_to_folder():
    folder = Folder(name="Główny")
    albatros = File(file_type="py", size=60, name="albatros")
    folder.add_to_folder(albatros)
    assert folder.list_of_files == [albatros]
    koczkodan = File(file_type="py", size=50, name="koczkodan")
    folder2 = Folder(name="Poboczny", list_of_files=[albatros, koczkodan])
    folder.add_to_folder(folder2)
    assert folder.list_of_files == [albatros, folder2]


def test_get_from_folder():
    folder = Folder(name="Główny")
    albatros = File(file_type="py", size=60, name="albatros")
    folder.add_to_folder(albatros)
    assert folder.get_from_folder("albatros") == albatros


def test_add_to_folder_no_file():
    folder = Folder(name="Główny")
    with pytest.raises(NoFileError):
        folder.add_to_folder()


def test_remove_from_folder():
    folder = Folder(name="Główny")
    albatros = File(file_type="py", size=60, name="albatros")
    folder.add_to_folder(albatros)
    koczkodan = File(file_type="py", size=50, name="koczkodan")
    folder2 = Folder(name="Poboczny", list_of_files=[albatros, koczkodan])
    folder.add_to_folder(folder2)
    folder.remove_from_folder(albatros)
    assert folder.list_of_files == [folder2]
    folder.remove_from_folder(folder2)
    assert folder.list_of_files == []


def test_remove_from_folder_no_file_to_remove():
    folder = Folder(name="Główny")
    with pytest.raises(NoFileError):
        folder.remove_from_folder()


def test_remove_from_folder_no_such_file():
    folder = Folder(name="Główny")
    albatros = File(file_type="py", size=60, name="albatros")
    folder.add_to_folder(albatros)
    koczkodan = File(file_type="py", size=50, name="koczkodan")
    folder2 = Folder(name="Poboczny", list_of_files=[albatros, koczkodan])
    folder.add_to_folder(folder2)
    with pytest.raises(FileNotFoundError):
        folder.remove_from_folder(koczkodan)


def test_folder_eq():
    folder = Folder(name="Główny")
    assert folder == Folder(name="Główny")


def test_file_system_set_up():
    file_system = FileSystem()
    folder_root = Folder("root")
    assert file_system.root == folder_root
    assert file_system.current_folder == folder_root


def test_create_file():
    file_sytem = FileSystem()
    file_sytem.create_file("albatros", "py", 60)
    albatros = File(name="albatros", file_type="py", size=60, parent=file_sytem.root)
    assert file_sytem.current_folder.list_of_files == [albatros]


def test_remove_file():
    file_sytem = FileSystem()
    file_sytem.create_file("albatros", "py", 60)
    file_sytem.remove_file(name="albatros", file_type="py", size=60)
    assert file_sytem.current_folder.list_of_files == []


def test_create_folder():
    file_sytem = FileSystem()
    file_sytem.create_folder("albatros")
    folder = Folder("albatros", parent=file_sytem.root)
    assert file_sytem.current_folder.list_of_files == [folder]


def test_remove_folder():
    file_sytem = FileSystem()
    file_sytem.create_folder("albatros")
    file_sytem.remove_folder("albatros")
    assert file_sytem.current_folder.list_of_files == []


def test_change_current_folder():
    file_system = FileSystem()
    file_system.create_folder("morze")
    file_system.change_current_folder("morze")
    assert file_system.current_folder == Folder("morze", parent=file_system.root)


def test_change_current_folder_up():
    file_system = FileSystem()
    file_system.create_folder("morze")
    file_system.change_current_folder("morze")
    assert file_system.current_folder == Folder("morze", parent=file_system.root)
    file_system.change_current_folder("..")
    assert file_system.current_folder == file_system.root


def test_copy_file():
    file_sytem = FileSystem()
    file_sytem.create_file(name="albatros", file_type="py", size=60)
    albatros = File(name="albatros", file_type="py", size=60, parent=file_sytem.root)
    ziemniak = File(name="ziemniak", file_type="py", size=60, parent=file_sytem.root)
    file_sytem.copy_file(new_file_name="ziemniak", original_file_name="albatros")
    assert file_sytem.current_folder.list_of_files == [albatros, ziemniak]


def test_copy_file_not_file():
    file_sytem = FileSystem()
    file_sytem.create_folder("albatros")
    with pytest.raises(FileNotFoundError):
        file_sytem.copy_file(new_file_name="kaczka", original_file_name="albatros")


def test_copy_folder():
    file_sytem = FileSystem()
    file_sytem.create_folder("albatros")
    file_sytem.copy_folder(original_folder_name="albatros", new_folder_name="kaczka")
    albatros = Folder("albatros", parent=file_sytem.root)
    kaczka = Folder(name="kaczka", parent=file_sytem.root)
    assert file_sytem.current_folder.list_of_files == [albatros, kaczka]


def test_copy_folder_not_folder():
    file_sytem = FileSystem()
    file_sytem.create_file(name="albatros", file_type="py", size=60)
    with pytest.raises(FileNotFoundError):
        file_sytem.copy_folder("albatros", new_folder_name="kaczka")


def test_count_files_and_folders():
    file_sytem = FileSystem()
    file_sytem.create_file(name="albatros", file_type="py", size=60)
    odp = "Ilość folderów w poddrzewie wynosi 0 a plików 1"
    assert file_sytem.count_files_and_folders() == odp
    file_sytem.create_folder(name="kasztan")
    odp = "Ilość folderów w poddrzewie wynosi 1 a plików 1"
    assert file_sytem.count_files_and_folders() == odp
    file_sytem.change_current_folder("kasztan")
    odp = "Ilość folderów w poddrzewie wynosi 0 a plików 0"
    assert file_sytem.current_folder.list_of_files == []
    assert file_sytem.count_files_and_folders() == odp
    file_sytem.create_folder("niespodzianka")
    file_sytem.change_current_folder("..")
    odp = "Ilość folderów w poddrzewie wynosi 2 a plików 1"
    assert file_sytem.count_files_and_folders() == odp
    file_sytem.change_current_folder("kasztan")
    file_sytem.create_file(name="albatross", file_type="py", size=60)
    file_sytem.change_current_folder("..")
    odp = "Ilość folderów w poddrzewie wynosi 2 a plików 2"
    assert file_sytem.count_files_and_folders() == odp


def test_count_size():
    file_sytem = FileSystem()
    file_sytem.create_file(name="albatros", file_type="py", size=60)
    odp = "Wielkość plików w poddrzewie wynosi łącznie 60B"
    assert file_sytem.count_size() == odp
    file_sytem.create_file(name="kaszalot", file_type='txt', size=1500)
    odp = "Wielkość plików w poddrzewie wynosi łącznie 1560B"
    assert file_sytem.count_size() == odp
    file_sytem.create_folder("banan")
    file_sytem.change_current_folder("banan")
    file_sytem.create_file(name="ziomek", file_type="py", size=100)
    odp = "Wielkość plików w poddrzewie wynosi łącznie 100B"
    assert file_sytem.count_size() == odp
    file_sytem.change_current_folder("..")
    odp = "Wielkość plików w poddrzewie wynosi łącznie 1660B"
    assert file_sytem.count_size() == odp
