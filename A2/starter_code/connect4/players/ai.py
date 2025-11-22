import random
from time import sleep
import numpy as np
from typing import List, Tuple, Dict
from connect4.utils import get_pts, get_valid_actions, Integer


C1 = 20
C2 = 3
C3 = 3

K1 = 3

endFrac = 0.85
midFrac = 0.35

# class Node: #Node is a class that represents a node in the Expectimax tree
#     def __init__(self, state: np.ndarray, player: Integer, parent=None):
#         self.state = state
#         self.player = player
#         self.parent = parent
#         self.children = []
#         self.actions = get_valid_actions(state)
#         self.expectedvalue = 0
    
#     def set_Children(self):
#         for action in self.actions:
#             self.children.append(Node(self.state, self.player, self))
#             self.children[-1].state[action] = self.player
#             self.children[-1].player = 3-self.player
#             self.children.parent = self

#     def set_ExpectedValue(self):
#         if self.actions == []:
#             self.expectedvalue = get_pts(self.state, 1) - get_pts(self.state, 2)
#         elif self.children == []:
#             self.set_Children()
#             self.expectedvalue = sum([child.expectedvalue for child in self.children])/len(self.children)

#         else:
#             for child in self.children:
#                 child.set_ExpectedValue()
#             self.expectedvalue = sum([child.expectedvalue for child in self.children])/len(self.children)


