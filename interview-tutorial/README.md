# Coding interview tutorial

94 problems, each with a moving picture that works through real numbers, one line to remember, and a tested Python solution. It covers the Blind 75 (NeetCode version) plus 19 original problems written for this tutorial.

**M** marks the 28 to do first when a timed online coding screen is coming up.

## How to use it

1. Watch the picture once.
2. Say the "Remember" line aloud.
3. Write the code from a blank page, then compare.

To pause or go one step at a time, clone the repo and open `player/index.html` in a browser. It works offline, can show only the M problems, and remembers what you marked done.

To check all the solutions, run `python3 run_tests.py`.

Also see the [guide](guide.md): how a 70-minute screen is built, pacing, templates to know cold, and a timed mock.

In most pictures, yellow is what you are looking at now, blue is what you already know, green is settled, and red is a conflict or a removal.

## All problems

### [Screen practice](01-screen-practice.md)

| | Problem | Level | Remember |
| --- | --- | --- | --- |
| M | [Low Battery Alerts](01-screen-practice.md#low-battery-alerts) | Easy | Compare each value with the one before it. An alert is a crossing, not a low value. |
| M | [Widest Digit Gap](01-screen-practice.md#widest-digit-gap) | Easy | Turn the number into text and every digit becomes easy to reach. Use > (not ≥) to keep the first winner. |
| M | [Squeeze the Log](01-screen-practice.md#squeeze-the-log) | Easy | Run a finger to the end of each streak, write it down, then jump there. |
| M | [Minutes Watched](01-screen-practice.md#minutes-watched) | Medium | Turn every clock time into minutes since midnight. Then % 1440 fixes midnight for free. |
| M | [Newer App Version](01-screen-practice.md#newer-app-version) | Medium | Split on dots and compare as numbers. As text, '10' looks smaller than '9'. |
| M | [Clear Full Rows](01-screen-practice.md#clear-full-rows) | Medium | Don't move cells. Keep the rows that survive, then stack empty rows on top. |
| M | [Patrol Robot](01-screen-practice.md#patrol-robot) | Medium | Keep four directions in a list. Turning right is (d + 1) % 4. Stop when the same cell AND direction come back. |
| M | [Turn the Outer Ring](01-screen-practice.md#turn-the-outer-ring) | Medium | Unroll, shift, roll back: copy the ring into a list, slide it, then write it back. |
| M | [Strongest Diagonal](01-screen-practice.md#strongest-diagonal) | Medium | Cells on the same diagonal share the same r − c. Use it as a hashmap key. |
| M | [Wrap and Right-Align](01-screen-practice.md#wrap-and-right-align) | Medium | Pack greedily: will the next word plus one space still fit? If not, close the line. |
| M | [Longest Balanced Stretch](01-screen-practice.md#longest-balanced-stretch) | Medium | L is +1, R is −1. When the running total returns to an old value, everything in between is balanced. |
| M | [Full Boxes](01-screen-practice.md#full-boxes) | Medium | If two running totals leave the same remainder, the part between them divides evenly. |
| M | [In-Step Pairs](01-screen-practice.md#in-step-pairs) | Medium | Move each index to its own side: a[j] − j = a[i] − i. Now it is just counting equal numbers. |
| M | [Next Louder Song](01-screen-practice.md#next-louder-song) | Medium | A waiting line of songs with no answer yet. A loud song answers every quieter one at the end of the line. |
| M | [Third-Highest Score, Live](01-screen-practice.md#third-highest-score-live) | Medium | Keep a VIP room with k seats. The lowest person in the room is the k-th highest. |
| M | [Two-Channel Binge](01-screen-practice.md#two-channel-binge) | Medium | Stretch right. When a third channel appears, squeeze left until one channel is gone. |

### [Arrays, windows and search](02-arrays-windows-search.md)

| | Problem | Level | Remember |
| --- | --- | --- | --- |
|  | [Contains Duplicate](02-arrays-windows-search.md#contains-duplicate) | Easy | Guest list at the door: if the name is already on it, you found a repeat. |
|  | [Valid Anagram](02-arrays-windows-search.md#valid-anagram) | Easy | A balance scale: s adds a weight, t removes it. All zeros means balanced. |
| M | [Two Sum](02-arrays-windows-search.md#two-sum) | Easy | Each number asks the map: is my missing half already here? |
| M | [Group Anagrams](02-arrays-windows-search.md#group-anagrams) | Medium | Sort the letters: anagrams all get the same name tag. |
|  | [Top K Frequent Elements](02-arrays-windows-search.md#top-k-frequent-elements) | Medium | Shelves numbered by count: file each number on its shelf, then read from the top shelf down. |
| M | [Encode and Decode Strings](02-arrays-windows-search.md#encode-and-decode-strings) | Medium | Like a parcel label: write the length, then #, then the contents. |
| M | [Product of Array Except Self](02-arrays-windows-search.md#product-of-array-except-self) | Medium | Two sweeps: carry the left product rightward, then the right product leftward. |
| M | [Longest Consecutive Sequence](02-arrays-windows-search.md#longest-consecutive-sequence) | Medium | Only start counting at a number with no left neighbor. |
| M | [Valid Palindrome](02-arrays-windows-search.md#valid-palindrome) | Easy | Two people walk in from both ends and compare letters. |
|  | [3Sum](02-arrays-windows-search.md#3sum) | Medium | Fix one number, then squeeze the rest from both sides. |
|  | [Container With Most Water](02-arrays-windows-search.md#container-with-most-water) | Medium | Start widest. Only the shorter wall can improve, so move that one. |
|  | [Best Time to Buy and Sell Stock](02-arrays-windows-search.md#best-time-to-buy-and-sell-stock) | Easy | Remember the cheapest day so far and ask: what if I sold today? |
| M | [Longest Substring Without Repeating Characters](02-arrays-windows-search.md#longest-substring-without-repeating-characters) | Medium | A stretchy window: when a letter repeats, jump the left edge past its old copy. |
|  | [Longest Repeating Character Replacement](02-arrays-windows-search.md#longest-repeating-character-replacement) | Medium | Window length minus its most common letter = letters to repaint. Keep that ≤ k. |
|  | [Minimum Window Substring](02-arrays-windows-search.md#minimum-window-substring) | Hard | Stretch right until it has everything, then squeeze from the left until it breaks. |
| M | [Valid Parentheses](02-arrays-windows-search.md#valid-parentheses) | Easy | A stack of plates: a closer must match the plate on top. |
|  | [Find Minimum in Rotated Sorted Array](02-arrays-windows-search.md#find-minimum-in-rotated-sorted-array) | Medium | If the middle is bigger than the right end, the drop (and the minimum) is to the right. |
|  | [Search in Rotated Sorted Array](02-arrays-windows-search.md#search-in-rotated-sorted-array) | Medium | One half is always sorted. Check if the target is inside that half. |

### [Greedy, intervals, matrix and bits](03-greedy-intervals-matrix-bits.md)

| | Problem | Level | Remember |
| --- | --- | --- | --- |
|  | [Maximum Subarray](03-greedy-intervals-matrix-bits.md#maximum-subarray) | Medium | If your running total has gone negative, drop it and start fresh. |
|  | [Jump Game](03-greedy-intervals-matrix-bits.md#jump-game) | Medium | Walk backward and drag the goal post: if you can reach it from here, the goal is now here. |
|  | [Insert Interval](03-greedy-intervals-matrix-bits.md#insert-interval) | Medium | Three groups: ends before me (keep), touches me (absorb), starts after me (keep). |
| M | [Merge Intervals](03-greedy-intervals-matrix-bits.md#merge-intervals) | Medium | Sort by start. Each one either stretches the last block or starts a new block. |
|  | [Non-overlapping Intervals](03-greedy-intervals-matrix-bits.md#non-overlapping-intervals) | Medium | Sort by end. Whoever finishes first leaves the most room, so keep them. |
|  | [Meeting Rooms](03-greedy-intervals-matrix-bits.md#meeting-rooms) | Easy | Sort by start. Trouble only comes from neighbors: does the next start before this one ends? |
|  | [Meeting Rooms II](03-greedy-intervals-matrix-bits.md#meeting-rooms-ii) | Medium | A door counter: +1 at each start, −1 at each end. The highest count is the answer. |
| M | [Rotate Image](03-greedy-intervals-matrix-bits.md#rotate-image) | Medium | Flip over the diagonal, then mirror each row. |
| M | [Spiral Matrix](03-greedy-intervals-matrix-bits.md#spiral-matrix) | Medium | Peel the top row, turn the rest a quarter turn, repeat. Or shrink four walls. |
| M | [Set Matrix Zeroes](03-greedy-intervals-matrix-bits.md#set-matrix-zeroes) | Medium | Look first, write later: put sticky notes on the first row and column. |
|  | [Number of 1 Bits](03-greedy-intervals-matrix-bits.md#number-of-1-bits) | Easy | n & (n − 1) erases the lowest 1. Count how many erasures until 0. |
|  | [Counting Bits](03-greedy-intervals-matrix-bits.md#counting-bits) | Easy | Chop off the last bit: i has the same 1s as i // 2, plus that last bit. |
|  | [Reverse Bits](03-greedy-intervals-matrix-bits.md#reverse-bits) | Easy | Conveyor belt: take the last bit off n, push it onto the end of the result. |
|  | [Missing Number](03-greedy-intervals-matrix-bits.md#missing-number) | Easy | XOR cancels twins. Mix all indexes with all values; only the missing one has no twin. |
|  | [Sum of Two Integers](03-greedy-intervals-matrix-bits.md#sum-of-two-integers) | Medium | XOR adds without carrying. AND finds the carries. Shift them left and repeat. |

### [Linked lists, trees and heap](04-linked-lists-trees-heap.md)

| | Problem | Level | Remember |
| --- | --- | --- | --- |
|  | [Reverse Linked List](04-linked-lists-trees-heap.md#reverse-linked-list) | Easy | Save next, flip the arrow, step forward. Three hands: prev, cur, next. |
|  | [Merge Two Sorted Lists](04-linked-lists-trees-heap.md#merge-two-sorted-lists) | Easy | Two sorted queues, one gate: the smaller front person goes through. |
|  | [Linked List Cycle](04-linked-lists-trees-heap.md#linked-list-cycle) | Easy | Tortoise and hare: on a circular track, the fast one laps the slow one. |
|  | [Reorder List](04-linked-lists-trees-heap.md#reorder-list) | Medium | Three moves you know: find the middle, reverse the back half, zip together. |
|  | [Remove Nth Node From End of List](04-linked-lists-trees-heap.md#remove-nth-node-from-end-of-list) | Medium | A rope of length n between two walkers: when the front hits the end, the back is in place. |
|  | [Merge K Sorted Lists](04-linked-lists-trees-heap.md#merge-k-sorted-lists) | Hard | Only the front of each list can be next. A min-heap picks the smallest front. |
|  | [Invert Binary Tree](04-linked-lists-trees-heap.md#invert-binary-tree) | Easy | At every node, swap the two children. Repeat below. |
|  | [Maximum Depth of Binary Tree](04-linked-lists-trees-heap.md#maximum-depth-of-binary-tree) | Easy | Ask each child 'how deep are you?', take the larger answer, add 1 for yourself. |
|  | [Same Tree](04-linked-lists-trees-heap.md#same-tree) | Easy | Walk both trees in step, like tracing one drawing over another. |
|  | [Subtree of Another Tree](04-linked-lists-trees-heap.md#subtree-of-another-tree) | Easy | Slide the small tree over every node and ask: same tree? |
|  | [Lowest Common Ancestor of a BST](04-linked-lists-trees-heap.md#lowest-common-ancestor-of-a-binary-search-tree) | Medium | Walk down from the root. The first fork where p and q part ways is the answer. |
|  | [Binary Tree Level Order Traversal](04-linked-lists-trees-heap.md#binary-tree-level-order-traversal) | Medium | A queue: serve everyone in line now, and their children line up behind. |
|  | [Validate Binary Search Tree](04-linked-lists-trees-heap.md#validate-binary-search-tree) | Medium | Pass down a fence (low, high). Every value must stay inside its fence. |
|  | [Kth Smallest Element in a BST](04-linked-lists-trees-heap.md#kth-smallest-element-in-a-bst) | Medium | Left, me, right visits a BST in sorted order. Stop at the k-th visit. |
|  | [Construct Tree from Preorder and Inorder](04-linked-lists-trees-heap.md#construct-binary-tree-from-preorder-and-inorder-traversal) | Medium | Preorder tells you WHO is the root. Inorder tells you who is LEFT and RIGHT of it. |
|  | [Binary Tree Maximum Path Sum](04-linked-lists-trees-heap.md#binary-tree-maximum-path-sum) | Hard | Each node: score the arch (left + me + right), but hand up only one arm. |
|  | [Serialize and Deserialize Binary Tree](04-linked-lists-trees-heap.md#serialize-and-deserialize-binary-tree) | Hard | Write root, left, right, and mark every empty spot with N. Read it back in the same order. |
|  | [Find Median from Data Stream](04-linked-lists-trees-heap.md#find-median-from-data-stream) | Hard | Two hills touching at the peak: small half (biggest on top), large half (smallest on top). |

### [Backtracking, tries and graphs](05-backtracking-tries-graphs.md)

| | Problem | Level | Remember |
| --- | --- | --- | --- |
|  | [Combination Sum](05-backtracking-tries-graphs.md#combination-sum) | Medium | At each number: take it again, or move on for good. Undo when you overshoot. |
|  | [Word Search](05-backtracking-tries-graphs.md#word-search) | Medium | Walk letter by letter, dropping breadcrumbs. Pick them up when you back out. |
|  | [Implement Trie (Prefix Tree)](05-backtracking-tries-graphs.md#implement-trie-prefix-tree) | Medium | Words share their opening letters, like branches sharing a trunk. A flag marks where a word ends. |
|  | [Design Add and Search Words](05-backtracking-tries-graphs.md#design-add-and-search-words-data-structure) | Medium | A dot means: try every branch at this level. |
|  | [Word Search II](05-backtracking-tries-graphs.md#word-search-ii) | Hard | Walk the grid and the trie together. No branch in the trie means turn back now. |
|  | [Number of Islands](05-backtracking-tries-graphs.md#number-of-islands) | Medium | Spot land, then flood the whole island so you never count it twice. |
|  | [Clone Graph](05-backtracking-tries-graphs.md#clone-graph) | Medium | Keep a phone book: original → copy. If the copy exists, reuse it; that stops endless loops. |
|  | [Pacific Atlantic Water Flow](05-backtracking-tries-graphs.md#pacific-atlantic-water-flow) | Medium | Go backward: let each ocean climb uphill, then keep the cells both reached. |
|  | [Course Schedule](05-backtracking-tries-graphs.md#course-schedule) | Medium | Peel the onion: take any course with 0 prerequisites left. If you get stuck, there is a cycle. |
|  | [Graph Valid Tree](05-backtracking-tries-graphs.md#graph-valid-tree) | Medium | A tree has exactly n − 1 edges and no loop. A loop appears when an edge joins two friends already in one group. |
|  | [Number of Connected Components](05-backtracking-tries-graphs.md#number-of-connected-components-in-an-undirected-graph) | Medium | Start with n islands. Every edge that joins two different ones subtracts 1. |
|  | [Alien Dictionary](05-backtracking-tries-graphs.md#alien-dictionary) | Hard | Compare neighbors: the first different letter gives one arrow. Then peel the onion, as in Course Schedule. |

### [Dynamic programming](06-dynamic-programming.md)

| | Problem | Level | Remember |
| --- | --- | --- | --- |
|  | [Climbing Stairs](06-dynamic-programming.md#climbing-stairs) | Easy | You arrive from one step below or two below: add those two numbers. |
|  | [House Robber](06-dynamic-programming.md#house-robber) | Medium | At each house: rob it (plus the best from two back) or skip it (keep the last best). |
|  | [House Robber II](06-dynamic-programming.md#house-robber-ii) | Medium | First and last are neighbors, so solve it twice: without the last, then without the first. |
|  | [Longest Palindromic Substring](06-dynamic-programming.md#longest-palindromic-substring) | Medium | Drop a pebble at each center and let the ripple grow while both sides match. |
|  | [Palindromic Substrings](06-dynamic-programming.md#palindromic-substrings) | Medium | Same ripples as before, but each successful ring counts as 1. |
|  | [Decode Ways](06-dynamic-programming.md#decode-ways) | Medium | Climbing Stairs with rules: a 1-step needs a digit 1–9, a 2-step needs 10–26. |
|  | [Coin Change](06-dynamic-programming.md#coin-change) | Medium | To pay a, put down one coin c, then look up the best answer for a − c. |
|  | [Maximum Product Subarray](06-dynamic-programming.md#maximum-product-subarray) | Medium | Carry both the biggest and the smallest: a negative number swaps them. |
|  | [Word Break](06-dynamic-programming.md#word-break) | Medium | Stepping stones: position i is reachable if a word lands on it from a reachable stone. |
|  | [Longest Increasing Subsequence](06-dynamic-programming.md#longest-increasing-subsequence) | Medium | Keep the smallest possible tail for each length. New number: extend, or lower a tail. |
|  | [Unique Paths](06-dynamic-programming.md#unique-paths) | Medium | Each cell = the one above + the one to the left. |
|  | [Longest Common Subsequence](06-dynamic-programming.md#longest-common-subsequence) | Medium | Match: step diagonally and add 1. No match: copy the better neighbor. |

### [Live interview practice](07-live-interview.md)

| | Problem | Level | Remember |
| --- | --- | --- | --- |
|  | [Shortest Path in a Grid](07-live-interview.md#shortest-path-in-a-grid) | Medium | Drop a stone in water: the ripple reaches every cell in the fewest steps. |
|  | [Longest Path in a Tree](07-live-interview.md#longest-path-in-a-tree) | Medium | Each node: join my two deepest arms, but hand up only the longer one. |
|  | [LRU Cache](07-live-interview.md#lru-cache) | Medium | A stack of papers on a desk: touch one and it goes on top. Throw away the bottom one. |
