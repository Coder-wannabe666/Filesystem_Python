class NoTypeError(Exception):
    """
    Exception raised when the file type is not defined.

    Attributes:
        file_type (any): The value that was supposed to be the file type (usually None).
    """
    def __init__(self, file_type):
        super().__init__("Type Cannot be empty")
        self.file_type = file_type


class NoSizeError(Exception):
    """
    Exception raised when the file size is not defined.

    Attributes:
        size (any): The value that was supposed to be the file size (usually None).
    """
    def __init__(self, size):
        super().__init__("Size Cannot be empty")
        self.size = size


class NegativeSizeError(Exception):
    """
    Exception raised when the file size is negative.

    Attributes:
        size (int): The negative size value.
    """
    def __init__(self, size):
        super().__init__("Size Cannot be negative")
        self.size = size


class EmptyNameError(Exception):
    """
    Exception raised when the file or folder name is empty.

    Attributes:
        name (str): The empty name.
    """
    def __init__(self, name):
        super().__init__("Name cannot be empty")
        self.name = name


class NoFileError(Exception):
    """
    Exception raised when an operation requires a file but none is provided.

    Attributes:
        file (any): The value that was supposed to be a file (usually None).
    """
    def __init__(self, file):
        super().__init__("File cannot be empty")
        self.file = file


class ParentIsAFileError(Exception):
    """
    Exception raised when attempting to set a file as the parent of a folder.

    Attributes:
        parent (File): The file object that was given as a parent.
    """
    def __init__(self, parent):
        super().__init__("parent canoot be a file")
        self.parent = parent


class NotAFileError(Exception):
    """
    Exception raised when a file was expected, but a folder was provided.

    Attributes:
        file (any): The object that is not a file.
    """
    def __init__(self, file):
        super().__init__("This is not a File")
        self.file = file


class NotAFolderError(Exception):
    """
    Exception raised when a folder was expected, but a file was provided.

    Attributes:
        folder (any): The object that is not a folder.
    """
    def __init__(self, folder):
        super().__init__("This is not a Folder")
        self.folder = folder


