# Python algorithm exercises

Python solutions to two classic problems: the maximum product of three numbers in a list, and the median of two sorted arrays.

## What it does

Each file is a standalone script. The maximum-product files and the median files are variants of the same problem, written in different ways.

**Maximum product of three numbers**

- `max_product_of_three_forward.py`: one pass that tracks the three largest and two smallest values. Time O(n), extra space O(1).
- `max_product_of_three_count_sort.py`: counting sort, then compares the product of the three largest values with the product of the largest value and the two smallest. Time O(n + k), where k = max − min + 1. It sorts the input list in place.
- `max_product_of_three_input.py`: the same one-pass idea, reading the list size and values from the keyboard.
- `max_product_of_three_validated_input.py`: the same as above, but asks again when the input is not a number.

**Median of two sorted arrays**

- `median_bubble_sort.py`: joins the two arrays, sorts them with bubble sort, and takes the middle value. Time O(n²) on the combined length.
- `median_merge_sort.py`: reads both arrays from the keyboard, merge-sorts the combined list, and prints the median. Time O(n log n).
- `median_merge_no_builtins.py`: merges two sorted arrays with two pointers, using its own length and append helpers instead of `len()` and `append()`.
- `median_interactive_input.py`: reads two comma-separated lists of integers and prints them. See the limitation below about the median line.
- `median_pseudocode.txt`: pseudocode for the median approach.

## How to run

The scripts use only the Python standard library, so there is nothing to install. Run them with Python 3:

```bash
python3 max_product_of_three_forward.py
python3 median_bubble_sort.py
```

Scripts that ask for input read one value per line:

```bash
printf '3\n3\n1\n3\n5\n2\n4\n6\n' | python3 median_merge_sort.py
```

## Example run

Output from running the scripts in this repository:

```bash
python3 max_product_of_three_forward.py
# 300

python3 median_bubble_sort.py
# 3.5
```

## Complexity

| File | Time | Extra space |
| --- | --- | --- |
| `max_product_of_three_forward.py` | O(n) | O(1) |
| `max_product_of_three_count_sort.py` | O(n + k), k = max − min + 1 | O(n + k) |
| `max_product_of_three_input.py` | O(n) | O(1) |
| `max_product_of_three_validated_input.py` | O(n) | O(1) |
| `median_bubble_sort.py` | **O(n²)** (bubble sort on m + n items) | O(m + n) |
| `median_merge_sort.py` | O(n log n) | O(n log n) |
| `median_merge_no_builtins.py` | **O(n²)** in this version | O(m + n) |
| `median_interactive_input.py` | **O(n²)** in this version | O(m + n) |

Two notes on the table:

- In `median_merge_no_builtins.py` and `median_interactive_input.py`, the helper `my_len` walks the whole list and is called in every loop condition. That makes each loop O(n²) overall, even though the merge itself is a single pass.
- Counting sort is fast only when the value range k is small. A list with values spread over a large range needs a very large count array.

## What was checked

Each script was run once with `python3`:

| Script | Input | Output | Expected |
| --- | --- | --- | --- |
| `max_product_of_three_forward.py` | built-in `[1, 10, 2, 6, 5, 3]` | `300` | 10 × 6 × 5 |
| `max_product_of_three_count_sort.py` | built-in `[1, 2, 3, -10, -15]` | `450` | −10 × −15 × 3 |
| `max_product_of_three_input.py` | `-5 -4 -3 -2` | `-24.0` | −2 × −3 × −4 |
| `max_product_of_three_validated_input.py` | `1 10 2 6 5` | `300.0` | 10 × 6 × 5 |
| `median_bubble_sort.py` | built-in `[1, 2, 3]` and `[4, 5, 6]` | `3.5` | (3 + 4) / 2 |
| `median_merge_sort.py` | `[1, 3, 5]` and `[2, 4, 6]` | `3.5` | (3 + 4) / 2 |
| `median_merge_no_builtins.py` | built-in `[1, 2, 3, 7]` and `[1, 4, 5, 6]` | `3.5` | (3 + 4) / 2 |
| `median_interactive_input.py` | `1,2,3` and `4,5` | `Median: 3.5` | fixed example, see below |

Two small fixes were made while checking:

- `max_product_of_three_input.py`: the max and min starting values were `float()` (0.0), which gave wrong answers when all numbers were negative. They now start at `-inf` and `inf`.
- `median_merge_sort.py`: the check for the second array's size tested `s1` instead of `s2`.

Not verified: there are no automated tests, and the scripts were not compared against a brute-force solution on random input. Empty lists, duplicate values, and very large inputs were not tested.

## Limitations

- `max_product_of_three_count_sort.py` changes the list it is given (it writes the sorted values back into it).
- `median_interactive_input.py` prints the median of a fixed example (`[5, 6]` and `[1, 2]`), not of the lists the user typed.
- The max-product functions expect numbers. With fewer than three numbers they multiply what is there.
- Only short example inputs were run. Bubble sort and the O(n²) helper loops will be slow on large inputs.

## Project structure

```
.
├── max_product_of_three_forward.py
├── max_product_of_three_count_sort.py
├── max_product_of_three_input.py
├── max_product_of_three_validated_input.py
├── median_bubble_sort.py
├── median_merge_sort.py
├── median_merge_no_builtins.py
├── median_interactive_input.py
├── median_pseudocode.txt
├── requirements.txt
├── LICENSE
└── README.md
```

## Team coursework

This is a team university coursework repository. The solutions are variants of the same two problems. The commit history lists Ali Alyan (`ali-ezz`) as the author of the commits. Team members' roles are not recorded here.

No external data sources are used.

## License

MIT. See [LICENSE](LICENSE).
