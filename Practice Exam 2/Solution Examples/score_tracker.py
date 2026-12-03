class ScoreTracker:
    def __init__(self, scores, bonus):
        self.scores = scores
        self.bonus = bonus

    def show_count(self):
        print("Number of scores:", len(self.scores))

    def add_bonus(self):
        adjusted_scores = []
        for score in self.scores:
            adjusted_scores.append(score + self.bonus)
        return adjusted_scores

    def show_average(self, scores):
        average = sum(scores) / len(scores)
        print(f"Average: {average:.1f}")

    def show_passing(self, scores, minimum):
        passing_scores = []
        for score in scores:
            if score >= minimum:
                passing_scores.append(score)
        print("Passing scores:", passing_scores)