class Folder():
    """
    Class representing a folder in the file system.

    Attributes:
        _name (str): The name of the folder.
        _list_of_files (list): A list of files and folders contained within this folder.
        _parent (Folder): The parent folder.

    Methods:
        add_to_folder(file): Adds a file or folder to this folder.
        ancestor_chain(): Returns a list of parent folders.
        remove_from_folder(file_name): Removes a file or folder from this folder.
        get_from_folder(name): Retrieves a file or folder by name.
        __eq__(other): Compares two folders for content and structure equality.
        __str__(): Returns a string representation of the folder.
    """
    def __init__(self, name=None, list_of_files=None, parent=None):
        if not list_of_files:
            self._list_of_files = []
        else:
            self._list_of_files = list_of_files
        if not name:
            raise EmptyNameError(name)
        else:
            self._name = name
        if isinstance(parent, File):
            raise ParentIsAFileError(parent)
        self._parent = parent

    @property
    def list_of_files(self):
        """Returns the list of files and folders in this folder."""
        return self._list_of_files

    @property
    def name(self):
        """Returns the name of the folder."""
        return self._name

    @property
    def parent(self):
        """Returns the parent folder."""
        return self._parent

    def __str__(self):
        """Returns a string representation of the folder."""
        return f"Folder: {self.name}"

    def add_to_folder(self, file=None):
        """
        Adds a file or folder to the current folder.

        Args:
            file (File or Folder): The file or folder object to add.

        Raises:
            NoFileError: If the 'file' argument is None.
            ValueError: If attempting to add a folder
            to itself or create a circular reference.
        """
        if not file:
            raise NoFileError(file)
        elif isinstance(file, Folder) and file is self:
            raise ValueError("Cannot add a folder to itself.")
        elif isinstance(file, Folder) and file in self.ancestor_chain():
            raise ValueError("Cannot create a circular reference.")
        else:
            self.list_of_files.append(file)

    def ancestor_chain(self):
        """Returns a list of all ancestor folders."""
        chain = []
        parent = self.parent
        while parent:
            chain.append(parent)
            parent = parent.parent
        return chain

    def remove_from_folder(self, file_name=None):
        """
        Removes a file or folder from this folder by name.

        Args:
            file_name (str): The name of the file or folder to remove.

        Raises:
            NoFileError: If the 'file_name' argument is None.
            FileNotFoundError: If the file or folder is not found.
        """
        if not file_name:
            raise NoFileError(file_name)
        else:
            if self.get_from_folder(file_name) is not None:
                self.list_of_files.remove(self.get_from_folder(file_name))
            else:
                raise FileNotFoundError("File not found in a list")

    def get_from_folder(self, name):
        """
        Retrieves a file or folder by name.

        Args:
            name (str): The name of the file or folder to retrieve.

        Raises:
            NoFileError: If the 'name' argument is None.

        Returns:
            File or Folder or None: The file or folder object, or None if not found.
        """
        if not name:
            raise NoFileError(name)
        for file in self.list_of_files:
            if file.name == name:
                return file
        else:
            return None

    def __eq__(self, other):
        """
        Compares two folders for content and structure equality.

        This method checks if two folders have the same name,
        contain the same files and folders (recursively), and have the same parent.
        It handles circular references to prevent infinite recursion.

        Args:
            other (Folder): The folder to compare with.

        Returns:
            bool: True if the folders are equal, False otherwise.
        """
        if isinstance(other, Folder):
            visited = set()
            return self._compare_folders(self, other, visited)
        return False

    def _compare_folders(self, folder1, folder2, visited):
        """
        Helper function for folder comparison to handle circular references.

        This recursive function compares two folders and their contents. It uses a set
        to keep track of visited folder pairs to prevent infinite recursion in case of
        circular references.

        Args:
            folder1 (Folder): The first folder to compare.
            folder2 (Folder): The second folder to compare.
            visited (set): A set of visited folder pairs (tuples of folder IDs).

        Returns:
            bool: True if the folders are equal, False otherwise.
        """
        if (id(folder1), id(folder2)) in visited:
            return True

        visited.add((id(folder1), id(folder2)))

        len_of_folder1 = len(folder1.list_of_files)
        len_of_folder2 = len(folder2.list_of_files)
        if folder1.name != folder2.name or len_of_folder1 != len_of_folder2:
            return False

        for item1, item2 in zip(folder1.list_of_files, folder2.list_of_files):
            if isinstance(item1, Folder) and isinstance(item2, Folder):
                if not self._compare_folders(item1, item2, visited):
                    return False
            elif item1 != item2:
                return False

        return (folder1.parent is folder2.parent or
                (folder1.parent and folder2.parent
                and folder1.parent.name == folder2.parent.name))


class File():
    """
    Class representing a file in the file system.

    Attributes:
        _file_type (str): The file type (e.g., "txt", "pdf", "py").
        _size (int): The file size in bytes.
        _name (str): The file name.
        _parent (Folder): The parent folder.

    Methods:
        __str__(): Returns a string representation of the file.
        __eq__(other): Compares two files for equality.
    """
    def __init__(self, file_type=None, size=None, name=None, parent=None):
        if not file_type:
            raise NoTypeError(file_type)
        else:
            self._file_type = file_type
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
        if isinstance(parent, File):
            raise ParentIsAFileError(parent)
        self._parent = parent

    @property
    def file_type(self):
        """Returns the file type."""
        return self._file_type

    @property
    def size(self):
        """Returns the file size."""
        return self._size

    @property
    def name(self):
        """Returns the file name."""
        return self._name

    @property
    def parent(self):
        """Returns the file parent."""
        return self._parent

    def __str__(self):
        """Returns a string representation of the file."""
        return f"{self.name}.{self.file_type} ({self.size}B)"

    def __eq__(self, other):
        """
        Compares two files for equality.

        This method checks if two files have the same name, size, type, and parent.

        Args:
            other (File): The file to compare with.

        Returns:
            bool: True if the files are equal, False otherwise.
        """
        if isinstance(other, File):
            return (self.name == other.name and
                    self.size == other.size and
                    self.file_type == other.file_type and
                    (self.parent is other.parent or
                    (self.parent and other.parent and
                    self.parent.name == other.parent.name)))
        return False


