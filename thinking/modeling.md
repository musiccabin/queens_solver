# Queens Solver

## Goal

Explore if a machine learning model can learn to solve the LinkedIn Queens puzzle by creating strategies that it consider sensible. We want to explore how the model chooses strategies in problem-solving.

I enjoy playing Queens and find there are multiple strategies when approaching puzzle solving. Some can more more effective than others based on the type of puzzles being solved. I would like to see whether a machine learning model can identify and create puzzle solving strategies, and how it does that.

Through this, I want to see how machine learning models come up with creative thinking strategies.

## Graph Representation

Converting the puzzle problem into a graph, with each node as a block on the puzzle board and edges indicating adjacency of the blocks on the puzzle board.

### Nodes

Each node has props like:

- x, y coordinates
- the color region it belongs to
- whether a queen sits in it

### Edges

Edges connect horizonal, vertical, and diagnol blocks. There are two types of edges:

1. an edge connecting blocks of the same color region (represented by a solid line)
2. an edge connecting blocks of two different color regions (represented by a dashed line)

By tracing along the solid edges, we can track the blocks of a same color region.

### Actions

While solving the puzzle, we can:

- travel within the board
- identify possible queen placement positions
- check whether a queen position violates puzzle rules
- remove queen from a block, if a queen currently sits in it
- add queen to a block, if it's currently unoccupied

## Machine Learning

Hoping to see if I can implement a GNN (Graph Neural Network) and experiment with an RL (Reinforcement Learning) model.

### GNN (Graph Neural Network)

My hope is that each block (i.e. graph node) carries information about itself as well as other relevant information, such as selected useful information about its surrounding blocks, other blocks in the color region it belongs to, etc. Ideally, each node stores a network of information that is useful for immediate puzzle solving, while any irrelevant information is gradually "forgotten" as the irrelevancy increases throughout problem solving.

### RL (Reinforcement Learning)

I want to see if we can help the model recognize and develop effective strategies. A successful strategy is defined by coming up with efficient problem solving approaches that are dependent upon recognized patterns of the puzzle boards. I hope the model will eventually learn to recognize different puzzle patterns and adaptively select or combine strategies based on the given puzzle board's unique structure and regional layout.

My imagined setup:

- State: Current queen coordinates, the color regions they belong to, and available blocks where new queens can be placed
- Action: New queens can be placed on appropriate blocks within limits of game rules. Existing queens can be removed before or after new queens are placed.
- Reward: Actions that minimize both backtracking efforts and total number of queen placement action attempts receive high rewards.
