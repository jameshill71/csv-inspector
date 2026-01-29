#! /usr/bin/env python3
import argparse  # Used for parsing command-line arguments
import csv  # Used for reading CSV files safely and correctly


def sort_key(row, sort_idx):
    cell = row[sort_idx].strip()
    # Try numeric first (handles "9.99", "120", etc.)
    try:
        return float(cell)
    except ValueError:
        return cell.lower()


def inspect_csv(
    filename,
    preview_rows=5,
    show_columns=False,
    filters=None,
    contains=None,
    output_file=None,
    sort_col=None,
):
    """
    Inspects a CSV file and prints structured information about it.

    Supports:
    - Column inspection
    - Row counting
    - Previewing rows
    - Filtering rows and using column=value syntax
    - Skipping malformed rows safely

    Args:
        filename (str): Path to the CSV file.
        preview_rows (int): Number of rows to preview in output.
        show_columns (bool): If True, show only column names and exit.
        filters (list[str] | None): One or more filters like ["category=Electronics", "supplier=Anker"].
        contains (list[str] | None): One or more substring filters like ["name=usb", "supplier=logi"].
        output_file (str | None): Write matching rows to a new CSV file.
        sort_col (str | None): Sort target column

    Returns:
        None
    """
    # Counter for valid rows (or matching rows if filtering is active)
    row_count = 0
    # Counter for malformed rows
    bad_rows = 0
    # List to store preview rows for display
    preview = []
    # List to store matching rows
    matches = []

    # open the CSV file safely
    with open(filename, newline="", encoding="utf-8") as file:
        reader = csv.reader(file)

        # Read the header row (first row in CSV)
        header = next(reader, None)

        # If file is empty, exit early
        if header is None:
            print("The file is empty.")
            return
        # Normalize Header
        header = [col.strip() for col in header]

        # Build a mapping of column name -> column index
        col_map = {col.strip().lower(): i for i, col in enumerate(header)}

        active_filters = []
        if filters:
            for expr in filters:
                if "=" not in expr:
                    print('Filter must look like column=value (example: --filter "category=Electronics")')
                    return
                
                col, val = expr.split("=",1)
                col = col.strip().lower()
                val = val.strip().lower()

                if col not in col_map:
                    print(f"Unknown column: {col}")
                    print("Valid columns are:")
                    for i,h in enumerate(header):
                        print(f"{i}: {h.strip()}")
                    return
                
                # Compile filter into (column_index, wanted_value)
                active_filters.append((col_map[col], val))
        
        active_contains = []
        if contains:
            for expr in contains:
                if "=" not in expr:
                    print('Contains must look like column=text (example: --contains "name=usb")')
                    return

                col, val = expr.split("=", 1)
                col = col.strip().lower()
                val = val.strip().lower()

                if col not in col_map:
                    print(f"Unknown column in --contains: {col}")
                    print("Valid columns are:")
                    for i, h in enumerate(header):
                        print(f"{i}: {h.strip()}")
                    return

                idx = col_map[col]
                active_contains.append((idx, val))


        # Validate the sort column
        sort_idx = None
        if sort_col:
            sort_col = sort_col.strip().lower()
            if sort_col not in col_map:
                print(f"Unknown sort column: {sort_col}")
                print("Valid columns are:")
                for i, col in enumerate(header):
                    print(f"{i}: {col.strip()}")
                return
            sort_idx = col_map[sort_col]

        # Total number of columns in CSV
        col_count = len(header)

        # If user only requested column listing, print and exit
        if show_columns:
            print(f"\nColumns ({col_count}):")
            print("-" * 12)
            for i, col in enumerate(header):
                print(f"{i}: {col.strip()}")
            return

        # --------------------
        # Read + filter rows
        # --------------------

        # Process each data row in the CSV
        for row in reader:
            # Skip malformed rows that don't match header length
            if len(row) != col_count:
                bad_rows += 1
                continue

            # If filtering is active, apply filter
            # Exact filters
            if active_filters:
                if not all(row[idx].strip().lower() == val for idx, val in active_filters):
                    continue

            # Contains filters
            if active_contains:
                if not all(val in row[idx].strip().lower() for idx, val in active_contains):
                    continue

            # Row is valid and matches filter (if any)
            matches.append(row)

        # --------------------
        # Sort (if requested)
        # --------------------
        if sort_idx is not None:
            matches.sort(key=lambda r: sort_key(r, sort_idx))

        # Counts + preview are based on final matches
        row_count = len(matches)
        preview = matches[:preview_rows]

        # --------------------
        # Write output (if requested)
        # --------------------
        written_rows = 0
        if output_file:
            with open(output_file, "w", newline="", encoding="utf-8") as out:
                writer = csv.writer(out)
                writer.writerow(header)
                writer.writerows(matches)
                written_rows = len(matches)

        # --------------------
        # Output Section
        # --------------------

        title = "CSV INSPECTION REPORT"
        print(f"\n{title}")
        print("-" * len(title))
        print(f"\nFile: {filename}\n")

        # Print column list
        print(f"Columns ({col_count}):")
        for col in header:
            print(f"- {col.strip()}")

        # Print filter info if active
        if active_filters:
            print("\nFilters:")
            for idx, val in active_filters:
                print(f"- {header[idx].strip()}={val}")
        
        if active_contains:
            print("\nContains:")
            for idx, val in active_contains:
                print(f"- {header[idx]} contains '{val}'")

        if sort_idx is not None:
            print(f"\nSort: {sort_col} (numeric-aware)")

        # Label rows 
        has_constraints = bool(active_filters or active_contains)
        label = "Matching rows" if has_constraints else "Valid Rows"
        preview_label = "matches" if has_constraints else "rows"

        print(f"\n{label}: {row_count}")
        print(f"Bad Rows skipped: {bad_rows}\n")

        if output_file:
            print(f"Output written: {output_file} ({written_rows} rows)")

        print(f"\nPreview (first {len(preview)} {preview_label}):")

        # Format header line
        header_line = " | ".join(header)
        print(header_line)
        print("-" * len(header_line))

        # Print preview rows
        for row in preview:
            print(" | ".join(cell.strip() for cell in row))

        # Confirm number of rows written to output file
        if output_file:
            print(f"\nWrote {written_rows} row(s) to: {output_file}")


def main():
    """
    Entry point for the CSV inspection tool.
    Handles command-line arguments and dispatches the inspector.
    """
    parser = argparse.ArgumentParser()

    # Required positional argument: CSV filename
    parser.add_argument("filename")

    # Optional flags
    parser.add_argument(
        "--sort",
        dest="sort_col",
        help='Sort rows by a column name (example: --sort "price")',
    )
    parser.add_argument("--output", help="Write matching rows to a CSV file")
    parser.add_argument("--columns", action="store_true")
    parser.add_argument("--preview", type=int, default=5)
    parser.add_argument(
        "--filter",
        dest="filters",
        action="append",
        help='Repeatable. Example: --filter "category=Electronics" --filter "supplier=Anker"',
    )
    parser.add_argument(
        "--contains",
        action="append",
        dest="contains",
        help='Substring filter: column=text (example: --contains "name=usb")',
    )

    # Parse CLI arguments
    args = parser.parse_args()

    # Call inspection engine
    inspect_csv(
        args.filename,
        preview_rows=args.preview,
        show_columns=args.columns,
        filters=args.filters,
        contains=args.contains,
        output_file=args.output,
        sort_col=args.sort_col,
    )


# Script entry point
if __name__ == "__main__":
    main()