class FileSystem():
    """
    Class managing the file system structure.

    Attributes:
        _root (Folder): The root folder of the file system.
        _current_folder (Folder): The currently selected folder.

    Methods:
        create_folder(name): Creates a new folder.
        remove_folder(name): Removes a folder.
        create_file(name, file_type, size): Creates a new file.
        remove_file(name): Removes a file.
        change_current_folder(folder_name): Changes the current folder.
        copy_file(new_file_name, original_file_name): Copies a file.
        copy_folder(original_folder_name, new_folder_name): Copies a folder.
        count_files_and_folders(): Counts files and folders in a subtree.
        count_size(): Counts the total size of files in a subtree.
        tree(): Prints the file system tree structure.
    """
    def __init__(self):
        self._root = Folder("root")
        self._current_folder = self._root

    @property
    def root(self):
        """Returns the root folder."""
        return self._root

    @property
    def current_folder(self):
        """Returns the current folder."""
        return self._current_folder

    @current_folder.setter
    def current_folder(self, folder):
        """Sets the current folder."""
        self._current_folder = folder

    def create_folder(self, name):
        """
        Creates a new folder in the current folder.

        Args:
            name (str): The name of the new folder.
        """
        try:
            if self.current_folder.get_from_folder(name) is None:
                folder = Folder(name=name, parent=self.current_folder)
                self.current_folder.add_to_folder(folder)
        except (FileNotFoundError, EmptyNameError, NoFileError) as e:
            print(e)

    def remove_folder(self, name):
        """
        Removes a folder from the current folder.

        Args:
            name (str): The name of the folder to remove.

        Raises:
            NotAFolderError: If the item to remove is not a folder.
        """
        try:
            if self.current_folder.get_from_folder(name) is not None:
                if isinstance(self.current_folder.get_from_folder(name), Folder):
                    self.current_folder.remove_from_folder(name)
                else:
                    raise NotAFolderError(name)
        except (FileNotFoundError, EmptyNameError, NoFileError) as e:
            print(e)

    def create_file(self, name, file_type, size):
        """
        Creates a new file in the current folder.

        Args:
            name (str): The name of the new file.
            file_type (str): The type of the new file.
            size (int): The size of the new file in bytes.
        """
        try:
            if self.current_folder.get_from_folder(name) is None:
                file = File(file_type, size, name, self.current_folder)
                self.current_folder.add_to_folder(file)
        except (FileNotFoundError, EmptyNameError,
                NegativeSizeError, NoSizeError, NoTypeError, NoFileError) as e:
            print(e)

    def remove_file(self, name):
        """
        Removes a file from the current folder.

        Args:
            name (str): The name of the file to remove.

        Raises:
            NotAFileError: If the item to remove is not a file.
        """
        try:
            if self.current_folder.get_from_folder(name) is not None:
                if isinstance(self.current_folder.get_from_folder(name), File):
                    self.current_folder.remove_from_folder(name)
                else:
                    raise NotAFileError(name)
        except (FileNotFoundError, EmptyNameError, NegativeSizeError,
                NoSizeError, NoTypeError, NoFileError) as e:
            print(e)

    def change_current_folder(self, folder_name):
        """
        Changes the current folder.

        Args:
            folder_name (str): The name of the folder to change to, or ".." to go up.
        """
        if folder_name == "..":
            if self.current_folder.parent is not None:
                self.current_folder = self.current_folder.parent
            else:
                self.current_folder = self.root
        else:
            folder = self.current_folder.get_from_folder(folder_name)
            if isinstance(folder, Folder):
                self.current_folder = folder
            else:
                print(f"Folder '{folder_name}' nie istnieje.\n")

    def copy_file(self, new_file_name, original_file_name):
        """
        Copies a file to the current folder.

        Args:
            new_file_name (str): The name of the new file.
            original_file_name (str): The name of the file to copy.

        Raises:
            FileNotFoundError: If the original file does not exist.
        """
        if self.current_folder.get_from_folder(original_file_name) is not None:
            original_file = self.current_folder.get_from_folder(original_file_name)
            if not isinstance(original_file, File):
                raise FileNotFoundError(f"Plik '{original_file_name}' nie istnieje.")
            new_type = original_file.file_type
            new_size = original_file.size
            new_parent = original_file.parent
            new_file = File(new_type, new_size, new_file_name, new_parent)
            self.current_folder.add_to_folder(new_file)

    def copy_folder(self, original_folder_name, new_folder_name):
        """
        Copies a folder to the current folder.

        Args:
            original_folder_name (str): The name of the folder to copy.
            new_folder_name (str): The name of the copied folder.

        Raises:
            FileNotFoundError: If the original folder does not exist.
        """
        original_folder = self.current_folder.get_from_folder(original_folder_name)
        if not isinstance(original_folder, Folder):
            raise FileNotFoundError(f"Folder '{original_folder_name}' nie istnieje.")

        def clone_folder(folder, parent, visited=None):
            """
            Recursively clones a folder and its contents.

            This function creates a deep copy of a folder, including all its files
            and subfolders. It uses a set to detect and handle circular references.

            Args:
                folder (Folder): The folder to clone.
                parent (Folder): The parent folder for the cloned folder.
                visited (set, optional): A set of visited folders to prevent
                infinite recursion. Defaults to None.

            Returns:
                Folder or None: The cloned folder, or None if a
                circular reference is detected.
            """
            if visited is None:
                visited = set()
            if id(folder) in visited:
                return None
            visited.add(id(folder))
            new_folder = Folder(name=folder.name, parent=parent)
            for item in folder.list_of_files:
                if isinstance(item, File):
                    new_file = File(item.file_type, item.size, item.name, new_folder)
                    new_folder.add_to_folder(new_file)
                elif isinstance(item, Folder):
                    sub_folder = clone_folder(item, new_folder, visited)
                    new_folder.add_to_folder(sub_folder)
            return new_folder

        copied_folder = clone_folder(original_folder, self.current_folder)
        copied_folder._name = new_folder_name
        self.current_folder.add_to_folder(copied_folder)

    def count_files_and_folders(self):
        """
        Counts the number of files and folders in the current subtree.

        Returns:
            str: A formatted string showing the number of folders and files.
        """
        def count_all_files_and_folders_recursive(folder, visited=None):
            """
            Recursively counts files and folders within a given folder.

            This function traverses the folder structure and counts the number of files
            and folders. It uses a set to keep track of visited folders to prevent
            infinite recursion in case of circular references.

            Args:
                folder (Folder): The folder to start counting from.
                visited (set, optional): A set to track visited
                folders. Defaults to None.

            Returns:
                tuple: A tuple containing the number of files and the number of folders.
            """
            if visited is None:
                visited = set()
            if id(folder) in visited:
                return 0, 0
            visited.add(id(folder))
            files_count = 0
            folders_count = 0
            for item in folder.list_of_files:
                if isinstance(item, File):
                    files_count += 1
                elif isinstance(item, Folder):
                    folders_count += 1
                    counted = count_all_files_and_folders_recursive(item, visited)
                    sub_files, sub_folders = counted
                    files_count += sub_files
                    folders_count += sub_folders
            return files_count, folders_count
        counter = count_all_files_and_folders_recursive(self.current_folder)
        counter = list(counter)
        files_count = counter[0]
        folders_count = counter[1]
        a = folders_count
        b = files_count
        return f"Ilość folderów w poddrzewie wynosi {a} a plików {b}"

    def count_size(self):
        """
        Counts the total size of files in the current subtree.

        Returns:
            str: A formatted string showing the total size in bytes.
        """
        def count_all_files_and_folders_recursive(folder, visited=None):
            """
            Recursively calculates the total size of files within a given folder.

            This function traverses the folder structure and
            sums the sizes of all files.
            It uses a set to keep track of visited folders to prevent infinite recursion
            in case of circular references.

            Args:
                folder (Folder): The folder to start counting from.
                visited (set, optional): A set to track visited folders.
                Defaults to None.

            Returns:
                int: The total size of files in bytes.
            """
            if visited is None:
                visited = set()
            if id(folder) in visited:
                return 0
            total_size = 0
            for item in folder.list_of_files:
                if isinstance(item, File):
                    total_size += item.size
                elif isinstance(item, Folder):
                    sub_size = count_all_files_and_folders_recursive(item, visited)
                    total_size += sub_size
            return total_size
        total_size = count_all_files_and_folders_recursive(self.current_folder)
        return f"Wielkość plików w poddrzewie wynosi łącznie {total_size}B"

    def tree(self):
        """
        Prints the file system tree structure starting from the current folder.

        Returns:
            str: An empty string (used to avoid printing
              None from the recursive function).
        """
        print(self.current_folder.name)

        def print_tree(folder, indent=4, prefix="", visited=None):
            """
            Recursively prints the file system tree structure.

            This function traverses the folder structure and prints it in a
            tree-like format.
            It uses a set to detect and handle circular references, preventing
            infinite recursion.

            Args:
                folder (Folder): The current folder to print.
                indent (int, optional): The indentation level. Defaults to 4.
                prefix (str, optional): The prefix for the current line. Defaults to "".
                visited (set, optional): A set of visited folders. Defaults to None.
            """
            if visited is None:
                visited = set()
            if id(folder) in visited:
                print(f"{prefix}└── [Circular reference detected]")
                return
            visited.add(id(folder))
            for index, item in enumerate(folder.list_of_files):
                if index < (len(folder.list_of_files) - 1):
                    connector = "├── "
                else:
                    connector = "└── "
                line = f"{prefix}{connector}{item}"
                print(line)
                if isinstance(item, Folder):
                    if index < (len(folder.list_of_files) - 1):
                        new_prefix = prefix + "│   "
                    else:
                        new_prefix = prefix + "    "
                    print_tree(item, indent + 4, new_prefix, visited)

        print_tree(self.current_folder)
        return ""


