#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec 17 23:13:51 2025

@author: zachary
"""

import random
import matplotlib.pyplot as plt
import time

start_time = time.time()


#Constants
board_size = 8

#Generate all positions on the board
positions = [(x, y) for x in range(board_size) for y in range(board_size)]

#Draw gridlines
for i in range(board_size + 1):
    plt.plot([i, i], [0, board_size], color="black")
    plt.plot([0, board_size], [i, i], color="black")

#Label axes with letters and numbers
xaxis = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l"]
for i in range(board_size):
    plt.text(i + 0.38, -0.3, xaxis[i])

yaxis = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
for i in range(board_size):
    plt.text(-0.3, i + 0.38, yaxis[i])
    

#Knight's possible moves
knight_moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]

def complete_knight_tour():
    #Reset visited set and knight's position
    visited = set()
    x, y = random.randint(0, 4), random.randint(0, 4)  #Random starting position
    visited.add((x, y))
    
    xpos = [x + 0.5]
    ypos = [y + 0.5]
    
    while len(visited) < len(positions):
        valid_moves = []
        
        #Check all possible knight moves
        for dx, dy in knight_moves:
            knx, kny = x + dx, y + dy
            
            #Make sure the move is within bounds and not visited
            if (knx, kny) in positions and (knx, kny) not in visited:
                valid_moves.append((knx, kny))
        
        if not valid_moves:  #If there are no valid moves left, return None (failure)
            return None
        
        #Randomly choose one of the valid moves
        x, y = random.choice(valid_moves)
        visited.add((x, y))
        xpos.append(x + 0.5)
        ypos.append(y + 0.5)
        
    if set(visited) == set(positions):   
        print("This is an open knight tour as every positions has been visited exactly once")
    
    return xpos, ypos

#Repeat until a full knight's tour is found
success = False
while not success:
    result = complete_knight_tour()
    if result:
        success = True
        xpos, ypos = result



#Plot the knight's path, start and end positions
plt.plot(xpos, ypos, color="green")
plt.plot(xpos, ypos, 'o', color="green")

if ypos[0] < ypos[1]:
    plt.text(xpos[0]-0.26, ypos[0]-0.25, 'Start', color="blue")
else:
    plt.text(xpos[0]-0.27, ypos[0]+0.15, 'Start', color="blue")
    
plt.plot(xpos[-1], ypos[-1], 'o', color="red")  



plt.gca().set_aspect("equal")
plt.axis('off')
plt.show()

print("Time to find knight's tour %s seconds" % (time.time() - start_time))




