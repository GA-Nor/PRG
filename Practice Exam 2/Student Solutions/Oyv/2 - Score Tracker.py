"""
SCORE TRACKER

Create a class called ScoreTracker in a file called score_tracker.py.
When an object is created, it should store a list of scores and a bonus.
You may assume the list contains at least one score.

The class should have four methods:

- show_count(): print the number of scores.
- add_bonus(): return a new list with the bonus added to each score.
  Do not change the original list.
- show_average(scores): print the average of the given scores to one
  decimal place.
- show_passing(scores, minimum): print a list of the given scores that
  are greater than or equal to minimum.

Use the code below to test your class.

EXPECTED OUTPUT:
Number of scores: 3
Average: 75.0
Passing scores: [75, 90]
"""
#

from score_tracker import ScoreTracker

tracker = ScoreTracker([55, 70, 85], 5)
tracker.show_count()
adjusted_scores = tracker.add_bonus()
print(adjusted_scores)
tracker.show_average(adjusted_scores)
tracker.show_passing(adjusted_scores, 70)
