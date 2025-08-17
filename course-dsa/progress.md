# `CH16-L19`

Subset Sum Problem

In LockedIn, we have a list of influencers and their respective follower counts. We want to find a subset of influencers whose total follower count is equal to a target number.

This problem is known as the Subset Sum Problem, which is an NP-hard problem. It asks the question, "Can we pick numbers from a list to add up to a target number?"
Assignment

Complete the subset_sum function.

It should take a list of integers nums and an integer target, and return True if there exists a subset of nums that adds up to target, and False otherwise. We'll use a recursive, brute-force approach to solve the problem. Brute-force just means we'll try every possible combination to see if any of them add up to the target.
Pseudocode: subset_sum(nums, target)
Inputs

    nums: A list of integers representing the follower counts of influencers.
    target: The target sum we want to find a subset for.

Output

True if there exists a subset of nums that adds up to target. False otherwise.
Algorithm

    Call the helper function starting with the last index in nums and return its result.

Pseudocode: find_subset_sum(nums, target, index)
Inputs

    nums: A list of integers representing the follower counts of influencers.
    target: The target sum we want to find a subset for.
    index: The index of the current element we're considering.

Output

True if there exists a subset of nums that adds up to target. False otherwise.
Algorithm

    If the target is 0, return True.
    If the index is less than 0 and the target is not 0, return False.
    If the number at the current index is greater than the target, call the helper function with the same target but with the index decremented by 1, and return the result, we're done.
    Otherwise, call the helper function with the same target and index decremented by 1, and save the result.
    Also, call the helper function with the target reduced by the value of the current element and the index decremented by 1
    If either of these calls returns True, return True. Otherwise, return False.

# `CH16-L18`

Prime Factoring Review
Big O Analysis

Let us denote n as the integer input, and s as the size of n in bits. s = log2(n)

Notice that our first loop iterates log(n) times and the second loop iterates sqrt(n) times. The Big O with respect to n is O(sqrt(n))! That's fast! That's polynomial complexity which would lead us to believe the problem is in P
Wait!

The problem is that, by definition, when computer scientists talk about this problem, they are talking about the length of n in bits. What we will call s. For example, the integer 255 only takes 8 bits.

`241 = 11110001` in binary

Since `s = log2(n)`, a complexity of `O(sqrt(n))` is equivalent to `O(sqrt(2^s))`

The complexity in respect to the number of bits is exponential.
Code

``` py
def prime_factors(n):
    prime_factors = []
    while n % 2 == 0:
        n /= 2
        prime_factors.append(2)
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        while n % i == 0:
            n /= i
            prime_factors.append(i)
    if n > 2:
        prime_factors.append(int(n))
    return prime_factors
```

# `CH16-L17`

Consider the code from the last assignment:

``` py
def prime_factors(n):
    prime_factors = []
    while n % 2 == 0:
        n /= 2
        prime_factors.append(2)
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        while n % i == 0:
            n /= i
            prime_factors.append(i)
    if n > 2:
        prime_factors.append(int(n))
    return prime_factors
```

# `CH16-L16`

Prime Factorization

Let's solve a commonly misunderstood problem in computer science - finding the prime factors of a number. Almost all modern cryptography, including your browser's HTTPS encryption, is based on the fact that prime factorization is slow.

For now, let's focus on the speed of factorization, and how it relates to P and NP.

Finding a number's prime factors is an NP algorithm.

    When given two primes and their product, all we need to do is some simple multiplication to verify correctness. (polynomial time)
    Given a number, finding its prime factors is a much more difficult problem. Exponential time is the best we know of.

The trouble is that no one has formally proven that there is not a polynomial time algorithm for finding prime factors. So, we're technically unsure if the problem is in P or if it's NP-complete.

Either way, let's build it!
The Algorithm

Given a large number, return a list of all the prime factors.

    prime_factors(8) -> [2, 2, 2]
    prime_factors(10) -> [2, 5]
    prime_factors(24) -> [2, 2, 2, 3]

    Divide n by 2 as many times as you can evenly (no remainder). For each division, append a 2 to the list of prime factors.
    By now n must be odd. Start a loop that iterates over all odd numbers from 3 to the square root of n inclusive. Use math.sqrt().
    For each number i, if n can be divided evenly by i, then divide n by i and append i to the list. Repeat this (nested loop) until i can't divide evenly into n, then move on to the next i.
    If n is still greater than 2 after that loop, it must still be prime, so just append it to the list.
    Return the list of primes, ordered from least to greatest.

Assignment

Complete the prime_factors function according to the given algorithm. Notice how the algorithm gets much slower as the size of the input (in bits) grows.

The returned list should only contain ints, no floats.

# `CH16-L5`

Traveling Salesman Problem

A famous example of a problem in NP is the Traveling Salesman Problem, also known as TSP.

The version of the problem that we will solve can be stated:

    Given a list of cities, the distances between each pair of cities, and a total distance, is there a path through all the cities that is less than the distance given?

For example, with the above graph, the problem could be, "Is there a way to travel through A, B, C, and D in less than a distance of 67?" The answer would be "yes" by way of `A -> B -> D -> C`
Assignment

Our influencers need to travel to conferences to shill their sponsor's products! Since none of them trust Google Maps, they want to put in their proposed route to LockedIn, and we will tell them if their route is short enough to be worth their time (can you say feature creep?).

Complete the tsp function by performing a brute-force search using the provided algorithm. The brute-force search will, unfortunately, take factorial time, O(n!), because you will need to try all possible paths and keep track of the shortest.

The provided permutations() will give you all the possible permutations of a list. For example, permutations([0,1,2]) returns:

``` py
[
  [0, 1, 2],
  [0, 2, 1],
  [1, 0, 2],
  [1, 2, 0],
  [2, 0, 1],
  [2, 1, 0]
]
```

Pseudocode

Inputs:

    cities: A list of numbers starting from 0 that each represent a city.
    paths: A matrix where each point represents the distance between two cities.
    dist: The distance we are trying to beat.

Here's an example of the paths matrix (a list of lists). Each list represents the distance from that city to all the other cities. For example, `paths[0][1]` holds the distance from city 0 to city 1. `paths[0][1]` = `paths[1][0]`

``` py
paths = [
    [0, 12, 30], # list 0 shows the distance from city 0 to cities 0, 1 and 2
    [12, 0, 15], # list 1 shows the distance from city 1 to cities 0, 1 and 2
    [30, 15, 0], # list 2 shows the distance from city 2 to cities 0, 1 and 2
]

# all of the routes and their distances:

paths[0][1] # 12
paths[0][2] # 30
paths[1][2] # 15

# the shortest distance between all cities is from city 0 to city 1 to city 2, which is 27
```

Algorithm:

    Use the permutations function to get the matrix of all possible paths through the given cities. Where the first path, [0, 1, 2] represents moving from city 0 -> city 1 -> city 2
    Iterate over each possible path (permutation)
        Sum the distances between each city in the path using the paths matrix to look up the distances
        If the total distance of the path is less than the given dist return True
    If no short paths were found, return False

# `CH16-L1`

NP

Nondeterministic polynomial time, NP, is the set of problems whose solutions can be verified in polynomial time, but not necessarily solved in polynomial time.
P Is in NP

Because all problems that can be solved in polynomial time can also be verified in polynomial time, all the problems in P are also in NP.

The Oracle

A good way of thinking about problems in NP is to imagine that we have a magic oracle that gives us potential solutions to problems. Here would be our process for finding if a problem is in NP:

    Present the problem to the magic oracle
    The magic oracle gives us a potential solution
    We verify in polynomial time that the solution is correct

If we can do the verification in polynomial time, the problem is in NP, otherwise, it isn't.

# `CH15-L4`

Depth First Search (DFS)

Depth-first search (DFS) is just another algorithm to traverse a graph - kind of like breadth first search. It starts at a root node (some arbitrary node on the graph) and explores as far as possible along each branch before backtracking and starting down the next branch.

The provided image depicting Depth First Search (DFS) is illustrative and not directly related to the specific code assignment in this lesson.
Assignment

The LockedIn executives want us to add a depth-first search feature to geographic search.

Complete the depth_first_search and depth_first_search_r methods. The depth_first_search_r method is a recursive helper method for depth_first_search.

    Complete the depth_first_search function. It takes a start vertex as input and traverses the graph in a depth-first manner and record the vertices it visits in a list and returns it. It should:
        Create an empty list to store visited vertices.
        Call depth_first_search_r with the empty list and the start vertex
        Return the list of visited vertices after depth_first_search_r has filled it in
    Complete the depth_first_search_r function. It takes a list of vertices that have been visited so far and a current vertex as input. It should:
        Visit the current vertex by adding it to the list
        Get a sorted list of the neighbors of the current vertex
        For each of those neighbors:
            If the neighboring vertex hasn't been visited yet, visit it by recursively calling depth_first_search_r with the neighboring vertex

# `CH15-L2`

Complete Graph

