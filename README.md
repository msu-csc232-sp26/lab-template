# LABn - Lab Title

_Add a little blurb to motivate the student_

## Background

For more details surrounding ..., see

* Chapter x
* Chapter y

## Objective

Upon successful completion of this assignment, the student will do/learn

* this
* that
* the other thing

## Getting Started

After accepting this assignment with the
provided [GitHub Classroom Assignment link](https://classroom.github.com/a/sGtOPMCC), clone this repository. If you have
cloned the repository from the command line prompt, navigate into the newly created directory

```bash
cd assignment-github-username
```

Next, create a branch named `develop`. Please note: The name of this branch **must** be as specified and will be, to the
grading scripts, case-sensitive.

```bash
git checkout -b develop
```

Make sure you are on the `develop` branch before you get started. Make all your commits on the `develop` branch.

```bash
git status
```

_You may have to type the `q` character to get back to the command line prompt after viewing the status._

## Tasks

### Task 1 -

1. Locate the `TODO: Task 1` in the [include/core.hpp](include/core.hpp) header file.
2. Implement the `printArray` function. Read the comments to understand the proper implementation. When you're ready to
   test its implementation, build and run the `task1` target.
3. When you are satisfied with the results of the task's unit tests, stage, commit, and push your changes to GitHub.

### Task 2 -

1. Locate the `TODO: Task 2` in the [include/core.hpp](include/core.hpp) header file.
2. Implement the `partition` function. Read the comments to understand the parameters. This function should be an
   implementation of the pseudocode shown and discussed above. When you're ready to test its implementation, build and
   run the `task2` target.
3. When you are satisfied with the results of the task's unit tests, stage, commit, and push your changes to GitHub.

### Task 3 -

1. Locate the `TODO: Task 3` in the [include/core.hpp](include/core.hpp) header file.
2. Implement the `quickSort` function. Locate the stub for this function and read the comments to understand the
   parameters. This function should be an implementation of the pseudocode shown and discussed above. When you're ready
   to test its implementation, build and run the `task3` target.
3. When you are satisfied with the results of the task's unit tests, stage, commit, and push your changes to GitHub.

When you have completed your work, commit your changes and push them to GitHub. Ideally, you should make a commit after
completing each task. Use a meaningful commit message, e.g., "Completed task 1."

## Submission Details

Before submitting your assignment, be sure you have pushed all your changes to GitHub. If this is the first time you're
pushing your changes, the push command will look like:

```bash
git push -u origin develop
```

If you've already set up remote tracking (using the `-u origin develop` switch), then all you need to do is type

```bash
git push
```

Once your final changes have been pushed, create a pull request that seeks to merge the changes in your `develop` branch
into your `trunk` branch. When your pull request has been created, submit the URL of your assignment _repository_ (i.e.,
_not_ the URL of the pull request) Blackboard using a Text Submission. Please note: the timestamp of the submission on
Blackboard is used to assess any late penalties if and when warranted, _not_ the date/time you create your pull request.
**No exceptions will be granted for this oversight**.

### Due Date

Your assignment submission is due by the end of your lab period.

### Grading Rubric

This assignment is worth **3 points**.

| Criteria           | Exceeds Expectations         | Meets Expectations                  | Below Expectations                  | Failure                                        |
|--------------------|------------------------------|-------------------------------------|-------------------------------------|------------------------------------------------|
| Pull Request (20%) | Submitted early, correct url | Submitted on-time; correct url      | Incorrect URL                       | No pull request was created or submitted       |
| Code Style (20%)   | Exemplary code style         | Consistent, modern coding style     | Inconsistent coding style           | No style whatsoever or no code changes present |
| Correctness^ (60%) | All unit tests pass          | At least 80% of the unit tests pass | At least 60% of the unit tests pass | Less than 50% of the unit tests pass           |

^ _The Google Test unit runner will calculate the correctness points based purely on the fraction of tests passed_.

### Late Penalty

* In the first 24-hour period following the due date, this lab will be penalized 0.6 point meaning the grading starts at
  2.4 (out of 3 total possible) points.
* In the second 24-hour period following the due date, this lab will be penalized 1.2 points meaning the grading starts
  at 1.8 (out of 3 total possible) points.
* After 48 hours, the assignment will not be graded and thus earns no points, i.e., 0 out of 3 possible points.

## Disclaimer & Fair Use Statement

This repository may contain copyrighted material, the use of which may not have been specifically authorized by the
copyright owner. This material is available in an effort to explain issues relevant to the course or to illustrate the
use and benefits of an educational tool. The material contained in this repository is distributed without profit for
research and educational purposes. Only small portions of the original work are being used and those could not be used
to easily duplicate the original work.
