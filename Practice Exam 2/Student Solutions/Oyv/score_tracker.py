
class ScoreTracker:
    def __init__(self, scores = [], bonus = 0):
        self.scores = scores
        self.bonus = bonus

    def show_count(self):
        # Prints the number of scores

        print(f"Number of scores: {len(self.scores)}")
        return

    def add_bonus(self):
        # Returns a new list with bonus added to each score
        adjustedScores = []
        for i in range(len(self.scores)):
            adjustedScores.append(self.scores[i]+self.bonus)
        
        return adjustedScores
 
    def show_average(self, scores):
        # Prints the average of the given scores to one decimal place

        totalScores = sum(scores)
        average = totalScores / len(scores)
        print(f"Average: {average}")

    def show_passing(self, scores, minimum):
        # prints a list of the given scores that are greater than or equal to minimum

        passedScores = []
        for i in range(len((scores))):
            if scores[i] >= minimum:
                passedScores.append(scores[i])
        print(f"Passing scores: {passedScores}")