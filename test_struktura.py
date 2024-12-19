from struktura import File, Folder, NoSizeError, NoTypeError, EmptyNameError, NegativeSizeError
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