class AIPlayer:
    def __init__(self, player_number: int, time: int):
        """
        :param player_number: Current player number
        :param time: Time per move (seconds)
        """
        self.player_number = player_number
        self.type = 'ai'
        self.player_string = 'Player {}:ai'.format(player_number)
        self.time = time
        # Do the rest of your implementation here
    
    def count(self,board):
        count = 0
        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col] != 0:
                    count += 1
        return count/len(board)/len(board[0])

    def get_row(self,board,col):
        rows = len(board)
        row_num = -1
        for i in range(0,rows):
            if(board[i][col] == 0):
                row_num = i
        return row_num

    def sigmoid(self, x):
        return 1 / (1 + np.exp(-x))

    def heuristicStart(self,board, num_popout):
        score_part = (get_pts(self.player_number,board) - get_pts(3 - self.player_number,board))/max(1,get_pts(self.player_number,board))
        pop_out_part =  (num_popout[self.player_number].get_int())

        # return self.sigmoid(score_part) + C1*self.sigmoid(pop_out_part)
        return score_part + C1*pop_out_part

        # print("score_part: ", score_part , "\npop_out_part: ", pop_out_part, "\n")

    def columnFill(self, board, player):
        newBoard = np.copy(board)
        for col in range(len(newBoard[0])):
            row = self.get_row(newBoard, col)
            if(newBoard[row][col] == 0):
                newBoard[row][col] = player
        
        return newBoard

    def heuristicMid(self,board, num_popout):
        # score_part = (get_pts(self.player_number,board) - 2*get_pts(3 - self.player_number,board))
        # pop_out_part =  (num_popout[self.player_number].get_int())
        # # print("score_part: ", score_part , "\npop_out_part: ", pop_out_part, "\n")
        # # return self.sigmoid(score_part) + C2*self.sigmoid(pop_out_part)
        # print(score_part, C2*pop_out_part)
        board1 = self.columnFill(board, self.player_number)
        board2 = self.columnFill(board, 3 - self.player_number)
        score_part = get_pts(self.player_number, board1) - get_pts(3-self.player_number,board2)

        return score_part

    def heuristicEnd(self,board, num_popout):
        # score_part = (get_pts(self.player_number,board) - 2*get_pts(3 - self.player_number,board))/max(1,get_pts(self.player_number,board))
        # pop_out_part =  num_popout[self.player_number].get_int()
        # # print("score_part: ", score_part , "\npop_out_part: ", pop_out_part, "\n")
        # # return self.sigmoid(score_part) + C3*self.sigmoid(pop_out_part)
        # return score_part + C3*pop_out_part
        board1 = self.columnFill(board, self.player_number)
        board2 = self.columnFill(board, 3 - self.player_number)
        score_part = get_pts(self.player_number, board1) - get_pts(3-self.player_number,board2)

        return score_part
    
    def expectedminValueOfState(self, state, level, k):
        board, num_popout = state
        actions = get_valid_actions(1,state)
        
        

        p = len(actions)
        expectedValue = []
        whereInMatch = self.count(board)
        if(p == 0 or level >= k):
            # print(whereInMatch)
            if(whereInMatch < midFrac):
                return (-1, self.heuristicStart(board, num_popout))
            elif(whereInMatch > endFrac):
                return (-1, self.heuristicEnd(board, num_popout))
            else:
                return (-1, self.heuristicMid(board, num_popout))
            # return (-1,self.heuristic(board,num_popout)) #return the heuristic value of the state

        for action in actions:
            if(action[1] == True and whereInMatch < midFrac):
                expectedValue.append(-990)
                continue

            level += 1
            i = self.get_row(board,action[0])

            if(action[1] == False):
                board[i][action[0]] = self.player_number
                
                # Here we find the expected value of the move played by random agent.
                # We find the expected value of the move by finding the expected value of the state after the move.

                actions_random_agent = get_valid_actions(3-self.player_number,(board,num_popout))
                p_random_agent = len(actions_random_agent)
                expectedValue_random_agent = []
                if(p_random_agent == 0 or level >= k):
                    whereInMatch = self.count(board)
                    # print(whereInMatch)
                    if(whereInMatch < midFrac):
                        expectedValue_random_agent.append(self.heuristicStart(board, num_popout))
                    elif(whereInMatch > endFrac):
                        expectedValue_random_agent.append(self.heuristicEnd(board, num_popout))
                    else:
                        expectedValue_random_agent.append(self.heuristicMid(board, num_popout))
                 
                else:
                    for action_random_agent in actions_random_agent:
                        j = self.get_row(board,action_random_agent[0])

                        if(action_random_agent[1] == False):
                            board[j][action_random_agent[0]] = 3 - self.player_number
                            _, tmp = self.expectedminValueOfState((board,num_popout),level+1,k)
                            expectedValue_random_agent.append(tmp)
                            board[j][action_random_agent[0]] = 0

                        else:
                            rows = len(board)
                            last_pos_2 = board[rows-1][action_random_agent[0]]
                            for row in reversed(range(1,rows)):
                                board[row][action_random_agent[0]] = board[row-1][action_random_agent[0]]
                            board[0][action_random_agent[0]] = 0

                            num_popout[3 - self.player_number].decrement()
                            _, tmp = self.expectedminValueOfState((board,num_popout),level+1,k)
                            expectedValue_random_agent.append(tmp)
                            num_popout[3 - self.player_number].increment()
                            for row in range(0,rows-1):
                                board[row][action_random_agent[0]] = board[row+1][action_random_agent[0]]
                            board[rows-1][action_random_agent[0]] = last_pos_2
                board[i][action[0]] = 0
                
            else:
                rows = len(board)
                last_pos_1 = board[rows-1][action[0]]
                if(board[rows-2][action[0]] == 0):
                    expectedValue.append(0)
                    continue

                for row in reversed(range(1,rows)):
                    board[row][action[0]] = board[row-1][action[0]]
                board[0][action[0]] = 0
                num_popout[self.player_number].decrement()

                actions_random_agent = get_valid_actions(3 - self.player_number,(board,num_popout))
                p_random_agent = len(actions_random_agent)
                expectedValue_random_agent = []
                if(p_random_agent == 0 or level >= k):
                    whereInMatch = self.count(board)
                    # print(whereInMatch)
                    if(whereInMatch < midFrac):
                        expectedValue_random_agent.append(self.heuristicStart(board, num_popout))
                    elif(whereInMatch > endFrac):
                        expectedValue_random_agent.append(self.heuristicEnd(board, num_popout))
                    else:
                        expectedValue_random_agent.append(self.heuristicMid(board, num_popout))

                    # expectedValue_random_agent.append(self.heuristic(board,num_popout))
                else:
                    for action_random_agent in actions_random_agent:
                        j = self.get_row(board,action_random_agent[0])

                        if(action_random_agent[1] == False):
                            board[j][action_random_agent[0]] = 3 - self.player_number
                            _, tmp = self.expectedminValueOfState((board,num_popout),level+1,k)
                            expectedValue_random_agent.append(tmp)
                            board[j][action_random_agent[0]] = 0

                        else:
                            rows = len(board)
                            last_pos_2 = board[rows-1][action_random_agent[0]]
                            for row in reversed(range(1,rows)):
                                board[row][action_random_agent[0]] = board[row-1][action_random_agent[0]]
                            board[0][action_random_agent[0]] = 0

                            num_popout[3 - self.player_number].decrement()
                            _, tmp = self.expectedminValueOfState((board,num_popout),level+1,k)
                            expectedValue_random_agent.append(tmp)
                            num_popout[3 - self.player_number].increment()
                            for row in range(0,rows-1):
                                board[row][action_random_agent[0]] = board[row+1][action_random_agent[0]]
                            board[rows-1][action_random_agent[0]] = last_pos_2

                num_popout[self.player_number].increment()
                for row in range(0,rows-1):
                    board[row][action[0]] = board[row+1][action[0]]
                board[rows-1][action[0]] = last_pos_1

            level -= 1

            if(len(expectedValue_random_agent) < K1):
                expectedValue.append(sum(expectedValue_random_agent)/len(expectedValue_random_agent))
            else:
                expectedValue_random_agent.sort()
                expectedValue.append(sum(expectedValue_random_agent[0:K1]) / K1)

        expectimaxAction = actions[np.argmax(expectedValue)]
        return expectimaxAction, sum(expectedValue)/len(expectedValue)

    def expectedValueOfState(self, state, level, k):
        board, num_popout = state
        actions = get_valid_actions(1,state)

        p = len(actions)
        expectedValue = []
        whereInMatch = self.count(board)
        if(p == 0 or level >= k):
            # print(whereInMatch)
            if(whereInMatch < midFrac):
                return (-1, self.heuristicStart(board, num_popout))
            elif(whereInMatch > endFrac):
                return (-1, self.heuristicEnd(board, num_popout))
            else:
                return (-1, self.heuristicMid(board, num_popout))
            # return (-1,self.heuristic(board,num_popout)) #return the heuristic value of the state

        for action in actions:
            if(action[1] == True and whereInMatch < midFrac):
                expectedValue.append(0)
                continue

            level += 1
            i = self.get_row(board,action[0])

            if(action[1] == False):
                board[i][action[0]] = self.player_number
                
                # Here we find the expected value of the move played by random agent.
                # We find the expected value of the move by finding the expected value of the state after the move.

                actions_random_agent = get_valid_actions(3-self.player_number,(board,num_popout))
                p_random_agent = len(actions_random_agent)
                expectedValue_random_agent = []
                if(p_random_agent == 0 or level >= k):
                    whereInMatch = self.count(board)
                    # print(whereInMatch)
                    if(whereInMatch < midFrac):
                        expectedValue_random_agent.append(self.heuristicStart(board, num_popout))
                    elif(whereInMatch > endFrac):
                        expectedValue_random_agent.append(self.heuristicEnd(board, num_popout))
                    else:
                        expectedValue_random_agent.append(self.heuristicMid(board, num_popout))

                else:
                    for action_random_agent in actions_random_agent:
                        j = self.get_row(board,action_random_agent[0])

                        if(action_random_agent[1] == False):
                            board[j][action_random_agent[0]] = 3 - self.player_number
                            _, tmp = self.expectedValueOfState((board,num_popout),level+1,k)
                            expectedValue_random_agent.append(tmp)
                            board[j][action_random_agent[0]] = 0

                        else:
                            rows = len(board)
                            last_pos_2 = board[rows-1][action_random_agent[0]]
                            for row in reversed(range(1,rows)):
                                board[row][action_random_agent[0]] = board[row-1][action_random_agent[0]]
                            board[0][action_random_agent[0]] = 0

                            num_popout[3 - self.player_number].decrement()
                            _, tmp = self.expectedValueOfState((board,num_popout),level+1,k)
                            expectedValue_random_agent.append(tmp)
                            num_popout[3 - self.player_number].increment()
                            for row in range(0,rows-1):
                                board[row][action_random_agent[0]] = board[row+1][action_random_agent[0]]
                            board[rows-1][action_random_agent[0]] = last_pos_2
                board[i][action[0]] = 0
                

            else:
                rows = len(board)
                last_pos_1 = board[rows-1][action[0]]
                if(board[rows-2][action[0]] == 0):
                    expectedValue.append(0)
                    continue

                for row in reversed(range(1,rows)):
                    board[row][action[0]] = board[row-1][action[0]]
                board[0][action[0]] = 0
                num_popout[self.player_number].decrement()

                actions_random_agent = get_valid_actions(3 - self.player_number,(board,num_popout))
                p_random_agent = len(actions_random_agent)
                expectedValue_random_agent = []
                if(p_random_agent == 0 or level >= k):
                    whereInMatch = self.count(board)
                    # print(whereInMatch)
                    if(whereInMatch < midFrac):
                        expectedValue_random_agent.append(self.heuristicStart(board, num_popout))
                    elif(whereInMatch > endFrac):
                        expectedValue_random_agent.append(self.heuristicEnd(board, num_popout))
                    else:
                        expectedValue_random_agent.append(self.heuristicMid(board, num_popout))

                    # expectedValue_random_agent.append(self.heuristic(board,num_popout))
                else:
                    for action_random_agent in actions_random_agent:
                        j = self.get_row(board,action_random_agent[0])

                        if(action_random_agent[1] == False):
                            board[j][action_random_agent[0]] = 3 - self.player_number
                            _, tmp = self.expectedValueOfState((board,num_popout),level+1,k)
                            expectedValue_random_agent.append(tmp)
                            board[j][action_random_agent[0]] = 0


                        else:
                            rows = len(board)
                            last_pos_2 = board[rows-1][action_random_agent[0]]
                            for row in reversed(range(1,rows)):
                                board[row][action_random_agent[0]] = board[row-1][action_random_agent[0]]
                            board[0][action_random_agent[0]] = 0

                            num_popout[3 - self.player_number].decrement()
                            _, tmp = self.expectedValueOfState((board,num_popout),level+1,k)
                            expectedValue_random_agent.append(tmp)
                            num_popout[3 - self.player_number].increment()
                            for row in range(0,rows-1):
                                board[row][action_random_agent[0]] = board[row+1][action_random_agent[0]]
                            board[rows-1][action_random_agent[0]] = last_pos_2

                num_popout[self.player_number].increment()
                for row in range(0,rows-1):
                    board[row][action[0]] = board[row+1][action[0]]
                board[rows-1][action[0]] = last_pos_1

            level -= 1        
            expectedValue.append(sum(expectedValue_random_agent)/len(expectedValue_random_agent))

        expectimaxAction = actions[np.argmax(expectedValue)]
        # print(sum(expectedValue)/len(expectedValue))
        return expectimaxAction, sum(expectedValue)/len(expectedValue)


    def get_expectimax_move(self, state: Tuple[np.array, Dict[int, Integer]]) -> Tuple[int, bool]:
        """
        Given the current state of the board, return the next move based on
        the Expecti max algorithm.
        This will play against the random player, who chooses any valid move
        with equal probability
        :param state: Contains:
                        1. board
                            - a numpy array containing the state of the board using the following encoding:
                            - the board maintains its same two dimensions
                                - row 0 is the top of the board and so is the last row filled
                            - spaces that are unoccupied are marked as 0
                            - spaces that are occupied by player 1 have a 1 in them
                            - spaces that are occupied by player 2 have a 2 in them
                        2. Dictionary of int to Integer. It will tell the remaining popout moves given a player
        :return: action (0 based index of the column and if it is a popout move)
        """
        
        actions = get_valid_actions(self.player_number, state)

        allPopout = True
        for action in actions:
            if(allPopout == False):
                break

            if(action[1] == False):
                allPopout = False
        
        if(allPopout):
            print('pass')
            sleep(self.time)
            return -1

        action, max_score = self.expectedminValueOfState(state, 0, 3)
        return action
        # raise NotImplementedError('Whoops I don\'t know what to do')

    def get_intelligent_move(self, state: Tuple[np.array, Dict[int, Integer]]) -> Tuple[int, bool]:
        """
        Given the current state of the board, return the next move
        This will play against either itself or a human player
        :param state: Contains:
                        1. board
                            - a numpy array containing the state of the board using the following encoding:
                            - the board maintains its same two dimensions
                                - row 0 is the top of the board and so is the last row filled
                            - spaces that are unoccupied are marked as 0
                            - spaces that are occupied by player 1 have a 1 in them
                            - spaces that are occupied by player 2 have a 2 in them
                        2. Dictionary of int to Integer. It will tell the remaining popout moves given a player
        :return: action (0 based index of the column and if it is a popout move)
        """
    # Do the rest of your implementation here
    # raise NotImplementedError('Whoops I don\'t know what to do')
        if(self.time >= 5 and self.time <= 10):
            action, max_score = self.expectedminValueOfState(state, 0, 3)
        else:
            action, max_score = self.expectedminValueOfState(state, 0, 4)
        return action