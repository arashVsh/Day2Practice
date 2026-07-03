def report_is_safe(report: list[int]) -> bool:
    if len(report) < 2:
        return True
    first_difference: int = report[1] - report[0]
    for index in range(len(report) - 1):
        current_difference = report[index + 1] - report[index]
        if (
            current_difference * first_difference < 0
            or abs(current_difference) < 1
            or abs(current_difference) > 3
        ):
            return False
    return True


def main():
    reports: list[list[int]] = [
        [7, 6, 4, 2, 1],
        [1, 2, 7, 8, 9],
        [9, 7, 6, 2, 1],
        [1, 3, 2, 4, 5],
        [8, 6, 4, 4, 1],
        [1, 3, 6, 7, 9],
    ]

    safe_counts = 0
    for report in reports:
        if report_is_safe(report):
            safe_counts += 1
    print(f"{safe_counts} reports are safe.")


if __name__ == "__main__":
    main()
