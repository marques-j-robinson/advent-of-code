# Day 3: Perfectly Spherical Houses in a Vacuum

Run solution by executing:

```bash
python -m events.2015.day03.solution
```

## Part 1

Santa is delivering presents to an infinite two-dimensional grid of houses.

He begins by delivering a present to the house at his starting location, and then an elf at the North Pole calls him via radio and tells him where to move next. Moves are always exactly one house to the north (`^`), south (`v`), east (`>`), or west (`<`). After each move, he delivers another present to the house at his new location.

However, the elf back at the north pole has had a little too much eggnog, and so his directions are a little off, and Santa ends up visiting some houses more than once.

For example:

- `>` delivers presents to `2` houses: one at the starting location, and one to the east.
- `> ^>v<` delivers presents to `4` houses in a square, including twice to the house at his starting/ending location.
- `> ^v^v^v^v^v` delivers a bunch of presents to some very lucky children at only `2` houses.

## Problem Statement

How many houses receive **at least one present**?

## Algorithm

1. Keep track of houses, a set of coordinates starting wtih `{'0,0'}`
1. Loop through the directions
   - Add each location to the houses set
1. The answer is the length of the houses set

### Big O Notation

- Time O(n)
- Space O(n)

## Part 2

The next year, to speed up the process, Santa creates a robot version of himself, **Robo-Santa**, to deliver presents with him.

Santa and Robo-Santa start at the same location (delivering two presents to the same starting house), then take turns moving based on instructions from the elf, who is eggnoggedly reading from the same script as the previous year.

For example:

- `^v` delivers presents to `3` houses, because Santa goes north, and then Robo-Santa goes south.
- `^>v<` now delivers presents to `3` houses, and Santa and Robo-Santa end up back where they started.
- `^v^v^v^v^v` now delivers presents to `11` houses, with Santa going one direction and Robo-Santa going the other.

## Problem Statement

This year, how many houses receive **at least one present**?

## Algorithm

1. Keep track of houses, a set of coordinates starting wtih `{'0,0'}`
1. Loop through the directions
   - If location is odd, move santa
   - If location is even, move robo-santa
   - Add each location to the houses set
1. The answer is the length of the houses set

### Big O Notation

- Time O(n)
- Space O(n)
