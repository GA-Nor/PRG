class ScoreTracker:
    def __init__(self, score, bonus):
        self.score = score
        self.bonus = bonus

    def add_points(self, points):
        self.score += points

    def add_bonus(self):
        return [score + self.bonus for score in self.score]

    def show_count(self):
        print("Number of scores: " + str(len(self.score)))

    def show_average(self, scores):
        average = sum(scores) / len(scores)
        print("Average: {:.1f}".format(average))

    def show_passing(self, scores, minimum):
        passing_scores = [score for score in scores if score >= minimum]
        print("Passing scores: " + str(passing_scores))


tracker = ScoreTracker([55, 70, 85], 5)
tracker.show_count()
adjusted_scores = tracker.add_bonus()
tracker.show_average(adjusted_scores)
tracker.show_passing(adjusted_scores, 70)