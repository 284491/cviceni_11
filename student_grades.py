class StudentsGrades:
    def __init__(self, scores):
        self.scores = scores

    def get_by_index(self, index):
        return self.scores[index]

    def count(self):
        return len(self.scores)

    def get_grade(self,index):
        body=self.get_by_index(index)
        if  body >=90:
            return "A"
        elif body>=80 and body <90:
            return "B"
        elif body >=70 and body <80:
            return "C"
        elif body >=60 and body <70:
            return 'd'
        elif body >= 50 and body < 60:
            return 'e'
        else:
            return 'f'
    def find(self, body):
        index_s=[]
        for i in range (len (self.scores)):
            if self.scores [i] == body:
               index_s.append(i)
        return index_s

    def get_sorted(self):
        scores = list(self.scores)
        for i in range(len(scores)):
            for y in range(len(scores) - 1):
                if scores[y] > scores[y + 1]:
                    scores[y], scores[y + 1] = scores[y + 1], scores[y]
        return scores





def main():
    results = StudentsGrades([85, 42, 91, 67, 50, 73, 100, 38, 58])
    print(results.count())
    for i in range (results.count()):
        body=results.get_by_index(i)
        znamka=results.get_grade(i)
        print(f"Student{i}: {body} points - {znamka}")

    #print(results.get_grade(2))
    print(results.find(100))
    print(results.get_sorted())
    #print(results.scores)



if __name__ == "__main__":
    main()




#results = StudentsGrades([85, 42, 91, 67, 50, 73, 100, 38, 58])

#print(results.count())          # 9
#print(results.get_by_index(2))  # 91
#print(results.scores)           # [85, 42, 91, 67, 50, 73, 100, 38, 58]
