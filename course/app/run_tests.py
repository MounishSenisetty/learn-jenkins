"""Run the tests and also write a JUnit XML report (Jenkins can read it).

Usage: python run_tests.py [report-file]   (default: test-results/results.xml)
"""
import os
import sys
import time
import unittest
import xml.etree.ElementTree as ET


class Recorder(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.cases = []  # (name, seconds, problem-or-None)
        self._t = 0.0

    def startTest(self, test):
        self._t = time.time()
        super().startTest(test)

    def _record(self, test, problem=None):
        self.cases.append((test.id(), time.time() - self._t, problem))

    def addSuccess(self, test):
        super().addSuccess(test)
        self._record(test)

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self._record(test, self._exc_info_to_string(err, test))

    def addError(self, test, err):
        super().addError(test, err)
        self._record(test, self._exc_info_to_string(err, test))


def main():
    report = sys.argv[1] if len(sys.argv) > 1 else os.path.join("test-results", "results.xml")
    suite = unittest.defaultTestLoader.discover(".")
    runner = unittest.TextTestRunner(verbosity=2, resultclass=Recorder)
    result = runner.run(suite)
    if not result.cases:
        print("ERROR: no tests were found. Are test files named test_*.py?")
        return 1
    bad = sum(1 for c in result.cases if c[2])
    root = ET.Element("testsuite", name="calc", tests=str(len(result.cases)), failures=str(bad))
    for name, secs, problem in result.cases:
        case = ET.SubElement(root, "testcase", classname=name.rsplit(".", 1)[0],
                             name=name.rsplit(".", 1)[1], time="%.3f" % secs)
        if problem:
            ET.SubElement(case, "failure", message="test failed").text = problem
    os.makedirs(os.path.dirname(report) or ".", exist_ok=True)
    ET.ElementTree(root).write(report, encoding="utf-8", xml_declaration=True)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())
