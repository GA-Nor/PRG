class ScoreTracker:
 
    def __init__(self, scores, bonus):
        self.scores = scores
        self.bonus = bonus
    def show_count(self):
        print("Number of scores:", len(self.scores))
 
    def add_bonus(self):
        return[score + self.bonus for score in self.scores]
    def show_average(self, scores):
        average = sum(scores) / len(scores)
        print(f"Average: {average:.1f}")
 
    def show_passing(self, scores, minimum):
        passing = [score for score in scores if score >= minimum]
 
        print("passing scores:", passing)
     
 
tracker = ScoreTracker([55, 70, 85], 5)
tracker.show_count()
adjusted_scores = tracker.add_bonus()
tracker.show_average(adjusted_scores)
tracker.show_passing(adjusted_scores, 70)
 