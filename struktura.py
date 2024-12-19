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


class Folder():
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


class File():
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


def main():
    _exit = True
    while _exit:
        answear = input("1: Idź w góre po strukturze\n2: Idź w dół po strukturze\n3: Zajmij się folderem\n4: Zajmij się plikiem\n5: Wyświetl strukturę\n6: Zlicz całkowitą liczbę plików\n7: Zlicz całkowitą liczbę folderów\n8: Zlicz całkowity rozmiar pliku w poddrzewie")  # noqa E501
        match answear:
            case 1:
                pass
            case 2:
                pass
            case 3:
                pass
            case 4:
                pass
            case 5:
                pass
            case 6:
                pass
            case 7:
                pass
            case 8:
                pass


if __name__ == "__main__":
    main()
