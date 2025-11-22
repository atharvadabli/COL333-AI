class SentenceCorrector(object):
    def __init__(self, cost_fn, conf_matrix):
        self.conf_matrix = conf_matrix
        self.cost_fn = cost_fn
        self.corr = {}
        self.best_state = None

    def correct_matrix(self):
        for char in range(26):
            self.corr[chr(ord('a') + char)] = []
        for key in list(self.conf_matrix.keys()):
            values = self.conf_matrix.get(key)
            for val in values:
                if self.corr.get(val) == None:
                    self.corr[val] = [key]
                else:
                    self.corr[val].append(key)

    def newVsBest(self, listOfWord, newWord, bestWord, i, n):
        if(i==0):
                newPart = newWord + " " + " ".join(listOfWord[1:])
                oldPart = bestWord + " " + " ".join(listOfWord[1:])
                if(self.cost_fn(newPart) < self.cost_fn(oldPart)):
                    bestWord = newWord

        elif(i==n-1):
            newPart =  " ".join(listOfWord[:n-1]) + " " + newWord
            oldPart =  " ".join(listOfWord[:n-1]) + " " + bestWord

            if(self.cost_fn(newPart) < self.cost_fn(oldPart)):
                bestWord = newWord

        else:
            newPart = " ".join(listOfWord[:i]) +  " " + newWord + " " + " ".join(listOfWord[i+1:])
            oldPart = " ".join(listOfWord[:i]) +  " " + bestWord + " " + " ".join(listOfWord[i+1:])
            if(self.cost_fn(newPart) < self.cost_fn(oldPart)):
                bestWord = newWord
        return bestWord
    
    def search(self, start_state):
        """
        :param start_state: str Input string with spelling errors
        """
        self.correct_matrix()
        self.best_state = start_state
        curr_state = start_state

        listOfWord = start_state.split(" ")
        n = len(listOfWord)
        iterations = 10
        transitionCharacter = start_state.split(" ")


        for y in range(iterations):
            for i in range(n):
                # For each word in the list of words,
                listOfWord = curr_state.split(" ")
                bestWord = transitionCharacter[i]

                for j in range(len(listOfWord[i])):
                    # For each character in the chosen word, find all the characters it can be :
                    correct_chars = self.corr.get(transitionCharacter[i][j])

                    for k in range(len(correct_chars)):
                        newWord = transitionCharacter[i]
                        newWord = newWord[:j]  + correct_chars[k] + newWord[j+1:] #newWord Calculated.
                        bestWord = self.newVsBest(listOfWord, newWord, bestWord, i, n)
                        

                listOfWord = curr_state.split(" ")
                bestWorddouble = transitionCharacter[i]

                if(len(listOfWord[i]) > 1):
                    for x in range(len(listOfWord[i])):
                        correct_char1 = self.corr.get(transitionCharacter[i][x])
                        #Change this character.
                        for z in range(len(correct_char1)):
                            newWord1 = transitionCharacter[i]
                            newWord1 = newWord1[:x] + correct_char1[z] + newWord1[x+1:] #First Character Changed Here.

                            for l in range(x+1, len(listOfWord[i])): #Choosing second character :
                                correct_char2 = self.corr.get(transitionCharacter[i][l])
                                for m in range(len(correct_char2)):
                                    newWord2 = newWord1
                                    newWord2 = newWord2[:l] + correct_char2[m] + newWord2[l+1:]
                                    bestWorddouble = self.newVsBest(listOfWord, newWord2, bestWorddouble, i, n)

                    listOfWord[i] = bestWord
                    curr_state = ' '.join(listOfWord)

                    listOfWord[i] = bestWorddouble
                    curr_state2 = ' '.join(listOfWord)

                    self.best_state = curr_state if (self.cost_fn(curr_state) < self.cost_fn(curr_state2)) else curr_state2
                    curr_state = self.best_state

        print(self.best_state, file=open("data/output.txt", "a"))
        