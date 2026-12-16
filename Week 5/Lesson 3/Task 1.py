"""
Student Results Manager

Create a program that stores and reports students' test results. Your program
must use a class to manage a list of results and produce a simple class report.


Create a class named ResultsManager, its constructor must create an empty list for the results.

The class should have the following methods:
   - add_result
       Add a student's name and score to the list only if the score is between 0 and 100
   - get_average
       calculate and return the average score. Return 0 if there are no results.
   - count_passes
       count the number of results with a score of 40 or higher, then return the count.
   - print_report
       print each student's name and score, label each result PASS (40 or higher) or FAIL (below 40). Also print
       the class average and the number of passes.

Store all results, each result must include a student's name and score.
Create a ResultsManager object, add at least four test results, and call print_report() to display the report. Include at least one passing result, one failing result, and one invalid score.


EXAMPLE REPORT FORMAT:
Student Results
---------------
Alex: 72 - PASS
Sam: 45 - FAIL
Taylor: 88 - PASS

Class average: 68.3
Number of passes: 2

YOUR CODE:
"""