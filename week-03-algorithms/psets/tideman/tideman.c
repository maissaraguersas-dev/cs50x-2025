// Problem Set 3 — Tideman (CS50x 2025)
// Distribution code © CS50; implemented by Messara Guersas.

#include <cs50.h>
#include <stdio.h>
#include <string.h>

// Max number of candidates
#define MAX 9

// preferences[i][j] is number of voters who prefer i over j
int preferences[MAX][MAX];

// locked[i][j] means i is locked in over j
bool locked[MAX][MAX];

// Each pair has a winner, loser
typedef struct
{
    int winner;
    int loser;
} pair;

// Array of candidates
string candidates[MAX];
pair pairs[MAX * (MAX - 1) / 2];

int pair_count;
int candidate_count;

// Function prototypes
bool vote(int rank, string name, int ranks[]);
void record_preferences(int ranks[]);
void add_pairs(void);
void sort_pairs(void);
void lock_pairs(void);
void print_winner(void);

int main(int argc, string argv[])
{
    // Check for invalid usage
    if (argc < 2)
    {
        printf("Usage: tideman [candidate ...]\n");
        return 1;
    }

    // Populate array of candidates
    candidate_count = argc - 1;
    if (candidate_count > MAX)
    {
        printf("Maximum number of candidates is %i\n", MAX);
        return 2;
    }
    for (int i = 0; i < candidate_count; i++)
    {
        candidates[i] = argv[i + 1];
    }

    // Clear graph of locked in pairs
    for (int i = 0; i < candidate_count; i++)
    {
        for (int j = 0; j < candidate_count; j++)
        {
            locked[i][j] = false;
        }
    }

    pair_count = 0;
    int voter_count = get_int("Number of voters: ");

    // Query for votes
    for (int i = 0; i < voter_count; i++)
    {
        // ranks[i] is voter's ith preference
        int ranks[candidate_count];

        // Query for each rank
        for (int j = 0; j < candidate_count; j++)
        {
            string name = get_string("Rank %i: ", j + 1);

            if (!vote(j, name, ranks))
            {
                printf("Invalid vote.\n");
                return 3;
            }
        }

        record_preferences(ranks);

        printf("\n");
    }

    add_pairs();
    sort_pairs();
    lock_pairs();
    print_winner();
    return 0;
}

// Update ranks given a new vote
bool vote(int rank, string name, int ranks[])
{
    // Map the name to a candidate index at this rank
    for (int i = 0; i < candidate_count; i++)
    {
        if (strcmp(candidates[i], name) == 0)
        {
            ranks[rank] = i;
            return true;
        }
    }
    return false;
}

// Update preferences given one voter's ranks
void record_preferences(int ranks[])
{
    // Every higher-ranked candidate is preferred over every lower-ranked one
    for (int i = 0; i < candidate_count; i++)
    {
        for (int j = i + 1; j < candidate_count; j++)
        {
            preferences[ranks[i]][ranks[j]]++;
        }
    }
    return;
}

// Record pairs of candidates where one is preferred over the other
void add_pairs(void)
{
    // A pair exists only when the head-to-head is not tied
    for (int i = 0; i < candidate_count; i++)
    {
        for (int j = i + 1; j < candidate_count; j++)
        {
            if (preferences[i][j] > preferences[j][i])
            {
                pairs[pair_count].winner = i;
                pairs[pair_count].loser = j;
                pair_count++;
            }
            else if (preferences[j][i] > preferences[i][j])
            {
                pairs[pair_count].winner = j;
                pairs[pair_count].loser = i;
                pair_count++;
            }
        }
    }
    return;
}

// Sort pairs in decreasing order by strength of victory
void sort_pairs(void)
{
    // Selection sort on margin of victory (stable in practice for this data)
    for (int i = 0; i < pair_count; i++)
    {
        int best = i;
        for (int j = i + 1; j < pair_count; j++)
        {
            int mj = preferences[pairs[j].winner][pairs[j].loser];
            int mb = preferences[pairs[best].winner][pairs[best].loser];
            if (mj > mb)
            {
                best = j;
            }
        }
        if (best != i)
        {
            pair tmp = pairs[i];
            pairs[i] = pairs[best];
            pairs[best] = tmp;
        }
    }
    return;
}

// Does the loser (directly or transitively) already beat the winner?
// If so, adding winner->loser would close a cycle.
static bool creates_cycle(int winner, int loser)
{
    // Direct edge from loser back to winner closes a cycle
    if (locked[loser][winner])
    {
        return true;
    }
    // Follow every edge out of the loser: if any of them leads
    // (transitively) back to the winner, the new edge would close a cycle
    for (int k = 0; k < candidate_count; k++)
    {
        if (locked[loser][k] && creates_cycle(winner, k))
        {
            return true;
        }
    }
    return false;
}

// Lock pairs into the candidate graph in order, without creating cycles
void lock_pairs(void)
{
    for (int p = 0; p < pair_count; p++)
    {
        int w = pairs[p].winner;
        int l = pairs[p].loser;
        if (!creates_cycle(w, l))
        {
            locked[w][l] = true;
        }
    }
    return;
}

// Print the winner of the election
void print_winner(void)
{
    // The source of the graph: the candidate no one points at
    for (int i = 0; i < candidate_count; i++)
    {
        bool pointed_at = false;
        for (int j = 0; j < candidate_count; j++)
        {
            if (locked[j][i])
            {
                pointed_at = true;
                break;
            }
        }
        if (!pointed_at)
        {
            printf("%s\n", candidates[i]);
        }
    }
    return;
}
