# Week 5 Lab — Inheritance

## Problem statement (summary)
CS50x 2025, Week 5 lab (`psets/5/inheritance/`): simulate the inheritance of blood-type alleles over a three-generation family tree. Each person has two parents and two alleles (`A`, `B`, or `O`); grandparents get random alleles, and every child inherits one random allele from each parent. The program must also free the entire tree without leaks.

## Algorithmic approach
Built on CS50's distribution code. `create_family(generations)` allocates a `person` with `malloc`; when `generations > 1` it recursively creates both parents, then takes one random allele from each parent (`parents[i]->alleles[rand() % 2]`); at the base case parents are NULL and both alleles are `random_allele()`. `free_family` is a post-order traversal: free both parent subtrees recursively, then the node itself. The recursion naturally handles the 7-node tree (child, 2 parents, 4 grandparents).

## Complexity analysis
- **Time:** O(2^G) for a G-generation tree — here 2³−1 = 7 nodes; creation and freeing each visit every node once.
- **Space:** O(2^G) nodes on the heap plus O(G) recursion stack.
- **Memory correctness:** every `malloc` is matched by exactly one `free` (verified with valgrind: 0 bytes lost).

## Exact run command
```bash
cd week-05-data-structures/lab/inheritance
make inheritance
./inheritance
```
