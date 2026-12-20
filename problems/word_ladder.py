'''
Word Ladder (#127)

A transformation sequence from word `begin_word` to word `end_word` using a
dictionary `word_list` is a sequence of words `begin_word -> s_1 -> s_2 -> ...
-> s_k` such that:
    * Every adjacent pair of words differs by a single letter
    * Every `s_i` for `1 <= i <= k` is in `word_list` (`begin_word` does not
      need to be in `word_list`)
    * `s_k == end_word`

Given two words, `begin_word` and `end_word`, and a dictionary `word_list`,
return the number of words in the shortest transformation sequence from
`begin_word` to `end_word`, or 0 if no such sequence exists.

All given words have the same length and consist of lowercase letters.
`begin_word` and `end_word` are not equal. All words in `word_list` are unique.

1 <= word_list.length <= 5000
'''

from collections import defaultdict, deque

# Time: O(n*m^2) where n = number of words, m = word length
# Auxiliary space: O(n*m^2)
def ladder_length(begin_word: str, end_word: str, word_list: list[str]) -> int:
    if end_word not in word_list:
        return 0

    # Construct index (patterns -> matching words)
    adj = defaultdict(set)
    for word in word_list:
        for i in range(len(word)):
            regex = word[:i] + '*' + word[i+1:]
            adj[regex].add(word)

    # Traverse graph like it's a tree, in level over
    level = 1
    visited = {begin_word}
    q = deque([begin_word])
    while q:
        for _ in range(len(q)):
            word = q.popleft()
            for i in range(len(word)):
                regex = word[:i] + '*' + word[i+1:]
                for nb in adj[regex]:
                    if nb == end_word:
                        return level + 1
                    if nb not in visited:
                        visited.add(nb)
                        q.append(nb)
                del adj[regex]
        level += 1

    return 0

'''
This is a graph where words are connected by an edge if they differ by one
letter.

How would you construct an adjacency list for this? You could compare every
pair of words in word_list, letter by letter, but this would be O(n^2*m).

What do words that differ by one letter have in common? They share the same
wildcard pattern (*ot: hot, dot). Group words by pattern (pattern -> matching
words). Then, you can find a word's neighbors by generating its wildcard
patterns and then getting all the words that are grouped by those patterns.
This functions like an adjacency list, which you can BFS through to find the
shortest distance to the end_word.

---

Each word has len(word) patterns that represent the 26 * len(word) words that
it can transition to (e.g. hot -> *ot, h*t, ho*). Create a map from patterns to
words for all words in word_list. Perform a level-order traversal (because you
want the shortest path) through the tree described by this map (using a visited
set will prevent cycles, allowing you to interpret the map as a tree rather
than as a graph). After adding words from a pattern's bucket to the queue,
delete the bucket to prevent future searches from wasting time looking through
elements that have already been queued (this allows for O(n*m^2) time).

*ot  ->  [hot, dot, lot]    Patterns that hold 2 or more words create edges;
h*t  ->  [hot]              begin_word has an edge with any word in the buckets
ho*  ->  [hot]              it looks up.
d*t  ->  [dot]
do*  ->  [dot, dog]
*og  ->  [dog, log, cog]
d*g  ->  [dog]
l*t  ->  [lot]
lo*  ->  [lot, log]
l*g  ->  [log]
c*g  ->  [cog]
co*  ->  [cog]

       h*t          *ot           do*          *og
hit ──────── hot ──────── dot ──────── dog ──────── cog
              │                                     │
              │ *ot                            *og  │
              │                                     │
             lot ─────────────────────────── log ───┘
                             lo*
'''

if __name__ == '__main__':
    begin_word = 'hit'
    end_word = 'cog'
    word_list = ['hot', 'dot', 'dog', 'lot', 'log', 'cog']
    print(ladder_length(begin_word, end_word, word_list))

'''
If you need to figure out which items in a set of items are related / should be
connected, and the naive approach is to compare every pair of items, the
efficient approach is likely finding a key that related items share and
grouping by it (linear scan of list, process each item to figure out which
group it belongs to).
'''
