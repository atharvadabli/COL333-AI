# def minimax(self,state,player,level,k):
#         # print("minimax called")
#         board, num_popout = state
#         # if(get_pts(1,board) >= 2*get_pts(2,board)):
#         #     return (steps,get_pts(1,board))
#         # print(board)
#         actions = get_valid_actions(player,state)
#         if(len(actions) == 0 or level == k):
#             # print(level,"points",get_pts(1,board))
#             return (-1,get_pts(1,board)-get_pts(2,board))

#         min_ = 1000000
#         max_ = -1000000
#         min_max_action = (0,False)
#         for action in actions:
#             i = self.get_row(board,action[0])
#             board[i][action[0]] = player
#             if(player == 1):
#                 _,tmp = self.minimax((board,num_popout),2,level+1,k)
#                 if(tmp >= max_):
#                     # print("inside the max")
#                     max_ = tmp
#                     min_max_action = action
            
#             if(player == 2):
#                 _,tmp = self.minimax((board,num_popout),1,level+1,k)
#                 if(tmp <= min_):
#                     # print("inside the min")
#                     min_ = tmp
#                     min_max_action = action
            
#             board[i][action[0]] = 0
#         if(player == 1):
#             return (min_max_action,max_)

#         return (min_max_action,min_)

#     def expectedValueOfState(self, state, player, level, k):
#         board, num_popout = state
#         actions = get_valid_actions(player,state)

#         p = len(actions)
#         expectedValue = []
#         if(p == 0 or level == k):
#             return self.heuristic(board,num_popout) #return the heuristic value of the state

#         for action in actions:
#             i = self.get_row(board,action[0])
#             board[i][action[0]] = player
#             if(player == 1):
#                 _, tmp = self.expectedValueOfState((board,num_popout),2,level+1,k)
#                 expectedValue.append(tmp)
#             if(player == 2):
#                 _, tmp = self.expectedValueOfState((board,num_popout),2,level+1,k)
#                 expectedValue.append(tmp)

#             board[i][action[0]] = 0
#         if(player == 1):
#             expectimaxAction = actions[np.argmax(expectedValue)]
#             return expectimaxAction, max(expectedValue)
#         return sum(expectedValue)/p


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
