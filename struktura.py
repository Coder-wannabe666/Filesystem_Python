class NoTypeError(Exception):
    def __init__(self, type):
        super().__init__("Type Cannot be empty")
        self.type = type


class NoSizeError(Exception):
    def __init__(self, size):
        super().__init__("Size Cannot be empty")
        self.size = size


class NegativeSizeError(Exception):
    def __init__(self, size):
        super().__init__("Size Cannot be negative")
        self.size = size


class EmptyNameError(Exception):
    def __init__(self, name):
        super().__init__("Name cannot be empty")
        self.name = name


class NoFileError(Exception):
    def __init__(self, file):
        super().__init__("File cannot be empty")
        self.file = file


class Folder():
    """
    Class Folder contains attributes:
    :param name: folder's name, default is None
    :type name: str
    :param list_of_files: list of files under folder, default is None
    :type list_of_files: list
    """
    def __init__(self, name=None, list_of_files=None):
        if not list_of_files:
            self._list_of_files = []
        else:
            self._list_of_files = list_of_files
        if not name:
            raise EmptyNameError(name)
        else:
            self._name = name

    @property
    def list_of_files(self):
        return self._list_of_files

    @property
    def name(self):
        return self._name

    def __str__(self):
        return f"Folder: {self.name}"

    def add_to_folder(self, file=None):
        if not file:
            raise NoFileError(file)
        else:
            self.list_of_files.append(file)

    def remove_from_folder(self, file=None):
        if not file:
            raise NoFileError(file)
        else:
            if file in self.list_of_files:
                self.list_of_files.remove(file)
            else:
                raise FileNotFoundError("File not found in a list")

    def __eq__(self, other):
        if isinstance(other, Folder):
            return self.name == other.name and self.list_of_files == other.list_of_files
        return False


class File():
    """
    Class File contains attributes:
    :param name: file's name, default is None
    :type name: str
    :param size: size of file, default is None
    :type size: int
    :param type: file's type, default is None
    :type type: str
    """
    def __init__(self, type=None, size=None, name=None):
        if not type:
            raise NoTypeError(type)
        else:
            self._type = type
        if not size:
            raise NoSizeError(size)
        elif size < 0:
            raise NegativeSizeError(size)
        else:
            self._size = size
        if not name:
            raise EmptyNameError(name)
        else:
            self._name = name

    @property
    def type(self):
        return self._type

    @property
    def size(self):
        return self._size

    @property
    def name(self):
        return self._name

    def __str__(self):
        return f"{self.name}.{self.type} ({self.size}B)"

    def __eq__(self, other):
        if isinstance(other, File):
            return self.name == other.name and self.size == other.size and self.type == other.type
        return False


class FileSystem():
    """
    Class FileSystem contains attributes:
    :param root: File system root
    :type root: class Folder
    :param current_folder: current folder the system is in, default is None
    :type current_folder: class Folder
    """
    def __init__(self):
        self._root = Folder("root")
        self._current_folder = self._root

    @property
    def root(self):
        return self._root

    @property
    def current_folder(self):
        return self._current_folder


def main():
    _exit = True
    while _exit:
        answear = input("1: Idź w góre po strukturze\n2: Idź w dół po strukturze\n3: Zajmij się folderem\n4: Zajmij się plikiem\n5: Wyświetl strukturę\n6: Zlicz całkowitą liczbę plików\n7: Zlicz całkowitą liczbę folderów\n8: Zlicz całkowity rozmiar pliku w poddrzewie\n9: Wyjdź z programu\n")  # noqa E501
        match answear:
            case '1':
                pass
            case '2':
                pass
            case '3':
                pass
            case '4':
                pass
            case '5':
                pass
            case '6':
                pass
            case '7':
                pass
            case '8':
                pass
            case '9':
                _exit = False
            case _:
                print("Nie istnieje taka możliwość")


if __name__ == "__main__":
    main()
