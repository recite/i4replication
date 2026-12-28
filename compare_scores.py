"""Compare saved scores offline from the repository root."""

import pandas as pd

DIMENSIONS = {
    "Reproduction": ("narrow replication", "reproduce"),
    "Robustness": ("robust", "robust"),
    "Materials": ("complete materials for replication", "data_complete"),
}


def has_abstract(text):
    return isinstance(text, str) and text.strip() not in {
        "",
        "No abstract is available for this item.",
        "Abstract not found",
    }


def main():
    raw = pd.read_csv("abstracts.csv").set_index("url", verify_integrity=True)
    model = pd.read_csv("abstracts_coded.csv")
    model = model.set_index("url", verify_integrity=True)
    manual = pd.read_csv("replication_of_specific_studies_coded.csv")
    # The manual spreadsheet ends with a separator and a Mean row.
    manual = manual.dropna(how="all").set_index("url", verify_integrity=True)
    manual = manual.drop(index="Mean")
    for frame in (manual, model):
        if set(frame.index) != set(raw.index):
            raise ValueError("The three files must cover the same URLs.")

    text = raw["abstract"]
    same = (
        text.map(has_abstract)
        & text.eq(manual["abstract"])
        & text.eq(model["abstract"])
    )
    print("Dimension Pairs Manual Model Mean_absolute_gap (scores × 100)")
    for label, (human_col, model_col) in DIMENSIONS.items():
        pairs = pd.concat([manual[human_col], model[model_col]], axis=1)
        if ((pairs < 0) | (pairs > 1)).any().any():
            raise ValueError(f"Out-of-range {label} score")
        pairs = pairs.loc[same].dropna()
        human, machine = pairs.iloc[:, 0], pairs.iloc[:, 1]
        gap = (human - machine).abs()
        means = [s.mean() * 100 for s in (human, machine, gap)]
        print(label, len(pairs), *(f"{value:.2f}" for value in means))


if __name__ == "__main__":
    main()
