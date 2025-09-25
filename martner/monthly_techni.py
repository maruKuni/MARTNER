from dataclasses import dataclass
import openpyxl

# パース開始セル
term_row_start = 8
term_row_stop = 25

# 2025/08時点での最終行，カラム
term_column_stop = 26
last_column_stop_row = 17

# 平均人員数・稼働率の行が入るので適宜スキップ
skip_rows = [11, 15, 16, 20, 21, 25]
# 途中で１期当たりのカラム数が変わるので暫定でハードコード
columns = [5, 7, 9, 11, 14, 17, 20, 23, 26]


@dataclass
class MonthlyTechnitians:
    year: int
    month: int
    num: int

    def __repr__(self) -> str:
        return f"{self.year},{self.month},{self.num}"


def increment_ym(year: int, month: int):
    next_month, next_year = (year, month + 1) if month != 12 else (year + 1, 1)
    return next_month, next_year


def write_results(results: list[MonthlyTechnitians]):
    with open("resource/monthly.csv", "w") as f:
        f.write("year,month,num\n")
        f.writelines("\n".join(map(str, results)))


def main():
    sheet = openpyxl.load_workbook("resource/JP_2163.xlsx")["稼働率・月末技術者数"]

    results: list[MonthlyTechnitians] = []
    year = 2017
    month = 2
    print(year)
    for column in columns:
        stop_row = term_row_stop if column != term_column_stop else last_column_stop_row
        for row in range(term_row_start, stop_row + 1):
            if row in skip_rows:
                continue

            num_tech = sheet.cell(row, column).value
            print(row, num_tech)
            assert isinstance(num_tech, int)

            results.append(MonthlyTechnitians(year, month, num_tech))

            year, month = increment_ym(year, month)

    write_results(results)


if __name__ == "__main__":
    main()