def main():
    """
    Main function of the file system program.

    This function provides a command-line interface for
    interacting with the file system.
    It allows the user to create, remove, copy files and folders,
    navigate the file system,
    display the tree structure, and count the
    number and size of files and folders.
    """
    file_system = FileSystem()
    _exit = True
    while _exit:
        print("Co chcesz zrobić?\n")
        ans1 = "1: Idź w góre po strukturze.\n"
        ans2 = "2: Idź w dół po strukturze.\n"
        ans3 = "3: Zajmij się folderem.\n"
        ans4 = "4: Zajmij się plikiem.\n"
        ans5 = "5: Wyświetl strukturę.\n"
        ans6 = "6: Zlicz całkowitą liczbę plików i folderów w poddrzewie.\n"
        ans7 = "7: Zlicz całkowity rozmiar plików w poddrzewie.\n"
        ans8 = "8: Wyjdź z programu.\n"
        answear = input(f"{ans1}{ans2}{ans3}{ans4}{ans5}{ans6}{ans7}{ans8}")
        match answear:
            case '1':
                file_system.change_current_folder("..")
            case '2':
                more_than_0_folders = False
                for item in file_system.current_folder.list_of_files:
                    if isinstance(item, Folder):
                        print(item)
                        more_than_0_folders = True
                if not more_than_0_folders:
                    print("\nNie ma folderu po którym można pójść w dół\n")
                else:
                    try:
                        ask = "\npo którym folderze chcesz pójść w dół struktury?\n"
                        folder = input(ask)
                        file_system.change_current_folder(folder)
                    except NoFileError as e:
                        print(e)
            case '3':
                print("Co chcesz zrobić?\n")
                ans1 = "1: Dodaj folder\n"
                ans2 = "2: Usuń folder\n"
                ans3 = "3: Kopiuj folder\n"
                answear = input(f"{ans1}{ans2}{ans3}")
                print("\nObecne foldery:")
                more_than_0_folders = False
                for item in file_system.current_folder.list_of_files:
                    if isinstance(item, Folder):
                        print(item)
                        more_than_0_folders = True
                match answear:
                    case '1':
                        try:
                            folder_name = input("\nJak chcesz nazwać folder?: ")
                            while (file_system.current_folder
                                   .get_from_folder(folder_name) is not None):
                                print("\nMusi to być nazwa inna"
                                      " od nazwy istniejącego folderu")
                                folder_name = input("\nPodaj nową nazwę: ")
                            file_system.create_folder(folder_name)
                        except (FileNotFoundError, EmptyNameError, NoFileError) as e:
                            print(e)
                    case '2':
                        try:
                            if not more_than_0_folders:
                                print("\nNie ma folderu który by można było usunąć\n")
                            else:
                                folder = input("\nJaki folder chcesz usunąć?: ")
                                if (file_system.current_folder
                                    .get_from_folder(folder) is None):
                                    print("\nNie ma takiego folderu")
                                else:
                                    file_system.remove_folder(str(folder))
                        except (NotAFolderError, FileNotFoundError,
                                 EmptyNameError, NoFileError) as e:
                            print(e)
                    case '3':
                        try:
                            if not more_than_0_folders:
                                print("\nNie ma folderu który"
                                      " by można było skopiować\n")
                            else:
                                folder = input("\nJaki folder chcesz skopiować?: ")
                                if (file_system.current_folder
                                    .get_from_folder(folder) is None):
                                    print("\nNie ma takiego folderu")
                                else:
                                    folder_name = input("\nPod jaką nazwą"
                                                        " go zapiszesz?: ")
                                    while (file_system.current_folder
                                           .get_from_folder(folder_name) is not None):
                                        print("\nMusi to być nazwa inna"
                                              " od nazwy istniejącego folderu")
                                        folder_name = input("\nPodaj nową nazwę: ")
                                    file_system.copy_folder(folder, folder_name)
                        except (FileNotFoundError, EmptyNameError, NoFileError) as e:
                            print(e)
                    case _:
                        print("\nNie istnieje taka możliwość\n")
            case '4':
                print("Co chcesz zrobić?\n")
                ans1 = "1: Dodaj plik\n"
                ans2 = "2: Usuń plik\n"
                ans3 = "3: Kopiuj plik\n"
                answear = input(f"{ans1}{ans2}{ans3}")
                print("\nObecne pliki:")
                more_than_0_files = False
                for item in file_system.current_folder.list_of_files:
                    if isinstance(item, File):
                        print(item)
                        more_than_0_files = True
                match answear:
                    case '1':
                        try:
                            file_name = input("\nJak chcesz nazwać plik?: ")
                            while (file_system.current_folder
                                   .get_from_folder(file_name) is not None):
                                print("\nMusi to być nazwa inna"
                                      " od nazwy istniejącego pliku")
                                file_name = input("\nPodaj nową nazwę: ")
                            file_size = input("\nPodaj wielkość pliku w B: ")
                            file_type = input("\nPodaj typ pliku: ")
                            file_size = int(file_size)
                            file_system.create_file(file_name, file_type, file_size)
                        except (FileNotFoundError, EmptyNameError,
                                ValueError, NegativeSizeError,
                                NoSizeError, NoTypeError, NoFileError) as e:
                            print(e)
                    case '2':
                        try:
                            if not more_than_0_files:
                                print("\nNie ma pliku który by można było usunąć\n")
                            else:
                                file = input("\nO jakiej nazwie plik chcesz usunąć?: ")
                                if (file_system.current_folder
                                    .get_from_folder(file) is None):
                                    print("\nNie ma takiego pliku")
                                else:
                                    file_system.remove_file(file)
                        except (NotAFileError, FileNotFoundError,
                                EmptyNameError, ValueError,
                                NegativeSizeError, NoSizeError,
                                NoTypeError, NoFileError) as e:
                            print(e)
                    case '3':
                        try:
                            if not more_than_0_files:
                                print("\nNie ma pliku który by można było skopiować\n")
                            else:
                                file = input("\nJaki plik chcesz skopiować?: ")
                                if (file_system.current_folder
                                    .get_from_folder(file) is None):
                                    print("\nNie ma takiego pliku")
                                else:
                                    file_name = input("\nPod jaką nazwą"
                                                      " go zapiszesz?: ")
                                    while (file_system.current_folder
                                           .get_from_folder(file_name) is not None):
                                        print("\nMusi to być nazwa inna"
                                              " od nazwy istniejącego pliku")
                                        file_name = input("\nPodaj nową nazwę: ")
                                    file_system.copy_file(file_name, file)
                        except (FileNotFoundError, EmptyNameError,
                                ValueError, NegativeSizeError,
                                NoSizeError, NoTypeError, NoFileError) as e:
                            print(e)
                    case _:
                        print("\nNie istnieje taka możliwość\n")
            case '5':
                print(file_system.tree())
            case '6':
                print(file_system.count_files_and_folders())
            case '7':
                print(file_system.count_size())
            case '8':
                _exit = False
            case _:
                print("\nNie istnieje taka możliwość\n")


if __name__ == "__main__":
    main()
