# Assignment 1: Spell Checker using Local Search

---

##  Group Members

* **Atharv Dabli** - 2020CS10328
* **Chetan Gaikwad** - 2020CS10335

---

## Our Algorithm (Assignment 1)

This assignment addresses a problem where the **goal state (the corrected sentence)** is the solution itself, and finding the explicit path to this goal is not necessary. The challenge lies in navigating a vast search space efficiently.

### Search Space Analysis

We can conceptualize the problem as a **search tree** where the root is the initial given state (the misspelled string).

* **Node Representation:** Each node is a sentence state (string).
* **Branching Factor:** The number of children for any given string is extremely large. If we consider all possible single-character corrections across the entire sentence, the number of immediate successors is:
    $$
    \sum_{\text{char } j} (\text{number of correct replacement characters for } j)
    $$
    For a 100-character sentence, this could easily result in $\mathbf{300-500}$ children, leading to huge memory requirements for standard tree search algorithms.

Given the nature of the problem and the massive search space, **Local Search** is a suitable approach. Our implementation focuses on optimizing one word at a time, allowing for more aggressive changes in a word (up to 2 characters) in a single step.

### Local Search Algorithm Implementation

We have implemented a local search algorithm that iteratively refines the sentence by focusing on one word at a time.

1.  **Level-wise Optimization (Word Focus):** On each iteration (conceptual "level" of the search), we only optimize a single word in the sentence. We explore its neighborhood by considering words that differ by one or two characters.

2.  **One-Character Difference Exploration:** For the $i^{\text{th}}$ word, we enumerate all possible neighboring words that have only **one character different** from the current word. The **best-scoring word** among these neighbors is identified using a **cost function** that takes the whole sentence into account.

3.  **Two-Character Difference Exploration:** To account for words with potentially more than one character error, we also explore neighbors that have **two characters different** from the current word.
    * The **best word** for the current step is chosen as the one with the lowest cost among the:
        * Original word
        * Best 1-character different word
        * Best 2-character different word

    * *Note:* The algorithm may need to run multiple iterations to correct words with more than two characters wrong.

4.  **Cost Function and Global Context:** The **cost function** is passed the **entire sentence**. This is crucial because the quality of a word correction depends on its context (its neighboring words). By evaluating the whole sentence, the algorithm's output improves with respect to the overall sentence structure and meaning across iterations.

5.  **Handling Multi-Error Words (Future Improvement):** For words with more than 4 errors, a simple fixed number of iterations might not be enough. An optimization could involve maintaining a **visited array** for words where the cost function hasn't changed after two consecutive iterations, skipping further checks for those words. This optimization was **not implemented** in the current version.

6.  **Word Selection for Next Iteration (Maintaining Fidelity):** After the initial iteration, when selecting a word for subsequent refinement, we use the **original word** from the root state and check its cost function against the **updated neighboring words**.
    * This ensures that the decision is based on the list of "correct characters" derived from the original word's context, rather than a potentially biased list derived from an already updated/changed word. This helps in selecting the most suitable word based on the overall (and increasingly corrected) sentence structure.

### Example Walkthrough

**Initial Root Node:** `i an stydling artificial intelligence`

| Level | Current State | Word Optimized | Neighbors Explored | Best Neighbor Found | Next State |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **Root** | `i an stydling artificial intelligence` | | | | |
| **1** | `i an stydling artificial intelligence` | `i` | (e, a, o, u, y, l, h) | `i` (Assuming 'i' is the best word among these single-char changes based on the cost function) | `i an stydling artificial intelligence` |
| **2** | `i an stydling artificial intelligence` | `an` | (en, in, on, un, qn, am, ar, av, ah) | `am` (e.g., if "am" is the best word based on sentence context) | `i am stydling artificial intelligence` |
| **3** | `i am stydling artificial intelligence` | `stydling` | (Explore 1-char and 2-char changes) | $\dots$ | $\dots$ |

* *Note:* This example is illustrative. The actual implementation relies on a **confusion matrix** to limit possible character replacements, which is not reflected in the generic characters shown in the example.

---

# Assignment 2: Expectimax and Minimax Agents

This assignment focuses on implementing search algorithms for an adversarial game setting.

## Expectimax Agent (Against a Random Agent)

For playing against a **Random Agent** (chance player), we implemented the **Expectimax algorithm**. 

1.  **Chance Node Evaluation:** Given a state, the agent finds all valid actions. For each valid action, the resulting state is a **chance node** because the opponent (the random agent) will choose a move randomly. We calculate the **expected value** of this resulting state based on the opponent's random move probabilities.

2.  **Max Node Decision:** When deciding our move (the **MAX node**), we select the action that leads to the child state with the **maximum expected value** (i.e., the best-case outcome considering the opponent's random behavior).

3.  **Search Depth:** The search depth is dynamically set, typically exploring **3-5 depths** or more, depending on the time allotted for the agent's turn.

## ⚔️ Minimax Agent (Against a Good Opponent)

For playing against a "good enough" opponent, we implemented a modified version of **Minimax**.

1.  **Generalizing the Opponent:** We aim to develop a more general AI that performs well against a range of good players, not just a theoretically perfect one.

2.  **Modified MIN Node (Averaging K Best Moves):** Instead of assuming the opponent will always choose the single minimum-utility move (the perfectly optimal move), we assume the opponent is **good**, meaning they will choose from the top *K* best moves.
    * We identify the **best *K*** moves for the opponent (those yielding the lowest utility for us).
    * The value associated with the opponent's MIN node is the **average** of the utilities of these top *K* moves. This average represents the **expected outcome** given that the good opponent selects one of their best moves.
    * We experimented with *K* and found **$K=3$** to yield good results.

3.  **MAX Node Decision:** We then select our move (the **MAX node**) where our chances of achieving a winning or better score (i.e., the maximum expected value from the averaged MIN nodes) is highest.

## ⚖️ Utility / Evaluation Function

The **same utility function** is used for the leaf nodes of both the Expectimax and Minimax search trees. Since the search does not always reach a 'game over' leaf, the utility function serves as a heuristic evaluation:

* **Primary Metric:** The base utility is the **difference between our points and the opponent's points**.
* **Heuristic Experimentation:** We also experimented by incorporating the position and count of **specific coin types (e.g., red and yellow)** on the board into the utility calculation to better estimate the favorability of the frontier state.
