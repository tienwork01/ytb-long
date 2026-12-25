import json
from dataclasses import asdict, dataclass


@dataclass
class Result:
    check: str
    status: str
    measured: object
    expected: object
    tolerance: object
    detail: str = ""


def result(check, measured, expected, tolerance, passed, detail=""):
    if measured is None:
        status = "INCONCLUSIVE"
    else:
        status = "PASS" if passed else "FAIL"
    return Result(check, status, measured, expected, tolerance, detail)


def write_report(path, results):
    with open(path, "w", encoding="utf-8") as output:
        json.dump([asdict(item) for item in results], output, indent=2)


def exit_code(results):
    if any(item.status == "FAIL" for item in results):
        return 1
    if any(item.status == "INCONCLUSIVE" for item in results):
        return 2
    return 0
