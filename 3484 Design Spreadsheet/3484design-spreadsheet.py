from collections import defaultdict

class Spreadsheet:
    def __init__(self, rows: int):
        self.rows = rows
        self.sheet = defaultdict(dict)

    def _parse_cell(self, cell: str):
        col = cell[0]
        row = int(cell[1:]) - 1
        return col, row

    def _value(self, token: str) -> int:
        if token.isdigit():
            return int(token)
        col, row = self._parse_cell(token)
        return self.sheet.get(col, {}).get(row, 0)

    def setCell(self, cell: str, value: int) -> None:
        col, row = self._parse_cell(cell)
        self.sheet[col][row] = value

    def resetCell(self, cell: str) -> None:
        col, row = self._parse_cell(cell)
        if row in self.sheet.get(col, {}):
            del self.sheet[col][row]

    def getValue(self, formula: str) -> int:
        left, right = formula[1:].split("+")
        return self._value(left) + self._value(right)
