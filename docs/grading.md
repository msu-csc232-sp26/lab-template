# Manually Generating a Grade Report

The commands executed by the GitHub autograder workflow can also be executed locally.

```shell
cmake -S . -B build
cmake --build build -j 2
ctest --test-dir build --parallel 2 --output-junit tests.xml
python3 scripts/grade.py
```