A complete graph is a graph where every pair of vertices is connected by an edge.
![Alt text](https://storage.googleapis.com/qvault-webapp-dynamic-assets/course_assets/b2V8yeI-568x400.png)

Vertices 	Edges
2 	1
3 	3
4 	6
5 	10
... 	...

The formula for the number of edges in a complete graph is n(n - 1)/2, where n is the number of vertices.

# `CH15-L1`

Breadth First Search (BFS)

Breadth-first search (BFS) is an algorithm for traversing or searching tree or graph data structures. It starts at a root (some arbitrary node on a graph), and explores all of the neighbor nodes at the present depth before going on to the nodes at the next level.

Your browser does not support playing HTML5 video. You can instead. Here is a description of the content: Breadth First Search

Stable Sorting

Non-integer sets are not "stable" in Python - the order of elements in a set is not guaranteed to be the same each time you iterate over it.

While testing, we want our algorithm to search the same way every time to make debugging easier. Python offers a sorted() function we can call on our set() that will return a sorted iterable.

``` py
sorted_items = sorted(unsorted_set)
```

Assignment

Graphs are useful at LockedIn for more than just representing social connections! We'll also use it to build our geographic search feature. We have a graph of cities, where each city is a vertex, and each road connecting two cities is an edge.

Complete the breadth_first_search method on the Graph class.

This method traverses a graph level by level starting from a specified vertex, and returns all vertices in the order they were visited. The breadth-first approach ensures we explore all vertices at the current distance from the start before moving further away.

    Initialize tracking structures:
        Create a list to track visited vertices
        Create a list to use as a queue for vertices waiting to be explored
    Begin the search:
        Add the starting vertex to the queue
    Process the queue until empty:
        Remove the first vertex from the queue and add it to the visited list
        Get a sorted list of this vertex's neighbors
        For each neighbor:
            If it is neither visited nor queued, add it to the queue
    When complete:
        Return the visited list containing vertices in the order they were discovered

We're using unique strings now as our vertices, rather than integers

# `CH14-L9`

Unconnected Vertices

In LockedIn, it's sad, but there are users who have zero connections.

Womp womp.

Your task is to find these unconnected vertices in the graph and return them as a list.
Assignment

Complete the unconnected_vertices(self) method. It should return a list of vertices (integers) that have no connections. A vertex with no edges will have an empty set as its value in the self.graph dictionary.

# `CH14-L8`

Adjacent Nodes

It will be useful to have a helper function to get quick access to the nodes (aka vertices) in the graph that are adjacent to a given node.
Assignment

Complete the adjacent_nodes(self, node) method. It takes a node (an integer) as input and returns a set of all the adjacent nodes. For example:

``` py
graph = Graph()
graph.add_edge(0, 1)
graph.add_edge(0, 2)
graph.add_edge(1, 3)
graph.add_edge(2, 3)

adjacent_nodes = graph.adjacent_nodes(1)
# {0, 3}
```

# `CH14-L5`

Adjacency List

In the first assignment, we created a graph using an adjacency matrix:
  |0      |	1     |	2      |	3      |	4     |
----------------------------------------
0 |	False |	True   |	False |	False  |	True  |
----------------------------------------
1 |	True  |	False |	True   |	True  |	True |
----------------------------------------
2 |	False |	True   |	False |	True   |	False|
----------------------------------------
3 |	False |	True   |	True  |	False |	True  |
----------------------------------------
4 |	True  |	True  |	False |	True   |	False|
----------------------------------------

----------------------------------------
Through the rest of this course, we'll primarily be using an adjacency list instead. An adjacency list stores a list of vertices for each vertex that indicates where the connections are:
					
0 	connects with 	1 	4 		
1 	connects with 	0 	2 	3 	4
2 	connects with 	1 	3 		
3 	connects with 	1 	2 	4 	
4 	connects with 	0 	1 	3 	
Assignment

Let's rebuild our Graph class using an adjacency list.

    Complete the constructor:
        It should create an empty dictionary called graph as a data member.
    Complete the add_edge method. It takes two vertices as inputs, and adds an edge to the adjacency list (the dictionary):
        Be sure to map both vertices to each other, it's a bidirectional edge.
        Handle the case where a set for a vertex doesn't exist yet.
        The resulting graph maps vertices to a set of all other vertices they share an edge with. For example:

``` py
result = {
    0: {1, 4},
    1: {0, 2, 3, 4},
    2: {1, 3},
    3: {1, 2, 4},
    4: {0, 1, 3}
}
```

# `CH14-L1`

Graphs

A graph is a set of vertices and the edges that connect those vertices. All trees are graphs, but not all graphs are trees.

For now, we'll use a matrix to represent the edges in a graph that connect each pair of vertices. For example, here's a matrix that represents the graph above.
	0 	1 	2 	3 	4
0 	False 	True 	False 	False 	True
1 	True 	False 	True 	True 	True
2 	False 	True 	False 	True 	False
3 	False 	True 	True 	False 	True
4 	True 	True 	False 	True 	False

In Python, we can use a list of lists to represent this matrix:

``` py
[
  [False, True, False, False, True],
  [True, False, True, True, True],
  [False, True, False, True, False],
  [False, True, True, False, True],
  [True, True, False, True, False]
]
```

In any True cell the corresponding vertices are connected by an edge.
Assignment

LockedIn, like all social networks, has a social graph: each user is a vertex, and each "friendship" (or in corpo-speak "connection") is an edge. We want to represent this graph as a matrix. Our users each have a unique ID, which is an integer that we'll use for their vertex number.

    Complete the __init__ method.
        Create a new data member called graph, it should be an empty list.
        Fill the graph with n lists, where n is the number of vertices in the graph.
        Each of these lists should contain n False values.
    Complete the add_edge method.
        It takes two vertices as inputs
        It adds an edge to the graph by setting the corresponding cells to True.
        There are two cells in the matrix for each pair of vertices. For example, (2, 3) corresponds to these cells:

	0 	1 	2 	3 	4
0 					
1 					
2 				True 	
3 			True 		
4 					

# `CH13-L10`

Advanced Find Matches

Now that we've built the Trie class, we want to provide an advanced word filter for LockedIn to catch variations of bad words efficiently. For example, if the bad word is 'darn', we want to also filter variations like 'd@rn', 'd4rn', or 'd@rn1t'.
Assignment

Complete the advanced_find_matches method. It takes an entire document and a dictionary of character variations as input, and should return a set() of all the words in the trie that exist in the document as continuous substrings, even if the word had a variation character instead of the original.

For example, if:

    The document contains "d@rn"
    The variations dictionary contains {'@': 'a'}
    "darn" is in the trie

...then "d@rn" should be returned as a match.
Tip

The advanced_find_matches method should be very similar to find_matches, but with an additional step to check for variations of the word. If the character you're checking in the document exists in the variations dictionary, you should replace it with the swapped variation before checking if the word is in the trie.

# `CH13-L9`

Longest Common Prefix

Let's use our Trie to find the longest common prefix of a list of words. This feature can be used in LockedIn to display suggestions when users are searching for their connections.
Assignment

Complete the longest_common_prefix method. It returns the longest common prefix among the words in the trie.

    Initialize a variable current that references the root of the trie
    Initialize a variable prefix to an empty string
    Enter a forever while loop:
        Get the "children" (keys) in the current dictionary
        If a child is an end_symbol, break the loop.
        If there is only one child, append the character to the prefix string and update the current dictionary to point to the child dictionary corresponding to the character.
        If there are multiple children or no children, break the loop.
    Return the prefix string.

Tips

    You can access just the keys of a dictionary with the .keys() method.
    Here's the syntax for an intentional infinite loop. Always remember to include an exit condition so it doesn't actually continue forever.

``` py
while True:
    if exit_condition == True:
        break
```

# `CH13-L6`

Find Matches

Tries are super efficient when it comes to finding substrings in a large document of text. For LockedIn, we want to be able to find all of the instances of bad words in chat messages and filter them out.

If we just split on whitespace and matched against a dictionary, we would miss substrings. For example, if we had the word "darn" in our dictionary, we would allow the word "darnit" to slip through undetected. That's why we'll use a trie.
Assignment

Complete the find_matches method. It takes an entire document string as input and returns a set() of all the words from the trie that occur in the document.

    Create a new set() to store the matches.
    Loop over all the indexes of the characters in the document (this value marks the start of the substring).
        Keep track of your current level in the trie (a dictionary) starting at the root.
        Use another nested loop to iterate over all the indexes of characters in the document, but start at the current index of the outer loop. (this value marks the potential end of the substring)
            If the inner character is not in the current level, break out of the inner loop, there are no matches here.
            Otherwise, move to the next level in the trie (based on the inner character).
            If the inner character's level contains the end symbol, add the substring to the matches set. You can calculate the full substring by slicing the document using the indexes of the outer and inner loops.
    Return the set of matches.

# `CH13-L5`

Words With Prefix

In a trie, "hello", "help" and "hi" would be represented as:

``` py
{
	"h": {
		"e": {
			"l": {
				"l": {
					"o": {
						"*": True
					}
				},
				"p": {
					"*": True
				}
			}
		},
		"i": {
			"*": True
		}
	}
}
```

Assignment

Complete the `search_level` function. This recursive function collects all complete words starting from the current trie level. It takes the current dictionary level, the accumulated prefix so far, and the collection of words found.

    Check for complete words:
        If the current level contains an end marker, add the current prefix to the words collection.
    Process each character in the current level in sorted order. For each character (except end markers):
        Extend the prefix with the current character (e.g., current_prefix + character, rather than modifying the prefix in place).
        Recursively search the child level with the extended prefix.
    Return all words found.

Complete the words_with_prefix function. This finds all words in the trie that begin with a given prefix.

    Create an empty list to store matching words.
    Keep track of the current trie level, starting at the root.
    Iterate through each character in the prefix:
        If the character doesn't exist in the current level, return an empty list: no words start with this prefix.
        Move to the child level corresponding to the current character.
    By now, the current level should correspond to the last character in the prefix. Use the search_level function to find all words starting from this level and return them.

# `CH13-L3`

Prefix Matching

Tries tend to be most useful for prefix matching. For example, if you wanted to find all the words in a dictionary that start with a given prefix, a trie works great! Autocomplete, keyword search, and spellcheck are all good examples of where a trie can be useful.

Remember, a hash table is only good for exact matches, whereas a trie allows you to look up all of the words that match a given prefix. For example, given this trie:

``` py
{
	"h": {
		"e": {
			"l": {
				"l": {
					"o": {
                        "*": True
                    }
				},
				"p": {
                    "*": True
                }
			}
		},
        "a": {
			"r": {
				"d": {
					"*": True
				}
			}
		}
	}
}
```

We could quickly find all the words that start with "hel" and get:

    hello
    help

# `CH13-L2`

Exists

In a trie, "hello", "help" and "hi" would be represented as:

``` py
{
	"h": {
		"e": {
			"l": {
				"l": {
					"o": {
						"*": True
					}
				},
				"p": {
					"*": True
				}
			}
		},
		"i": {
			"*": True
		}
	}
}
```

Assignment

We want to be able to see what words have been added to the trie.

Complete the exists method. It takes a word as input, and should return True if the word exists in the trie, and False if it doesn't.

    Starting with the root of the trie, assign the current dictionary to a variable.
    Loop over the letters in the word.
        If the current letter is not in the current dictionary, return False.
        Update current to point to the dictionary at the letter key.
    Once you get to the last letter, return True if end_symbol is in the current dictionary, and False if it isn't.

# `CH13-L1`

Tries

Tries are one of my favorite data structures, I've used them often in the past for natural language processing tasks. In Python, a trie is easily implemented as a nested tree of dictionaries where each key is a character that maps to the next character in a word. For example, the words:

    hello
    help
    hi

Would be represented as:

``` py
{
	"h": {
		"e": {
			"l": {
				"l": {
					"o": {
						"*": True
					}
				},
				"p": {
					"*": True
				}
			}
		},
		"i": {
			"*": True
		}
	}
}
```

The `*` character (paired with True instead of a dictionary) is used to indicate the end of a word.

A trie is also often referred to as a "prefix tree" because it can be used to efficiently find all of the words that start with a given prefix.
Assignment

We're going to use a trie to add "prefix searching" to LockedIn. For example, a user will be able to type "dev" into a job search bar and see the autocomplete suggestions "developer", "development", "devops", etc.

Complete the add method. It takes a word as input, and should add it to the trie.

    Keep track of your "current level" in the trie, starting at the root.
    Loop over each character in the word-to-add:
        If the character is not a key in the current level, add it and create a new nested level (dictionary) for it.
        Update your "current level" to the new nested dictionary.
    Once you've ensured all the dictionaries exist, add the self.end_symbol to the dictionary of the last character in the word. This will indicate that this is a complete word and not just a prefix of another word.

# `CH12-L10`

Linear Probing

In the previous lessons, we've built a basic hash map that can add and retrieve key-value pairs. However, our current implementation does not handle collisions well. In the context of LockedIn, we want to make sure that user information can never be lost or overwritten.

Collisions happen when two different keys have the same index after applying the key_to_index function. To handle collisions, we can use a technique called linear probing.

Linear probing works by finding the next available slot after the collision index and placing the new key*value pair there.
Assignment

Complete the insert and get methods.
Insert

    Compute the index for the key in the hashmap with self.key_to_index(key). Create a original_index variable and assign index to it.
    Initialize a boolean variable first_iteration to True.
    Begin a while loop that continues as long as the hashmap's slot at index is occupied (not None) and its key doesn't match the key being inserted.
        If this is not the first iteration and the current index equals original_index, raise an exception "hashmap is full". This means we've traversed the entire hashmap without finding an empty slot.
        Increment index by 1 and wrap it around to the start of the hashmap if necessary (using modulo operation with hashmap's length).
        Set first_iteration to False after the first iteration.
    Insert the key-value pair at the found index: self.hashmap[index] = (key, value).

Get

    Compute the index for the key in the hashmap with self.key_to_index(key). Create a original_index variable and assign index to it.
    Initialize a boolean variable first_iteration to True.
    Begin a while loop that continues as long as the hashmap's slot at index is occupied (not None).
        If the key at the current index matches the key being searched, return the value from the key-value pair in the hashmap at the current index.
        If this is not the first iteration and the current index equals original_index, raise an exception "sorry, key not found". This means we've traversed the entire hashmap without finding the key.
        If the key does not match, increment index by 1 and wrap it around to the start of the hashmap if necessary (using modulo operation with hashmap's length).
        Set first_iteration to False after the first iteration.
    If the while loop completes without finding a match, raise an exception "sorry, key not found".

# `CH12-L9`

Resizing

In the current implementation of HashMap, our hashmap has a lot of collisions. This is because we are using a fixed size for our hashmap.

To reduce the chances of a collision, we can increase the number of slots in our hashmap. This is called resizing. This will not eliminate all possible collisions, but it will help reduce the chance of one happening.

When resizing, we create a new hashmap with a larger number of slots. Then, we re-insert all the key-value pairs from the old hashmap into the new hashmap.
Assignment

    Complete the current_load method:
        It returns the number of filled buckets in the hashmap as a ratio of the total number of buckets (In a hashmap, a bucket is simply a slot that stores one or more key-value pairs).
        If the length of the underlying list is zero, return 1.
        Otherwise, divide the number of filled buckets by the length of the underlying list and return it.
    Complete the resize method:
        If the length of the underlying hashmap is 0, make the length 1 (by just adding a None entry).
        Get the current load. If it's less than 5%, do nothing, we have plenty of space
        Otherwise, store the current hashmap in a temporary variable, create a new empty hashmap that's 10x the size of the current one, and add all the key-value pairs from the temporary variable into the new hashmap.
    Update the insert method to call resize before inserting a new key-value pair.

# `CH12-L7`

Hash Map Review

Hashmaps are awesome. They are simple to use and have an average computational cost of O(1) for lookup, insertion, and deletion operations.

In Python, that means dictionaries. In Go, it means maps. In JavaScript, it means object literals. The point is, if you need an in-memory key-value store, hashmaps are awesome, and every language tends to have a built-in implementation.
Properties of a Good Hash Map

1. Fast Lookups: Hashmaps have an average time complexity of O(1) for lookups, insertions, and deletions.
2. Unordered: Hashmaps (typically) do not guarantee any particular order of keys.
3. No Ranging: While hashmaps are great for lookups, they don't provide the ability to look into a range of keys (e.g. the largest ten keys). That's one reason production databases like Postgres use binary trees for indexing.
4. Collision Resistant: Hashmaps are built on top of arrays and use a hash function to convert a key into an index. Production-ready implementations (like Python dictionaries) handle hash collisions and make them a non-issue in practice.
5. Hashable Keys: Keys must be hashable. This means they must be immutable and have a consistent hash value. For example, in Python, a tuple can be a key, but a list cannot.
6. Efficient Resizing: When a hashmap's capacity is exceeded, it dynamically resizes (usually by doubling in size) and rehashes the elements. A good hashmap manages this resizing efficiently, minimizing performance hits.
7. Uniform Distribution: A good hash function ensures keys are distributed evenly across the hashmap's underlying array, minimizing the number of collisions and optimizing lookup speed.

Our toy hashmap:

``` py
def key_to_index(self, key):
    sum = 0
    for c in key:
        sum += ord(c)
    return sum % len(self.hashmap)
```
Has a few big problems, but at least it's valuable for understanding the concepts. Some of its big problems are:

    It doesn't resize when it gets too full, and doesn't handle collisions
    Its hash function is simplistic and doesn't distribute keys evenly

# `CH12-L6`

Get

Now that we can insert our users and their records into our hashmap, we need a way to retrieve that information when requested!
Assignment

Complete the get method. It takes a key (a string) and returns the value stored at that location (not the whole key/value tuple).

Use the key_to_index method to find the correct index to look up in the self.hashmap datastore, and if a value doesn't exist at that index, raise the following Exception to indicate no key was found.

``` py
raise Exception("sorry, key not found")
```

Due to our simple implementation, some of the keys that are inserted into the hashmap will have colliding values, which may lead to strange results - that's okay!

# `CH12-L5`

Insert

Now that we have some building blocks for our hashmap, we need a way to start inserting values.
Assignment

Complete the insert method. It accepts a string key and an associated value (in this case, LockedIn user records).

    Convert the incoming key to the appropriate storage index using your existing hash function
    Create a key-value pair as a tuple
    Store the tuple at the calculated index in the underlying array

The resulting structure should look something like this, with key-value pairs at some positions and empty slots at others:

``` py
[
    (key, val),
    None,
    None,
    (key, val),
    None,
    ...
]
```

Indexes with an entry will contain a tuple, and empty indexes will contain the None value.

# `CH12-L4`

Hash Function

Let's build a toy hash map in Python. In the real world, you would almost always use the built-in Python dictionary if you need a hash map. However, just using a dictionary doesn't teach us about what's going on under the hood!
Assignment

As it turns out, the binary search tree was overkill for profile lookups on the LockedIn website. We don't need any of the fancy ordered traversals or range queries after all - and because LockedIn is such a business failure (our CEO's words, not mine) we can store every user in memory, no need to save them to the hard drive.

Let's build a hashmap! We'll use the strings (usernames) as keys, and map them to user objects.

Complete the HashMap's key_to_index method. It should:

    Take a key (string) as input
    Calculate the sum of the Unicode values of all the characters in the string using Python's ord function
    Mod (%) the sum by the size of the hashmap to get an index which should be an int
    Return the index

# `CH12-L1`

Hashmaps

A hash map or "hash table" is a data structure that maps keys to values:

"bob" -> "ross"
"pablo" -> "picasso"
"leonardo" -> "davinci"

The lookup, insertion, and deletion operations of a hashmap have an average computational cost of O(1). Assuming you know the key, nothing beats a hashmap! A Python dictionary is an example of a hashmap. See, you already know what a hashmap is!
Under the Hood

While hashmaps are simple to use - you're already proficient with them if you know how to use a Python dictionary - the implementation is a bit trickier.

Hashmaps are built on top of arrays (or in the case of ours, a Python list). They use a hash function to convert a "hashable" key into an index in the array. From a high-level, all that matters to us is that the hash function:

    Takes a key and returns an integer.
    Always returns the same integer for the same key.
    Always returns a valid index in the array (e.g. not negative, and not greater than the array size)

Ideally the hash function hashes each key to a unique index, but most hash table designs employ an imperfect hash function, which might cause hash collisions where the hash function generates the same index for more than one key. An example of a collision in the above example would be "bob" and "leonardo" both hashing to index 3. Ideally "leonardo" would hash to some other index, like 2.

Such collisions are typically accommodated for, and are not a problem in practice.

# `CH11-L7`

Fix Insert

Rotations are only useful if we can use them. When new nodes are inserted into the tree, they can break the red-black properties. We'll fix that by rotating the tree as new nodes are inserted, ensuring the tree remains balanced.

When we're done here, we will have a fully functional (albeit insert-only) red-black tree. As you can see if you look at the bottom of the test suite, we'll be inserting numbers into our tree in order. A normal binary tree would break down into a single unruly branch:

                  > 7
               > 6
            > 5
         > 4
      > 3
   > 2
> 1

But our red-black tree will remain balanced:

      > 7
   > 6
      > 5
> 4
      > 3
   > 2
      > 1

Assignment

In our implementation, we'll perform a "normal" insert, and then call a fix_insert method that will recolor and rotate the tree as necessary. This will ensure that the red-black properties are maintained.

1. [x] Complete the insert method to call our balancing method after inserting a new node.
2. [ ] Complete the fix_insert method that maintains red-black tree properties:
    3. [ ] While the current node is not the root and has a red parent:
        4. [x] Identify the "parent", "grandparent", and "uncle" nodes of the newly inserted node
        5. [x] If the parent is a right child of the grandparent:
            6. [x] If the uncle is red:
                7. [x] Recolor the uncle and parent to black
                8. [x] Recolor the grandparent to red
                9. [x] Move up the tree by making the current node the grandparent
            10. [x] If the uncle is black:
                11. [x] If the current node is the left child of the parent:
                    12. [x] Move up the tree by making the current node the parent
                    13. [x] Rotate right around the current node
                    14. [x] Set the parent to be the current node's parent
                15. [x] Recolor the parent to black
                16. [x] Recolor the grandparent to red
                17. [x] Rotate left around the grandparent
        18. [x] If the parent is a left child of the grandparent:
            19. [x] If the uncle is red:
                20. [x] Recolor the uncle and parent to black
                21. [x] Recolor the grandparent to red
                22. [x] Move up the tree by making the current node the grandparent
            23. [x] If the uncle is black:
                24. [x] If the current node is the right child of the parent:
                    25. [x] Move up the tree by making the current node the parent
                    26. [x] Rotate left around the current node
                    27. [x] Set the parent to be the current node's parent
                28. [x] Recolor the parent to black
                29. [x] Recolor the grandparent to red
                30. [x] Rotate right around the grandparent
    31. [x] Recolor the root to black

# `CH11-L6`

Rotation

"Rotations" are what actually keep a red-black tree balanced. Every time one branch of the tree starts to get too long, we will "rotate" those branches to keep the tree shallow. A shallow tree is a healthy (fast) tree!

    A properly-ordered tree pre-rotation remains a properly-ordered tree post-rotation
    Rotations are O(1) operations
    When rotating left:
        The "pivot" node's initial parent becomes its left child
        The "pivot" node's old left child becomes its initial parent's new right child

Here's the process of a "left rotation":

Assignment

Now that we can add users to our new Red Black Tree, we need to add the rotation functionality that will keep it balanced and running fast!

    Complete the rotate_left method. It takes a single node, pivot_parent, as input and rotates the tree with its pivot node — which in this case is its right child.
        If pivot_parent is nil or pivot_parent's right child is nil, return. Nothing to do here.
        Let pivot be pivot_parent's right child.
        Set pivot_parent's right child to be pivot's left child.
        If pivot's left child isn't a nil leaf node, set pivot's left child's parent to pivot_parent.
        Set pivot's parent to pivot_parent's parent.
        If pivot_parent is the root, set the root to pivot.
            Otherwise, if pivot_parent is its parent's left child, set pivot_parent's parent's left child to pivot.
            Otherwise, if pivot_parent is its parent's right child, set pivot_parent's parent's right child to pivot.
        Set pivot's left child to be pivot_parent.
        Set pivot_parent's parent to be pivot.
    Complete the rotate_right method with all the directionality inverted.

# `CH11-L4`

Rules

In addition to all the rules of a Binary Search Tree, a red-black tree must follow some additional ones:

    Each node is either red or black
    The root is black. This rule is sometimes omitted. Since the root can always be changed from red to black, but not necessarily vice versa, this rule has little effect on analysis.
    All Nil leaf nodes are black.
    If a node is red, then both its children are black.
    All paths from a single node go through the same number of black nodes to reach any of its descendant NIL nodes.

Perfectly Balanced?

The re-balancing of a red-black tree does not result in a perfectly balanced tree. However, its insertion and deletion operations, along with the tree rearrangement and recoloring, are always performed in O(log(n)) time.

# `CH11-L3`

Red-Black Tree

A red-black tree is a kind of binary search tree that solves the "balancing" problem. It contains a bit of extra logic to ensure that as nodes are inserted and deleted, the tree remains relatively balanced.

Your browser does not support playing HTML5 video. You can instead. Here is a description of the content: Red-Black Tree Explainer

How It Works

Each node in an RB Tree stores an extra bit, called the "color": either red or black. The "color" ensures that the tree remains approximately balanced during insertions and deletions. When the tree is modified, the new tree is rearranged and repainted to restore the coloring properties that constrain how unbalanced the tree can become in the worst case.

The "red" and "black" nomenclature is arbitrary - you could call them "red vs blue" trees (shout-out rooster teeth), or not even call it "color" at all. The important part is just that we now have two "types" of nodes and that will affect the algorithm for balancing it.
List of Very Simple Rules

    Each node is either red or black.
    The root is black.
    All Nil leaf nodes are black.
    If a node is red, then both its children are black.
    All paths from a single node go through the same number of black nodes to reach any of its descendant Nil (black) nodes.

Assignment

As it turns out, we've been inserting user records into our tree with incrementing numerical IDs (pre sorted data)! The app's user lookups are starting to get really slow. Let's start implementing a Red-Black tree to speed things up.

In a normal BST, the child nodes don't need to know about, or carry a reference to their parent. The same is not true for Red-Black trees.

The RBNode class is already implemented for you, as well as the __init__ constructor method of the RBTree class. There's also a data member, self.nil created for you in the constructor. self.nil contains the value we'll use to designate all the nil (empty) leaf nodes, which are used for rebalancing purposes but contain no "actual" value.

Complete the insert method. It should take a value as input and add the value as a new node in the tree if the value doesn't already exist.

    Create the new_node:
        Create a new RBNode from the given input value
        The new_node shouldn't have a parent yet
        The new_node's left and right children should be nil
        The new_node is red. (new_node.red = True)
    Find the parent of the new_node if there will be one:
        Initialize a parent variable to None
        Initialize a current variable to the root node of the tree
        While current isn't a nil node:
            Set parent to the current
            If the new_node's value is less than the current node's, set current to its own left child. If new_node's value is greater, set current to its own right child. If the values are equal, just return because this value is a duplicate.
        parent should now be a reference to the node that will become the parent of the new_node
    Insert the new_node by setting the parent's child:
        Set the new_node's parent to the parent we just found
        If the parent is None, we are dealing with a new root, so set the tree's root data member to the new_node
        Otherwise, compare the values of the parent and new_node and set the parent's left or right child based on the results

We're done for now! We've really just made another (more complicated) regular binary tree, seeing as it's not a fully-fledged red-black tree yet... but these upgrades will allow us to implement the rest of the logic in the next few lessons. So far we've:

    We've added a parent pointer from child to parent (so children know who their parents are)
    We've added the mechanisms for coloring the nodes, but have defaulted them all to red for now

Tip

I'd highly recommend using pencil/paper or some kind of drawing tool to visualize the tree as you go through the assignments in this chapter.

# `CH11-L1`

Unbalanced Trees

BST's have a problem. While it's true that on average a BST has O(log(n)) lookups, deletions, and insertions, that fundamental benefit can break down quickly.

If mostly sorted data, or even worse, completely sorted data, is inserted into a binary tree, the tree will be much deeper than it is wide. As you know by now, the Big O complexity of the tree's operations depend entirely on the depth of the tree.
Unbalanced Tree

Balanced Tree

Notice that both trees are valid BSTs, and both have the same number of nodes. The trouble is, in the unbalanced tree, there are more levels to traverse, bringing the Big O complexity closer to O(n) than O(log(n)).

# `CH10-L15`

Height

Our DevOps team has been concerned with the hardware required to run the software using our BST. In an effort to diagnose the issue, they've asked us to write a method that returns the height of the tree. For example, this tree:

    > Elrond#3
> Elian#2
    > Astram#1

Has a height of 2 because the longest path from the root node to a leaf node is 2 nodes long.
Assignment

Complete the height method. It returns the height of the tree rooted at the current node.

    If the node's value is None, return 0.
    Recursively calculate the height of the left subtree.
    Recursively calculate the height of the right subtree.
    Use the max() function to return the maximum of the left and right subtree heights plus 1.

# `CH10-L14`

Node Exists

On LockedIn, it's common for one user to navigate directly to another user's profile. We even creepily give the stalked user a notification that someone is looking at their profile.

To make this feature work, we need to be able to quickly check if a user exists in our tree.
Assignment

Complete the exists method.

It should take a value as input and return True if the value exists in the tree, and False if it doesn't. It's a recursive method, as you probably guessed.

# `CH10-L13`

Inorder Traversal

An "inorder" traversal is the most intuitive way to visit all the nodes in a tree. It's called "inorder" because the current node is visited between its children. It results in an ordered list of the nodes in the tree. The following tree:

    > 7
        > 6
> 4
    > 2
        > 1

Would be visited in this order:

``` py
[1, 2, 4, 6, 7]
```

Assignment

Turns out, the data team had no idea what they were talking about, and our product lead just wanted an export of our tree in sorted order. He wants to be able to see the users in the order they signed up (and were thus given user IDs).

Implement the recursive inorder method. Here are the algorithm's steps:

    Recursively traverse the left subtree
    Visit the value of the current node by appending its value to the visited array
    Recursively traverse the right subtree
    Return the list of nodes visited so far


# `CH10-L12`

Postorder Traversal

A "postorder" traversal also visits all the nodes in a tree. It's called "postorder" because the current node is visited after its children. The following tree:

    > 7
        > 6
> 4
    > 2
        > 1

Would be visited in this order:

``` py
[1, 2, 6, 7, 4]
```

Assignment

Our data team didn't like the way we ordered the users in our BST export (personally I think they just want to kick the work for themselves down the road). Anyhow, we've been asked to change it.

Implement the recursive postorder method. Here are the algorithm's steps:

    Recursively traverse the left subtree
    Recursively traverse the right subtree
    Visit the value of the current node by appending its value to the visited array
    Return array of visited nodes

# `CH10-L11`

Preorder Traversal

A "preorder" traversal is a way to visit all the nodes in a tree. It's called "preorder" because the current node is visited before its children. This tree:

    > 7
        > 6
> 4
    > 2
        > 1

Would be traversed in this order:

``` py
[4, 2, 1, 7, 6]
```

Sometimes it's useful (albeit a bit slow) to iterate over all the nodes in the tree. In the case of LockedIn, we've been asked to build a way to create a backup of our database indexes - this traversal will allow us to save all the data in the tree to a file.
Assignment

Implement the recursive preorder method. It returns a list of the values in the order they are visited, and it takes as an argument the ordering of values we have visited so far.

For example, the first call to preorder on an entire tree would be:

``` py
# an empty list is passed in the first call
bst_node.preorder([])
```

Here are the algorithm's steps:

    Visit the value of the current node by appending its value to the visited array
    Recursively traverse the left subtree
    Recursively traverse the right subtree
    Return the array of visited nodes

# `CH10-L8`

Delete

We also need a way to remove users from our BST if a user decides to delete their account.
Assignment

Implement the recursive delete method. It takes a value as an input and deletes the node with that value if it exists. Each call returns the new root of the tree (or subtree) after the deletion.

Notice that in the test suite the delete method is called like this:

``` py
bst = bst.delete(character)
```

    Check if the current node is empty (has no value). If it is, return None. This represents an empty tree or a leaf node where deletion has already occurred.
    If the value to delete is less than the current node's value:
        If there's a left child, recursively delete the value from the left subtree and update the left child reference with the result.
        Return the current node.
    If the value to delete is greater than the current node's value:
        If there's a right child, recursively delete the value from the right subtree and update the right child reference with the result.
        Return the current node.
    If the value to delete equals the current node's value, we've found the node to delete:
        If there is no right child, return the left child. This bypasses the current node, effectively deleting it.
        If there is no left child, return the right child, accomplishing the same thing.
        If there are both left and right children, we need to find the new "successor": the smallest node in the right subtree, which is the value next largest after the current node's value.
            Find the smallest node in the right subtree by walking down the current right child's left branches until reaching a node with no left child.
            Replace the current node's value with this successor's value.
            Delete the successor node from the right subtree by recursively calling delete, and update the right child reference with the result.
            Return the current node.

# `CH10-L7`

Min and Max

Some of the simpler BST algorithms are the get_min and get_max methods.
Assignment

Now that we can add users to our BST, our systems team wants us to start implementing search functionality.

Implement the get_min and get_max methods. They should return the minimum and maximum values in the BST respectively.
Tips

    The get_min function loops through all the left child nodes and returns the value of the last one.
    The get_max function does the same for the right children.

# `CH10-L5`

Insert Nodes

The building blocks of a BST are Nodes. In our implementation, we will only use a single class, the BSTNode class. Any BSTNode is technically also a full Binary Search Tree, with itself as the root node (its not aware of any potential parents). All our methods that traverse the tree will do so recursively... have fun! /s
Our LockedIn BSTNode

Throughout this chapter we'll be building a binary search tree to power LockedIn's custom database. LockedIn's management doesn't trust so called "open-source"... so here we are. One of the primary features of databases is the ability to look up records by a single key, and binary search trees are the most common way to implement these fast lookups.

Each node in our BST will represent a LockedIn user. A BSTNode has three properties:

    value: The value of the node, a User object in our case (see user.py). You'll notice that Users have a name and an ID. Comparison operators are already implemented for you on the class, so you should be able to compare User objects with ==, <, and > directly. The ID is the value that we'll use to determine the order of the nodes in the tree.
    left: The left child of the node, another BSTNode or None
    right: The right child of the node, another BSTNode or None

Assignment

Complete the insert method of the BSTNode class. It takes a value as User class as input and adds it to a new node if the value doesn't already exist in the tree.

    If the node doesn't have a value yet, just use the given value and be done
    If the node's value is equal to the given value, just be done, no duplicates allowed
    If the given value is less than the node's value and the node doesn't have a left child, create a new left child node with the given value
    If the given value is less than the node's value and the node does have a left child, recursively call insert on that left child with the given value
    Since we already checked if the given value is equal to or less than the node, the value must be greater than the node. Handle whether or not the node already has a right child

Tip

I'd highly recommend using pencil/paper or some kind of drawing tool to visualize the tree as you go through the assignments in this chapter.

# `CH9-L4`

Iterating

Even though iterating with linked lists kinda sucks compared to the simplicity of arrays (normal lists), we've got to do it. Although the implementation is more complex and slow, we can still make it easy for users of our class by providing an __iter__ method.
The yield Keyword

The yield keyword in Python returns a value, kind of like return. However, it's used to turn the function into a generator function.

A generator function creates a new function object. When that function is called, it executes the code in the generator function until it hits a yield statement. At that point, the function pauses and returns the value of the yield statement. The next time the function is called, it picks up right where it left off.

``` py
def create_message_generator():
    yield "hi"
    yield "there"
    yield "friend"

gen = create_message_generator()
first = next(gen)
print(first)  # prints: hi
second = next(gen)
print(second)  # prints: there
third = next(gen)
print(third)  # prints: friend
```

Every time you call create_message_generator(), it creates a new generator instance. To continue from where you left off, you need to assign this generator to a variable (like gen in the example above). This way, when you use next() or loop over the generator, you’re continuing with the same instance rather than starting a new one.
Assignment

The LinkedList class is a wrapper class that uses the Node class we already wrote.

    Complete the __init__ method. It should set the head field to None.

No other node points to the linked list's head (first) node, so the LinkedList class itself needs to keep track of it. We'll use the term head and tail like this:

head node -> node -> node -> node -> tail node

The direction of flow above might feel opposite to what you're used to with a Queue, but it's really the same. Above I'm using arrows to show which nodes are pointing to which other nodes. In a future lesson when we implement a Queue using a LinkedList, we'll add elements to the tail and remove elements from the head.

    Complete the __iter__ method. It should be a generator function that yields each node in the linked list, from the head to the tail.
        Create a reference to the head node (e.g. node = self.head)
        Use a while loop to iterate over the linked list until node is None
        Yield the current node
        Set node to the next node

By overriding the __iter__ method, Python will allow us to use a for loop to iterate over the linked list:

``` py
ll = LinkedList()
ll.add("first")
ll.add("second")
ll.add("third")
for val in ll:
    print(val)
```

# `CH7-L7`

Using a Stack

LockedIn supports a basic scripting language. It allows technically savvy HR managers to write scripts that can automate repetitive tasks on the platform. The language makes use of parentheses to group operations together, and we need to be able to check if the parentheses in a script are balanced.
Balanced Parentheses

Parentheses are balanced when each parenthesis has a corresponding parenthesis, and the pairs of parentheses are properly nested. For example:

    ()
    ()()
    ((()))
    (()(()))

Unbalanced Parentheses

    (
    ())
    (()()
    (()))

Assignment

Complete the is_balanced function.

It takes a string as input and returns True if the parentheses in the string are balanced, and False otherwise. Use an instance of the provided Stack class in stack.py to keep track of the parentheses.

You only need to consider the characters ( and ) for this challenge.

# `CH5-L4`

Order 2^N - Exponential

O(2^n) is the first Big O class that we've dealt with that falls into the scary exponential category of algorithms.

Algorithms that grow at an exponential rate become impossible to compute after so few iterations that they are almost worthless in practicality.
Assignment

At LockedIn, we need to be able to compute the power set of a set of influencers. It has something to do with targeting segments of an audience with ads. I don't know, I just work here.

A power set consists of all possible combinations of elements in a given collection. For example, the power set of {1, 2, 3} is:

``` py
{
  {},
  {1},
  {2},
  {3},
  {1, 2},
  {1, 3},
  {2, 3},
  {1, 2, 3},
}
```

We'll work with Python lists instead of sets for simplicity.

    An empty set will just be an empty list: [].

Complete the power_set function using the following algorithm:

    If the input list is empty, return a list containing an empty list. (The power set of an empty collection contains just the empty set)
    Otherwise, create a list named all_subsets that initially contains an empty list. This will hold the final collection of subsets.
    For each element in the input list:
        Create a new empty list named subsets_with_element. This will hold the new subsets that include the current element.
        Iterate over each subset in your main collection (all_subsets):
            Create a new subset by adding the current element to the existing subset.
            Append this new subset to the subsets_with_element.
        Extend all_subsets with your newly created subsets_with_element.
    Return all_subsets.

Observe!

Notice how the power_set() output gets exponentially larger with each iteration because its complexity class is O(2^n).

If we could calculate one subset per millisecond, completing the power_set() of just 25 items would take approximately 9 hours, and that's not accounting for the massive amounts of memory we would need. 40 items would take over 34 years!

# `CH5-L3`

Reduction to P

Let's take an exponential time algorithm and fix it up so it can run in polynomial time!

The Fibonacci sequence is a sequence of numbers where each number is the sum of the two numbers before it. Like this:

0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...

We want a function that, given an index in the sequence, returns the Fibonacci number at that index. For example:

``` py
    fib(0) -> 0
    fib(1) -> 1
    fib(2) -> 1
    fib(3) -> 2
    fib(4) -> 3
    fib(5) -> 5
    fib(6) -> 8
    fib(7) -> 13
```

Here are the implementation details to do it in polynomial time:

    The input n represents the index of the desired Fibonacci number.
    Initialize three variables: grandparent = 0, parent = 1, and a placeholder current to store the new Fibonacci number at each step.
    Write a loop that iterates n - 1 times. (For example, if n = 2, one iteration occurs.)
    Inside the loop:
        Set current = parent + grandparent
        Adjust the ancestor values (parent and grandparent) to maintain the sequence.
    Once the loop completes, return current.

Assignment

Our data scientists at LockedIn have found that the growth of the average influencer's follow count is roughly the same growth rate as the Fibonacci sequence! In other words, after 6 weeks of good social media posts, the average influencer will have 8 followers. After 7 weeks, 13 followers, and so on.

The trouble is, our current implementation of the fib function takes so long (exponential time!) to complete that when our influencers navigate to their analytics page it often never completes loading!

Adjust the fib function using the given algorithm to achieve polynomial runtime.

# `CH5-L2`

Polynomial Time = P

Back in the 1970s, some computer scientists wanted to come up with a good, descriptive name for the set of polynomial time algorithms. After much deliberation, they settled on the letter P (naming things is hard).

The hand-wavy takeaway is that:

    Problems that fall into class P are practical to solve on computers.
    Problems that don't fall into P are hard, slow, and impractical.

# `CH5-L1`

Polynomial vs. Exponential

Broadly speaking, algorithms can be classified into two categories:

    "Polynomial time"
    "Exponential time"

Polynomial Time Complexities:

    O(1) (Constant time)

    O(n) (Linear time)

    O(n⋅logn) (Log-linear or linearithmic time)

    O(n2) (Quadratic time)

    O(n3) (Cubic time)

    O(n4) (Quartic time)

    ... (and so on, for higher polynomial powers)

Exponential Time Complexities:

    O(2n) (Exponential time)

    O(3n) (Exponential time)

    ... (Ellipsis indicating other exponential bases)

    O(nn) (Super-exponential time)

    O(n!) (Factorial time)

Technically O(n!) is "factorial" time, but let's lump them together for simplicity

An algorithm runs in "Polynomial time" if its runtime does not grow faster than n^k, where k is any constant (e.g. n^2, n^3, etc) and n is the size of the input.

To put it simply, polynomial time algorithms can be useful, but exponential time algorithms are almost always too slow to be practical (unless you're trying to force someone to be slow, like in the case of cryptography and security). Even when n is as low as 20, 2^n is already over a million!
``` py
n 	n^2 	2^n
2 	4 	4
3 	9 	8
4 	16 	16
5 	25 	32
6 	36 	64
7 	49 	128
8 	64 	256
9 	81 	512
10 	100 	1024
11 	121 	2048
12 	144 	4096
13 	169 	8192
14 	196 	16384
15 	225 	32768
16 	256 	65536
17 	289 	131072
18 	324 	262144
19 	361 	524288
20 	400 	1048576
```

# `CH4-L22`

Selection Sort

Another sorting algorithm we never covered in-depth is called "selection sort". It's similar to bubble sort in that it works by repeatedly swapping items in a list. However, it's slightly more efficient than bubble sort because it only makes one swap per iteration.

Selection sort pseudocode:

    For each index:
        Set smallest_idx to the current index
        For each index from smallest_idx+1 to the end of the list:
            If the number at the inner index is smaller than the number at smallest_idx, set smallest_idx to the inner index
        Swap the number at the outer loop index with the number at smallest_idx
    Return the sorted list

Assignment

Complete the selection_sort function.

It should sort the input list nums in ascending order using the selection sort algorithm. The function should then return the sorted list

# `CH4-L18`

Fixing Quick Sort

While the version of quicksort that we implemented is almost always able to perform at speeds of O(n*log(n)), its Big O is still technically O(n^2) due to the worst-case scenario. We can fix this by altering the algorithm slightly.

Two of the approaches are:

    Shuffle input randomly before sorting. This can trivially be done in O(n) time.
    Actively find the median of a sample of data from the partition, this can be done in O(1) time.

Random Approach

The random approach is easier to code, which is nice if you're the one writing the code.

The function simply shuffles the list into random order before sorting it, which is an O(n) operation. The likelihood of shuffling a large list into sorted order is so low that it's not worth considering.
Median Approach

Another popular solution is to use the "median of three" approach. Three elements (for example: the first, middle, and last elements) of each partition are chosen and the median is found between them. That item is then used as the pivot.

This approach has less overhead, and also doesn't require randomness to be injected into the function, meaning it can remain deterministic and pure.

# `CH1-L17`

Quick Sort Big O

On average, quicksort has a Big O of O(n*log(n)). In the worst case, and assuming we don't take any steps to protect ourselves, it can degrade to O(n^2). partition() has a single for-loop that ranges from the lowest index to the highest index in the array. By itself, the partition() function is O(n). The overall complexity of quicksort is dependent on how many times partition() is called.

Worst case: The input is already sorted. An already sorted array results in the pivot being the largest or smallest element in the partition each time, meaning partition() is called a total of n times.

Best case: The pivot is the middle element of each sublist which results in log(n) calls to partition().
Reference

``` py
def quick_sort(nums, low, high):
    if low < high:
        p = partition(nums, low, high)
        quick_sort(nums, low, p - 1)
        quick_sort(nums, p + 1, high)


def partition(nums, low, high):
    pivot = nums[high]
    i = low
    for j in range(low, high):
        if nums[j] < pivot:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
    nums[i], nums[high] = nums[high], nums[i]
    return i
```

# `CH4-L15`

Quick Sort

Quick sort is an efficient sorting algorithm that's widely used in production sorting implementations. Like merge sort, quick sort is a recursive divide and conquer algorithm.

Divide:

    Select a pivot element that will preferably end up close to the center of the sorted pack
    Move everything onto the "greater than" or "less than" side of the pivot
    The pivot is now in its final position
    Recursively repeat the operation on both sides of the pivot

Conquer:

    The array is sorted after all elements have been through the pivot operation

Explainer Video

Your browser does not support playing HTML5 video. You can instead. Here is a description of the content: Quick sort

Pseudocode

    Select a "pivot" element - We'll arbitrarily choose the last element in the list
    Move through all the elements in the list and swap them around until all the numbers less than the pivot are on the left, and the numbers greater than the pivot are on the right
    Move the pivot between the two sections where it belongs
    Recursively repeat for both sections

Assignment

We now have two sorting algorithms on our LockedIn backend! It is a bit annoying to maintain both in the codebase. Quicksort is fast on large datasets just like merge sort, but is also lighter on memory usage. Let's use quick sort for both follower count and influencer revenue sorting!

Complete the quick_sort and partition functions according to the given algorithms.

The process is started with `quick_sort(A, 0, len(A)-1).`

``` py
quick_sort(nums, low, high):
```

    If low is less than high:
        Partition the input list using the partition function and store the returned "middle" index
        Recursively call quick_sort on the left side of the partition
        Recursively call quick_sort on the right side of the partition

``` py
partition(nums, low, high):
```

    Set pivot to the element at index high
    Set i to the index below low
    For each index (j) from low to high:
        If the element at index j is less than the pivot:
            Increment i by 1
            Swap the element at index i with the element at index j
    Swap the element to the right of i with the pivot element
    Return the new index of the pivot element (the item in the "middle" of the partition)


# `CH4-L7`

Insertion Sort

Insertion sort builds a sorted list one item at a time. It's much less efficient on large lists than merge sort because it's O(n^2), but it's actually faster (not in Big O terms, but due to smaller constants) than merge sort on small lists.
Explainer Video

Your browser does not support playing HTML5 video. You can instead. Here is a description of the content: insertion sort

Assignment

Our influencers want to sort their affiliate deals by revenue. None of our users have more than a couple hundred affiliate deals, so we don't need an n * log(n) algorithm like merge sort. In fact, insertion_sort can be faster than merge_sort, and uses less of our server's memory.

Complete the insertion_sort function according to the given pseudocode:

    For each index in the input list:
        Set a j variable to the current index
        While j is greater than 0 and the element at index j-1 is greater than the element at index j:
            Swap the elements at indices j and j-1
            Decrement j by 1
    Return the list

Tip

In some languages you need to use a temp variable to swap values, but in python you can do that in a single line:

``` py
a = 5
b = 3
a, b = b, a
print(a)
# 3
print(b)
# 5
```

# `CH4-L6`

Merge Sort

Merge sort is a recursive sorting algorithm and it's quite a bit faster than bubble sort. It's a divide and conquer algorithm.:

    Divide: divide the large problem into smaller problems, and recursively solve the smaller problems
    Conquer: Combine the results of the smaller problems to solve the large problem

In merge sort we:

    Divide the array into two (equal) halves (divide)
    Recursively sort the two halves
    Merge the two halves to form a sorted array (conquer)

Your browser does not support playing HTML5 video. You can instead. Here is a description of the content: Merge sort

Algorithm

The algorithm consists of two separate functions, merge_sort() and merge().

merge_sort() divides the input array into two halves, calls itself on each half, and then merges the two sorted halves back together in order.

The merge() function merges two already sorted lists back into a single sorted list. At the lowest level of recursion, the two "sorted" lists will each only have one element. Those single element lists will be merged into a sorted list of length two, and we can build from there.

In other words, all the "real" sorting happens in the merge() function.
merge_sort() pseudocode

Input: A, an unsorted list of integers

    If the length of A is less than 2, it's already sorted so return it
    Split the input array into two halves down the middle
    Call merge_sort() twice, once on each half
    Return the result of calling merge(sorted_left_side, sorted_right_side) on the results of the merge_sort() calls

merge() pseudocode

Inputs: A and B. Two sorted lists of integers

    Create a new final list of integers.
    Set i and j equal to zero. They will be used to keep track of indexes in the input lists (A and B).
    Use a loop to compare the current elements of A and B. If an element in A is less than or equal to its respective element in B, add it to the final list and increment i. Otherwise, add the item in B to the final list and increment j. Continue until all items from one of the lists have been added.
    After comparing all the items, there may be some items left over in either A or B. Add those extra items to the final list.
    Return the final list.

Assignment

Our LockedIn influencers are complaining that when they sort their followers by follower count, it gets really slow if they have more than 1,000 followers (because we're using Bubble Sort). Let's speed it up for them with merge sort.

Complete the merge_sort and merge functions according to the described algorithms.

# `CH4-L1`

Bubble Sort

Wait, if the standard sorted() function exists, why should we learn to write a sorting algorithm from scratch?

In all seriousness, in this chapter we'll be building some of the most famous sorting algorithms from scratch because:

    It's good to understand how they work under the hood
    It's great algorithmic thinking practice
    It's fun! (at least for me)

Bubble sort is a very basic sorting algorithm named for the way elements "bubble up" to the top of the list.

Your browser does not support playing HTML5 video. You can instead. Here is a description of the content: Bubble sort

Bubble sort repeatedly steps through a slice and compares adjacent elements, swapping them if they are out of order. It continues to loop over the slice until the whole list is completely sorted. Here's the pseudocode:

    Set swapping to True
    Set end to the length of the input list
    While swapping is True:
        Set swapping to False
        For i from the 2nd element to end:
            If the (i-1)th element of the input list is greater than the ith element:
                Swap the (i-1)th element and the ith element
                Set swapping to True
        Decrement end by one
    Return the sorted list

Assignment

While our avocado toast influencers were happy with our search functionality, now they want to be able to sort all their followers by follower count. Bubble sort is a straightforward sorting algorithm that we can implement quickly, so let's do that!

Complete the bubble_sort function according to the described algorithm above.

# `CH3-L14`

Sorting Algorithms

Almost every action you take in a web app relies on sorted data. Just looking up a user's profile in a database likely relies on a sorted index (which we'll talk about in another course).

Fortunately, most programming languages provide their own standard sorting implementation. In Python, for example, we can use the sorted function:

``` py
items = [1, 5, 3]
print(sorted(items)) # [1, 3, 5]
```

Assignment

We need to sort influencers by vanity. Complete the vanity and vanity_sort functions.

The vanity function accepts an instance of an Influencer and returns their vanity score. The vanity score should be the number of links in their bio multiplied by 5, plus their number of selfies. (Links in bio are weighted more heavily)

The vanity_sort function should return a list of influencers, ordered by their vanity from least to greatest. You can pass a function as a named parameter called key to sorted to control the metric the sorting algorithm will use for comparisons.

# `CH3-L13`

Name Count

In LockedIn, we process tons of user's names. They are often structured as lists of lists. For example, a separate list of users for each influencer's followers.
Assignment

Complete the count_names function.

It should iterate over all the names in the nested list_of_lists and count all the instances of target_name, then return the count.
Observe

What's the time complexity of your solution? It should be O(n) on the total number of names, but O(mn) if you consider m to be the number of lists and n to be the average length of a list.

# `CH3-L12`

Order Log N

O(log(n)) algorithms are only slightly slower than O(1), but much faster than O(n). They do grow according to the input size, n, but only according to the log of the input.

``` py
O(n):
n 	time
8 	8 ms
64 	64 ms
1024 	1024 ms
1048576 	1048576 ms
```

``` py
O(log(n)):
n 	time
8 	3 ms
64 	6 ms
1024 	10 ms
1048576 	20 ms
```
Binary Search

A binary search algorithm is a common example of an O(log(n)) algorithm. Binary searches work on a pre-sorted list of elements.
Pseudocode

Given two inputs:

    A list of n elements sorted from least to greatest
    A target value:

Do the following:

    Set low = 0 and high = n - 1.
    While low <= high:
        Set median (the position of the middle element) to (low + high) // 2, which is the greatest integer less than or equal to (low + high) / 2
        If list[median] == target, return True
        Else if list[median] < target, set low to median + 1
        Otherwise set high to median - 1
    Return False

At each iteration of loop, we halve the list. Which makes the algorithm O(log(n)). In other words, to add one more step to the runtime, we'd have to double the size of the input. Binary searches are fast.
Assignment

We have a popular influencer using our LockedIn app, and she needs to be able to quickly search for posts from a particular day. This function will be the backbone of her search screen.

Complete the binary_search function. It should follow the algorithm as described above.

# `CH3-L11`

Order 1

O(1) means that no matter the size of the input, there is no growth in the runtime of the algorithm. This is also referred to as a "constant time" algorithm.

In Python, a dictionary offers the ability to look items up by key, which is an operation that is independent of the size of the dictionary:

``` py
# this is a constant time lookup
org = organizations[org_id]
```

Dictionary lookups are O(1). Which is one of the reasons dictionaries and dictionary-equivalents in other languages are used all over the place.
Assignment

We need to be able to search our LockedIn user base more quickly! Our users are complaining that the search bar is painfully slow. You'll notice that if you run the code in its current state, it will take a very long time.

The find_last_name function takes

    names_dict: a dictionary of first_name -> last_name.
    first_name: a string.

If first_name is a key in the dictionary, find_last_name returns the associated last name. If the key is not found, it returns None.

Write the function so that it runs quickly! It should be O(1).

# `CH3-L7`

Constants Don't Matter

Big-O notation only describes the theoretical growth rate of algorithms. It doesn't deal with the actual time an algorithm takes to run on a given machine. As such, when doing Big O analysis, we don't let ourselves get bogged down in details.

For example, take a look at the following functions:

``` py
def print_names_once(names):
    for name in names:
        print(name)

def print_names_twice(names):
    for name in names:
        print(name)
    for name in names:
        print(name)
```

As you would expect, print_names_once will take half the time to run as print_names_twice. And in the real world of software engineering, cutting speed in half is awesome. The funny thing about Big O analysis is that we don't care. We're academics™.

Both of the functions above have the same rate of growth, O(n). You might be tempted to say, "print_names_twice should be O(2 * n)" but you would be missing the whole point of Big O.

In Big O analysis we drop all constants because while they affect the runtime, they don't affect the change in the runtime.

    O(2 * n) -> O(n)
    O(10 * n^2) -> O(n^2)

# `CH3-L6`

O(nm)

O(nm) is very similar to O(n^2), but instead of a single input that we care about, there are two. If n and m increase at the same rate, then O(nm) is effectively the same as O(n^2). However, if n or m increases faster or slower, then it's useful to track their complexity separately.
Assignment

LockedIn needs a new tool that allows big brands to see how many of an influencer's followers are loyal to their brand. Complete the get_avg_brand_followers function. It takes two inputs:

    all_handles: a 2-dimensional list, or "list of lists" of strings representing user handles on a per-influencer basis.
    brand_name: a string.

get_avg_brand_followers returns the average number of handles that contain the brand_name across all the lists. Each list represents the audience of a single influencer.
Example Input/Output

Input:


``` py
all_handles = [
    ["cosmofan1010", "cosmogirl", "billjane321"],
    ["cosmokiller", "gr8", "cosmojane3"],
    ["iloveboots", "paperthin"]
]

brand_name = "cosmo"
```

Expected output: 1.33 (handles per influencer, because 4 handles contained "cosmo" and there are 3 lists)
Observe

Regarding Big O, the number of influencers (the number of lists) matters. That's our n. However, the average number of followers of each influencer (the average length of the lists) is just as important. That's our m.

# `CH3-L3`

O(n^2) - Order “N Squared”

O(n^2) grows in complexity much more rapidly. That said, for small and medium input sizes, these algorithms can still be very useful.

A common reason an algorithm falls into O(n^2) is by using a nested loop, where the number of iterations of each loop is equal to the number of items in the input:

``` py
for person_one in persons:
    for person_two in persons:
        # every combination of people
        # will go on a date... twice!
        go_on_date(person_one, person_two)
```

Assignment

LockedIn needs search capabilities! For now, we'll build something slow (and frankly awful) so we can see an n^2 algorithm in practice.

Complete the does_name_exist function. It should loop over all of the first/last name combinations in the first_names and last_names lists. If it finds a combination that matches the full_name it should return True. If the full name isn't found, it should return False instead.
Observe

When you run your completed code, notice how each successive call to does_name_exist takes quite a bit longer. Assuming the length of first_names and last_names is the same, each new name doesn't add n steps to the algorithm; the total number of steps grows quadratically with the size of the input, making the total work O(n^2).

If does_name_exist(10 names, 10 names) takes just 1 second to complete, then we can estimate:

``` py
does_name_exist(100 names, 100 names) =     100 seconds
does_name_exist(1000 names, 1000 names) =   10,000 seconds
does_name_exist(10000 names, 10000 names) = 1,000,000 seconds
```

# `CH3-L2`

O(n) - Order “n”

O(n) is very common - When the number of steps in an algorithm grows at the same rate as its input size, it's classified as O(n)

For example, our find min algorithm from earlier is O(n):

    Set min to positive infinity.
    For each number in the list, compare it to min. If it is smaller, set min to that number.
    min is now set to the smallest number in the list.

The input to the find min algorithm is a list of size n. Because we loop over each item in the input once, we add one step to our algorithm for each item in our list.

As we use find min with larger and larger inputs, the length of time it takes to execute the function grows at a steady linear pace. We can reasonably estimate the time it will take to run, based on a previous measurement. If we find that:
``` py
Input size 	        Time to run
find_min(10 items) 	2 ms
```

Then we can estimate the following:
``` py
Input size 	            Time to run
find_min(100 items) 	  20 ms
find_min(1000 items) 	  200 ms
find_min(10000 items) 	2000 ms
```
Assignment

At LockedIn, we now need to display to our users the people who follow them with the highest engagement count. This will help them know which of their followers they should follow back.

Complete the find_max function. It should take a list of integers and return the largest value in the list.

The "runtime complexity" (aka Big O) of this function should be O(n).

# `CH3-L1`

Big O Notation

There are a lot of existing algorithms; some are fast and some are slow. Some use lots of memory. It can be hard to decide which algorithm is the best to solve a particular problem.

"Big O" analysis (pronounced "Big Oh", not "Big Zero") is one way to compare the practicality of algorithms by classifying their time complexity.

    Big O is a characterization of algorithms according to their worst-case growth rates

We write Big-O notation like this:

O(formula)

Where formula describes how an algorithm's run time or space requirements grow as the input size grows.

    O(1) - constant
    O(log n) - logarithmic
    O(n) - linear
    O(n^2) - squared
    O(2^n) - exponential
    O(n!) - factorial

The following chart shows the growth rate of several different Big O categories. The size of the input is shown on the x axis and how long the algorithm will take to complete is shown on the y axis.

-- source

As the size of inputs grows, the algorithms become slower to complete (take longer to run). The rate at which they become slower is defined by their Big O category.

For example, O(n) algorithms slow down more slowly than O(n^2) algorithms.

Your browser does not support playing HTML5 video. You can instead. Here is a description of the content: Big O Notation Explainer Video

The Worst Big-O Category?

The algorithms that slow down the fastest in our chart are the factorial and exponential algorithms, or O(n!), and O(2^n).

# `CH2-L15`

Logarithmic Scale

In some cases, data can span several orders of magnitude, making it difficult to visualize on a linear scale. A logarithmic scale can help by compressing the data so that it's easier to understand.

For example, at LockedIn we have influencers with follower counts ranging from 1 to 1,000,000,000. If we want to plot the follower count of each influencer on a graph, it would be difficult to see the differences between the smaller follower counts. We can use a logarithmic scale to compress the data so that it's easier to visualize.
Assignment

Write a function log_scale(data, base) that takes a list of positive numbers data, and a logarithmic base, and returns a new list with the logarithm of each number in the original list, using the given base.

You may want to use the math.log() function.

Example:

``` py
log_scale([1, 10, 100, 1000], 10)
# Output: [0.0, 1.0, 2.0, 3.0]

log_scale([1, 2, 4, 8], 2)
# Output: [0.0, 1.0, 2.0, 3.0]
```

# `CH2-L14`

Exponential Decay

In physics, exponential decay is a process where a quantity decreases over time at a rate proportional to its current value.

We've found that LockedIn influencers tend to lose followers similarly. This means that the more followers you have, the faster you lose them.
Assignment

Complete the decayed_followers function.

It calculates the final value of a quantity after a certain time has passed, given its initial value and a rate of decay. Return the remaining followers.

``` py
remaining_total = quantity * ( retention_rate ^ time )
```

The retention_rate is the opposite of fraction_lost_daily. If an influencer lost 0.2 (or 20%) of their followers each day, then the retention rate would be 0.8 (or 80%).
Example

With these parameters:

    intl_followers = 100
    fraction_lost_daily = 0.5

Then we expect these results:

    After 0 days: 100 followers
    After 1 day: 50 followers
    After 2 days: 25 followers
    After 3 days: 12.5 followers (rounded down)

This isn't the exact formula shown on Wikipedia, but it's the same idea.

# `CH2-L11`

Factorials

We're almost done with the math that you'll need for this course! Just one last thing... factorials.

The factorial of a positive integer n, written n!, is the product of all positive integers less than and equal to n.

5! = 5 * 4 * 3 * 2 * 1 = 120

The results of a factorial grow even faster than exponentiation!

n! grows faster than 2^n:

``` py
n   n! 	 2^n
-----------
2 |	2 	| 4
3 |	6 	| 8
4 |	24 	| 16
5 |	120 | 32
6 |	720 | 64
-----------
```

Assignment

Influencers need to be able to schedule posts to be published in the future. We've found that the order in which the posts are published drastically affects their performance.

Complete the num_possible_orders function. It takes the number of posts an influencer has in their backlog as input and returns the total number of possible orders in which we could publish the posts.
Tip

Factorials are useful whenever you're trying to count how many ways a collection can be ordered. For example, how many different ways can a deck of cards be arranged?

    The first card could be any of the 52 cards.
    The second card can be any of the 51 remaining cards.
    The third card can be any of the 50 remaining cards, and so on.

That means the total number of possibilities is the 52 options multiplied by 51 options multiplied then by 50 options, and so on.

52 * 51 * 50 ... * 2 * 1

Or in other words, the number of possible combinations for a deck of cards is 52!, or 80,658,175,170,943,878,571,660,636,856,403,766,975,289,505,440,883,277,824,000,000,000,000 (I didn't count the zeros but I think this is correct).

# `CH2-L8`

Logarithm Quiz

Exponents grow very quickly, and logarithms grow very slowly. A logarithm is the inverse of an exponent.

Generally speaking, it's nice when we can write code that uses log(n) time to run, where n is the amount of data to process. For example, let's say we have a list of 1,000,000 users, and we want to write an algorithm that finds the user with the most followers.

If it takes 1 millisecond to check one user (let's just pretend), a linear algorithm would take 1,000,000 milliseconds, or about 16 minutes and 40 seconds.

A quadratic algorithm (exponent) would take 1,000,000,000,000 milliseconds, or about 31.7 years.

However, a logarithmic algorithm would only take 20 milliseconds! Here's a table to illustrate the difference:
``` py
Input Size 	Linear (n*2) 	Quadratic (n^2) 	    Log (log2(n))
10 	        20 ms 	      100 ms 	              3 ms
100 	      200 ms 	      10,000 ms 	          7 ms
1,000 	    2,000 ms 	    1,000,000 ms 	        10 ms
10,000 	    20,000 ms 	  100,000,000 ms 	      14 ms
100,000 	  200,000 ms 	  10,000,000,000 ms 	  17 ms
1,000,000 	2,000,000 ms 	1,000,000,000,000 ms 	20 ms
```

# `CH2-L7`

Logarithms

A logarithm is the inverse of an exponent.

24 = 16

log216 = 4

"log216" can be read as "log base 2 of 16", and means "the number of times 2 must be multiplied by itself to equal 16".

"log216" might also be written as log2(16)

Some more examples:
``` py
Logarithm 	Result
log22 	    1
log24 	    2
log28 	    3
log216 	    4
log1010 	  1
log10100 	  2
log101000 	3
log1010000 	4
```

Your browser does not support playing HTML5 video. You can instead. Here is a description of the content: What is a logarithm

Python Syntax

There isn't a language-level operator to calculate a logarithm, but we can import the math library and use the math.log() function.

``` py
import math

print(f"Logarithm base 2 of 16 is: {math.log(16, 2)}")
# Logarithm base 2 of 16 is: 4.0
```

Assignment

Let's create an "influencer score". It will be a small number (like less than 100) that will give influencers a metric for comparing their social media success against their peers.

Complete the get_influencer_score function. An influencer score is their average engagement percentage multiplied by log base 2 of their follower count.

# `CH2-L5`

Non-Linear Growth

Exponents are important to understand when it comes to the execution speed of an algorithm. If the number of operations grows quickly as the amount of input data increases, the algorithm will become slower and slower.
``` py
Linear 	    Quadratic
2 * 2 = 4 	2 ** 2 = 4
3 * 2 = 6 	3 ** 2 = 9
4 * 2 = 8 	4 ** 2 = 16
5 * 2 = 10 	5 ** 2 = 25
6 * 2 = 12 	6 ** 2 = 36
7 * 2 = 14 	7 ** 2 = 49
8 * 2 = 16 	8 ** 2 = 64
9 * 2 = 18 	9 ** 2 = 81
```

    The doubling formula, 2*x, results in linear or straight growth.
    The quadratic formula, x^2, keeps growing faster and faster.

What Does This Have to Do With Code?

Generally we try to avoid writing code that causes the usage of a resource to grow quadratically (with an exponent).

    Sometimes that's a lot of computations (CPU utilization / slowness).
    Sometimes that's a lot of memory usage (RAM utilization)
    Sometimes that's a large storage requirement (disk space)

A notable exception is in cryptography and security: we want to force attackers to waste resources trying to get at our information.

# `CH2-L4`

Exponents Grow

Exponents grow very large very quickly. Let's take a look at an example of them doing that, in code.
Assignment

While the influencers who use our platform are really great at taking selfies, most aren't super great at math. We need to write a tool that predicts an influencer's follower growth over time.

Complete the get_follower_prediction function.

    "fitness" influencers: follower count quadruples each month
    "cosmetic" influencers: follower count triples each month
    All other influencers: follower count doubles each month

For example, if a fitness influencer starts with 10 followers, then after 1 month they should have 40 followers. After 2 months, they would have 160 followers; etc.

Use a geometric sequence formula that's slightly modified for this problem: total = a1 * r^n

# `CH2-L1`

Exponents

I promise we'll get to how this relates to coding, but first we need to review some math stuff.

An exponent indicates how many times a number is to be multiplied by itself.

For example:

``` py
53 = 5 * 5 * 5 = 125
```

Sometimes exponents are also written using the caret symbol (^):

``` py
5^3 = 53
```
Exponent Syntax

The ** operator calculates an exponent in Python. (Why not the ^ operator? Blame Fortran.)

``` py
square = 2 ** 2
# square = 4

cube = 2 ** 3
# cube = 8
```

Your browser does not support playing HTML5 video. You can instead. Here is a description of the content: Exponents and power operator

Assignment

In the social media industry, there is a concept called "spread": how much a post spreads due to "reshares" after all of the original author's followers see it. As it turns out, social media posts spread at an exponential rate! We've found that the estimated spread of a post can be calculated with this formula:

``` py
estimated_spread = average_audience_followers * ( num_followers ^ 1.2 )
```

In the formula above, average_audience_followers is an average calculated from each number within the audiences_followers argument - which is a list containing the individual follower counts of the author's followers. For example, if audiences_followers = [2, 3, 2, 19], then:

    the author has 4 total followers
    each follower has their own 2, 3, 2, and 19 followers, respectively.

Complete the get_estimated_spread function by implementing the formula above. The only input is audiences_followers, which is a list of the follower counts of all the followers the author has. Return the estimated spread. If the audiences_followers list is empty, return 0.

# `CH1-L6`

Average

We now need a way to show our LockedIn influencers the average follower count of the people they follow. This will help them know if they're following people who are more or less popular than them.
Assignment

Complete the average_followers function. It should return the average of the given list of numbers.

# `CH1-L5`

Simple Algorithms

If you've heard (usually exaggerated) stories about Leetcode and whiteboarding interviews, you might hear the word "algorithm" and think it's synonymous with "hard problem." That's really not the case, and believing it will only psych you out.

    We suffer more often in imagination than in reality

    -- Seneca

Algorithms, like anything else, can be understood by breaking them down piece by piece. Take a look at the following algorithm for adding two numbers--it's dead simple:

    Start with input variables a and b
    Add a and b using the + operator, and assign the result to a new variable, sum
    Return the sum variable

Assignment

For the LockedIn influencer dashboard, we need to calculate the total reach of a group of influencers to estimate how many views a post will get if they all share it.

Complete the sum function. It's a slightly modified version of the algorithm above. Instead of just two numbers, a and b, it accepts a list of numbers and returns the sum of all of them.

# `CH1-L3`

What Is an Algorithm?

In the context of computer science, an algorithm is a finite sequence of well-defined, computer-implementable instructions. In short, an algorithm is:

    Defined: there is a specific sequence of steps that performs a task
    Unambiguous: there is a "correct" and "incorrect" interpretation of the steps
    Implementable: it can be executed using software and hardware

Your browser does not support playing HTML5 video. You can instead. Here is a description of the content: What are algorithms

Algorithms are usually written in "pseudocode" (pronounced "sue-dough-code") because an algorithm is a higher-level description of a solution to a problem. An algorithm doesn't care if it's implemented in Python, Go, TypeScript, or (gasp) Java. Pseudocode is just plain English that describes the steps of the algorithm.

Here's some pseudocode for a mystery algorithm:

    Start with an original string called S and a new empty string called R.
    Loop through S from its last character to its first character, and for each one, add it to the end of R.
    Once you’ve processed all the characters, return R.

# `CH1-L1`

Welcome to Data Structures and Algorithms

The terms "data structures" and "algorithms" were designed to scare young CS students into eating their vegetables. After this course, you'll come to see there is nothing to fear.
Goals of This Course

    Learn to think algorithmically. Break problems down into easier-to-solve parts.
    Learn to think about how to organize data for more efficient access. Break problems down into data models that make sense.
    Learn and practice performance optimization. Make your code run faster and more efficiently, even with more data.

What Is a Data Structure?

Data structures are just organizational tools that allow for more advanced algorithms. You're already familiar with some of the simplest data structures:

    Lists: Ordered collections of data
    Dictionaries: Key -> value mappings
    Sets: Unordered collections of unique data

In this course we'll be exploring when you should use each of these, but we'll also cover more advanced structures like stacks, queues, and trees.
What Is an Algorithm?

An "algorithm" is just a set of instructions that can be carried out to solve a problem. People use algorithms all the time without even realizing it. Practically every function you write in code is an algorithm (well, kinda), even if it's a simple one.

We are going to start by focusing on algorithms, then move onto data structures. While it may sound complicated, you'll be introduced to these concepts step by step.
A Word of Warning

Don't worry about memorizing this stuff. In particular, don't worry about memorizing the algorithms and data structures themselves. My philosophy is that it's mostly a waste of time to memorize anything that's a Google search away.

Instead, focus on understanding how DSA works at the moment. You should understand what your code is doing and why - but that doesn't mean you need to memorize the code itself.

Good luck.
