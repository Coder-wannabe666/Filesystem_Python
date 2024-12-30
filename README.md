Autor: Bartłomiej Chojnowski

Celem projektu jest skonstruowanie prostego systemu plików o strukturze drzewiastej.
W ramach tej struktury znajdują się foldery oraz pliki
Program umożliwia tworzenie/usuwanie/kopiowanie folderów i plików
Przechodzenie po strukturze drzewiastej
Wyświetlanie struktury drzewiastej
Podgląd plików
Pliki mają określony typ oraz rozmiar
Program umożliwia zliczenie liczby plików, folderów oraz całkowitego rozmiaru pliku w danym poddrzewie.

Klasa NoTypeError:
    Wywołuje wyjątek kiedy typ pliku nie jest podany

Klasa NoSizeError:
    Wywołuje wyjątek kiedy wielkość pliku nie jest podana

Klasa NegativeSizeError:
    Wywołuje wyjątek kiedy wielkość pliku jest ujemna

Klasa EmptyNameError:
    Wywołuje wyjątek kiedy nazwa pliku lub folderu jest pusta

Klasa NoFileError:
    Wywołuje wyjątek kiedy jakaś operacja wymaga podanego pliku a żaden nie został podany

Klasa ParentIsAFileError:
    Wywołuje wyjątek kiedy parentem jest obiekt klasy File

Klasa NotAFileError:
    Wywołuje wyjątek kiedy program spodziewał sie pliku a dostał na wejsciu folder

Klasa NotAFolderError:
    Wywołuje wyjątek kiedy program spodziewał sie folderu a dostał na wejsciu plik

Klasa Folder:
    Klasa tworząca folder w systemie plików

    Każda instacja klasy zawiera takie atrybuty jak:
        lista plików pod tym folderem
        jego parent
        jego nazwa

    Klasa zawiera możliwości:
        dodania oraz usuniecia z jej listy plików rzeczy
        Porównania róznych folderów
        jego reprezentacja tekstowa
        uzyskania z niego konkretnego elementu
        uzyskania łancucha jego przodków

Klasa File:
    Klasa tworząca plik w systemie plików

    Każda instancja klasy zawiera takie atrybuty jak:
        Typ pliku
        Jego wielkość
        Jego nazwę
        Jego parenta

    Klasa zawiera możliwości:
        porównania 2 plików
        jego reprezentacji tekstowej

Klasa FileSystem:
    Klasa odpowiadająca za system plików

    Każda instancja klasy zawiera takie atrybuty jak:
        root

    Klasa zawiera możliwości:
        stworzenia folderu w systemie plików
        usunięcia folderu w systemie plików
        stworzenia pliku w systemie plików
        usunięcia pliku w systemie plików
        skopiowania folderu w systemie plików
        skopiowania pliku w systemie plików
        Pójścia w góre po strukturze
        Pójścia w dół po strukturze
        Policzenia liczby plików i folderów w danym poddrzewie
        Policzenia sumy wagi plików w danym poddrzewie
        Wyświetlenia poddrzewa

Instrukcja Użytkownika:

Refleksja:
