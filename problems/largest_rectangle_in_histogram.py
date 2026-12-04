'''
Largest Rectangle in Histogram (#84)

Given an array of integers `heights` representing the heights of bars in a
histogram, where each bar has a width of 1, return the area of the largest
rectangle in the histogram.

E.g. heights = [2, 1, 5, 6, 2, 3] => 10

        *
      o o
      o o
      o o   *
  *   o o * *
  * * o o * *
'''

# Time: O(n)
# Auxiliary space: O(n)
def largest_rectangle_area(heights: list[int]) -> int:
    max_area = 0
    stack = []

    for bar_i, bar_h in enumerate(heights):
        left_edge = bar_i
        while stack and bar_h < stack[-1][1]:
            left_edge, closed_h = stack.pop()
            max_area = max(max_area, closed_h * (bar_i - left_edge))
        stack.append((left_edge, bar_h))

    while stack:
        left_edge, h = stack.pop()
        max_area = max(max_area, h * (len(heights) - left_edge))

    return max_area

'''
For each bar i, take the rectangle of height h[i] that extends left and right
until the next bar is shorter. The answer is the largest of these rectangles.
So for each bar, we need its previous shorter bar and its next shorter bar.
This suggests the use of a monotonic stack, which finds both for each bar in
one O(n) pass, compared to scanning outwards from every bar, which is O(n^2).

Scan left to right, keeping a stack of open rectangles (left edge, height).
When bar i arrives, pop every open rectangle taller than bar i: bar i is their
next shorter bar, so they can't extend any further. Close each one (compute its
area). Bar i's rectangle extends left over all of them, so its left edge is the
left edge of the last one popped (or i, if none were popped). Whatever is left
on top is not taller than bar i, so bar i stops there. Push (left edge, h[i]).

Popping everything taller before each push keeps the heights on the stack
non-decreasing. Rectangles still open at the end extend to the last bar.

Equal heights: if the rectangle left on top has the same height as bar i, bar
i's rectangle stops there instead of extending past it. That's fine: the equal
rectangle is still open, so it will extend right through bar i, and it already
covers everything to the left. It subsumes bar i's rectangle.

              *                          *
              * *                        * *
            * * * *                    * * * *
    * * x x x x x x x x x x    * * * * x x x x x x x x
    * * x x x x x x x x x x    * * * * x x x x x x x x
        i                 R            L       i     R
        L
'''

if __name__ == '__main__':
    heights = [2, 1, 5, 6, 2, 3]
    print(largest_rectangle_area(heights))

'''
Three simple examples (left bar extending into right bar):

      *  The left bar can extend into the right bar to make a rectangle of
    * *  height 1 and width 2.

    * *  The left bar can extend into the right bar to make a rectangle of
    * *  height 2 and width 2.

    *    The left bar cannot extend into the right bar because the right bar is
    * *  shorter. But the right bar can extend back into the left bar to make a
         rectangle of height 1 and width 2.

A more complicated example:

    Ideally, to find the largest rectangle that starts at index i and has
    height h[i], we would draw this rectangle all the way to the end. But
    really, if we run into a bar with a shorter height, we have to stop the
    rectangle right before it.

          *    Bar 3 cannot extend into bar 4; the largest height-4 rectangle
        * *    starting at 3 has width 1. Bar 2 cannot extend into bar 4; the
      * * * *  largest height-3 rectangle starting at 2 has width 2. But bar 4
    * * * * *  can extend back into bars 3 and 2 to make a rectangle of height
    0 1 2 3 4  2 and width 3, starting at 2. (There is no need to extend back
               further into bar 1 because bar 1 can already extend forward into
    bar 4.) Finally, there are three rectangles (i, h, w) that extend all the
    way to the end: (0, 1, 5), (1, 2, 4), and (2, 2, 3).

The optimal solution uses a monotonically increasing stack. As the bars are
linearly traversed, each height is pushed to the stack if it is greater than or
equal to the height at the top of the stack. Otherwise, heights are popped from
the stack until this condition is met, and each time a height is popped, an
area is calculated for the rectangle of that height that extends to the current
index. Indices are stored in the stack alongside heights in order to calculate
width. Once enough heights have been popped such that the new height can be
pushed to the stack, it is paired with the index of the most recently popped
height, to signify that the rectangle has "extended back" to that point. After
traversing the bars, pairs left in the stack represent rectangles that can be
drawn all the way to the end.

For each bar i, let j be the leftmost index such that every bar in h[j:i] is
taller than bar i (so j = i if bar i - 1 is not taller). Exactly one rectangle
is evaluated for bar i: the rectangle of height h[i] that spans from j up to
(but not including) the first bar right of i that is shorter than bar i, or to
the end.

      *               *
      * *   *         * *   *
    x x x x x       * x x x x
    x x x x x *     * x x x x *
    i                 j   i
'''
