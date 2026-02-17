# pylint: disable=missing-docstring

def sudoku_validator(grid):
    # 1. SATIR KONTROLÜ
    for row in grid:
        if not is_valid_group(row):
            return False

    # 2. SÜTUN KONTROLÜ
    for col_index in range(9):
        # Her sütundaki elemanları yeni bir liste yapıyoruz
        column = [grid[row_index][col_index] for row_index in range(9)]
        if not is_valid_group(column):
            return False

    # 3. 3x3 KARE (BLOCK) KONTROLÜ
    # 0, 3, 6 indekslerinden başlayarak karelerin sol üst köşelerini buluyoruz
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            block = []
            for i in range(3):
                for j in range(3):
                    block.append(grid[r + i][c + j])
            
            if not is_valid_group(block):
                return False

    # Eğer tüm kontrollerden geçtiyse grid geçerlidir
    return True

def is_valid_group(group):
    """
    9 elemanlı bir listenin 1'den 9'a kadar tüm rakamları 
    eksiksiz ve tekrarsız içerip içermediğini kontrol eder.
    """
    return sorted(group) == [1, 2, 3, 4, 5, 6, 7, 8, 9]