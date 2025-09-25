def parse(year: int, nums: list[int]):
    for i, num in enumerate(nums):
        if 2 + i <= 12:
            month = 2 + i
        else:
            month = 1
            year += 1
        print(f"{year},{month},{num}")


def parse_from_paste_str(year: int, copied_str: str):
    splitted = copied_str.split()
    if year >= 2011:
        del splitted[11]
    del splitted[10], splitted[3]

    nums = list(map(int, splitted))
    parse(year, nums)
