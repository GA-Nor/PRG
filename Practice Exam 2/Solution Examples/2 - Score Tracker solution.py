"""Example solution for the Score Tracker task."""

from score_tracker import ScoreTracker

tracker = ScoreTracker([55, 70, 85], 5)
tracker.show_count()
adjusted_scores = tracker.add_bonus()
tracker.show_average(adjusted_scores)
tracker.show_passing(adjusted_scores, 70)
