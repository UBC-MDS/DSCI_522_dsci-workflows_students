# Assign each student another group's project to peer review (DSCI 522, block 3).
#
# Copied from Daniel Chen's script in the instructor repo
# (DSCI_522_dsci-workflows_instructors/code/assign_peer_review.py).
#
# Changes for 2026-27: reads a local CSV (or a raw URL) given on the command line
# instead of a hardcoded tokenized URL, uses a fixed random seed so the result can
# be reproduced, drops the tqdm progress bar, and writes the output into data/.
# It also drops CL rows (CL == True) and any groups passed with --skip-groups:
# those rows are left out of the output, so they neither review nor get reviewed.
#
# Usage (from the repo root):
#   1. Download the lab sections CSV 
#   2. uv run python scripts/peer_review_assign.py
#      To leave out some groups (e.g. 43 and 44):
#      uv run python scripts/peer_review_assign.py --skip-groups 43 44
#      To read another path or raw URL:
#      uv run python scripts/peer_review_assign.py path/to/lab_sections.csv
#   3. Upload data/peer_review_block3_2026-27.csv to the lab-sections repo.

import argparse

import numpy as np
import pandas as pd

parser = argparse.ArgumentParser(description="Assign peer review groups.")
parser.add_argument(
    "input",
    nargs="?",
    default="data/lab_section_block3_2026-27.csv",
    help="lab sections CSV (local path or raw URL)",
)
parser.add_argument(
    "--skip-groups",
    nargs="+",
    type=int,
    default=[],
    metavar="N",
    help="group numbers to leave out completely (they review no one and no one reviews them)",
)
args = parser.parse_args()

OUTPUT = "data/peer_review_block3_2026-27.csv"
SEED = 522  # change it only if you want a different (but still reproducible) assignment

rng = np.random.default_rng(SEED)

df = pd.read_csv(args.input)
print(f"Read {len(df)} rows from {args.input}")

# Drop CL rows (CL == True). Works whether the column holds True/False or "TRUE"/"FALSE".
if "CL" in df.columns:
    is_cl = df["CL"].astype(str).str.strip().str.lower() == "true"
    print(f"Dropped {is_cl.sum()} CL rows")
    df = df[~is_cl]
else:
    print("Warning: no CL column found, so no CL rows were dropped")

# Drop the groups to skip
if args.skip_groups:
    missing = sorted(set(args.skip_groups) - set(df["group_num"]))
    if missing:
        print(f"Warning: these --skip-groups are not in the data: {missing}")
    is_skipped = df["group_num"].isin(args.skip_groups)
    print(f"Dropped {is_skipped.sum()} rows from groups {sorted(args.skip_groups)}")
    df = df[~is_skipped]

df = df.reset_index(drop=True)
print(f"Assigning reviews for {len(df)} students\n")

# Initialize the column for review assignments
df["group_to_review"] = None

ATTEMPTS = 500  # random student orders tried per lab; the most even one is kept


def assign_lab(lab_df):
    """Assign one lab in one random student order.

    Returns the assignment ({row index: group to review}) and a score
    (lower is better): first the most students from one group reviewing
    the same target, then the gap between the most and fewest reviewers
    any group receives.
    """
    # Get unique groups in this lab
    groups_in_lab = sorted(lab_df["group_num"].unique())

    # Track how many times each group has been assigned to review each target group
    # This helps satisfy constraint #3
    review_counts = {}  # (group_num, target_group) -> count

    # Track how many reviewers each group has received so far, so every group in
    # the lab gets about the same number of reviewers (added for 2026-27)
    received = {g: 0 for g in groups_in_lab}  # target_group -> count

    # Shuffle students to add randomness
    lab_indices = lab_df.index.tolist()
    rng.shuffle(lab_indices)

    assignment = {}
    for idx in lab_indices:
        student_group = lab_df.at[idx, "group_num"]

        # Get groups this student can review (same lab, not their own)
        available_groups = [g for g in groups_in_lab if g != student_group]

        # Score each available group, lowest score wins:
        #   1. how many times this student's group has already reviewed it
        #      (so students from the same group review different groups)
        #   2. how many reviewers it has received so far (so reviews are spread evenly)
        #   3. a random number to break ties (Daniel's version broke ties by the
        #      lowest group number, which gave low-numbered groups more reviewers)
        group_scores = []
        for target_group in available_groups:
            count = review_counts.get((student_group, target_group), 0)
            group_scores.append((count, received[target_group], rng.random(), target_group))

        group_scores.sort()

        # Assign the best-scoring group
        if group_scores:
            assigned_group = group_scores[0][-1]
            assignment[idx] = assigned_group

            # Update the counts
            key = (student_group, assigned_group)
            review_counts[key] = review_counts.get(key, 0) + 1
            received[assigned_group] += 1

    worst_pile_up = max(review_counts.values(), default=0)
    gap = max(received.values(), default=0) - min(received.values(), default=0)
    return assignment, (worst_pile_up, gap)


# Process each lab section separately, keeping the best of many random orders
for lab in df["lab"].unique():
    lab_df = df[df["lab"] == lab]
    best_assignment, best_score = None, None
    for _ in range(ATTEMPTS):
        assignment, score = assign_lab(lab_df)
        if best_score is None or score < best_score:
            best_assignment, best_score = assignment, score
    for idx, group in best_assignment.items():
        df.at[idx, "group_to_review"] = group

# Verify the assignments (before the int conversion, which fails on missing values)
print("Verification:")
print(f"1. All students assigned: {df['group_to_review'].notna().all()}")

# Convert to integer type
df["group_to_review"] = df["group_to_review"].astype(int)

print(f"2. No self-reviews: {(df['group_num'] == df['group_to_review']).sum() == 0}")

# Check constraint #3: count how many students from same group review same target
print("\n3. Distribution of reviews per group:")
for lab in df["lab"].unique():
    lab_df = df[df["lab"] == lab]
    print(f"\n{lab}:")
    for group in sorted(lab_df["group_num"].unique()):
        group_students = lab_df[lab_df["group_num"] == group]
        review_distribution = group_students["group_to_review"].value_counts()
        print(f"  Group {group}: {dict(review_distribution)}")

# Check 4: how many reviewers each group receives (should be about equal within a lab)
print("\n4. Number of reviewers each group receives:")
for lab in df["lab"].unique():
    received_counts = df[df["lab"] == lab]["group_to_review"].value_counts().sort_index()
    print(f"\n{lab} (min {received_counts.min()}, max {received_counts.max()}):")
    print("  " + ", ".join(f"Group {g}: {n}" for g, n in received_counts.items()))

df.to_csv(OUTPUT, index=False, na_rep="")
print(f"\nWrote {OUTPUT}")
