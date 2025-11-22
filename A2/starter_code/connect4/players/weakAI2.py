from itertools import count
import random
from xml.dom import minicompat
import numpy as np
from typing import List, Tuple, Dict
from connect4.utils import get_pts, get_valid_actions, Integer

class AIPlayer:
    def _init_(self, player_number: int, time: int):
        """
        :param player_number: Current player number
        :param time: Time per move (seconds)
        """
        self.player_number = player_number
        self.type = 'ai'
        self.player_string = 'Player {}:ai'.format(player_number)
        self.time = time
        self.col = 0
        self.first_move = False
        self.num_move = 0
        # print("initiating AI player")
        # Do the rest of your implementation here

    def get_row(self,board,col):
        rows = len(board)
        row_num = -1
        for i in range(0,rows):
            if(board[i][col] == 0):
                row_num = i

        return row_num

    def count_move(self,state):
        board, _ = state
        count = 0
        for i in range(0,len(board)):
            for j in range(0,len(board[0])):
                if(board[i][j] == self.player_number):
                    count = count + 1
        return count

    def evaluation_func(self,state):
        board, num_popout = state
        count_1_left = 0
        for i in range(0,len(board)):
            for j in range(0,int(len(board[0])/2)):
                if(board[i][j] == 1):
                    count_1_left = count_1_left + 1
        count_1_right = 0
        for i in range(0,len(board)):
            for j in range(int(len(board[0])/2),len(board[0])):
                if(board[i][j] == 1):
                    count_1_right = count_1_right + 1
        
        
        return get_pts(1,board)-1.5*get_pts(2,board) + self.count_move(state) + 15*count_1_left - 2*count_1_right

    def minimax(self,state,player,level,k):
        # print("minimax called")
        board, num_popout = state
        # if(get_pts(1,board) >= 2*get_pts(2,board)):
        #     return (steps,get_pts(1,board))
        # print(board)
        actions = get_valid_actions(player,state)
        if(len(actions) == 0 or level == k):
            # print(level,"points",get_pts(1,board))
            return (None,get_pts(1,board))

        min_ = 1000000
        max_ = -1000000
        min_max_action = (0,False)
        for action in actions:
            i = self.get_row(board,action[0])
            board[i][action[0]] = player
            if(player == 1):
                _,tmp = self.minimax((board,num_popout),2,level+1,k)
                if(tmp >= max_):
                    # print("inside the max")
                    max_ = tmp
                    min_max_action = action
            
            if(player == 2):
                _,tmp = self.minimax((board,num_popout),1,level+1,k)
                if(tmp <= min_):
                    # print("inside the min")
                    min_ = tmp
                    min_max_action = action
            
            board[i][action[0]] = 0
        if(player == 1):
            return (min_max_action,max_)

        return (min_max_action,min_)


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
        board, num_popout = state
        # print(num_popout)
        rows = len(board)
        cols = len(board[0])
        max_pts = get_pts(1,board)
        max_col = 0
        actions = get_valid_actions(1,state)
        # print(actions)
        if(max_pts ==  0):
            return (2,False)
    
        for action in actions:
            i = self.get_row(board,action[0])
            board[i][action[0]] = 1
            if(max_pts < get_pts(1,board)):
                max_pts = get_pts(1,board)
                max_col = action[0]
                # print(max_pts,max_col)
            board[i][action[0]] = 0

        return (max_col,False)
        # raise NotImplementedError('Whoops I don\'t know what to do')
    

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
        # Do the rest of your implementation here
        
        count = self.count_move(state)
        if count <= 5:
            actions = get_valid_actions(self.player_number,state)
            return actions[count - 5]
        # print("state from expectimax",state[0])
        action, max_score = self.minimax(state,1,0,3)
        
        return action
       