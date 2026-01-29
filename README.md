# CSV Tool (CLI Data Inspector)

A powerful, production-style command-line CSV inspection and transformation utility written in Python.
Built as a real-world data tooling project for backend/systems/data workflows.

This tool is designed to behave like a **professional internal data utility** you would find inside engineering, analytics, or operations teams.

---

## Why This Project Exists

Most real-world data work does not start with databases, dashboards, or web apps.

It starts with **messy CSV files**:

* exports from vendors
* logs
* inventory sheets
* reports
* scraped data
* internal tools

This project exists to demonstrate:

* systems thinking
* data validation
* pipeline-style processing
* CLI tooling design
* real-world filtering and transformation patterns
* composable command design
* production-grade error handling

It is intentionally built as a **tool**, not a toy script.

---

## Features

### Inspection

* CSV structure analysis
* Header extraction
* Column indexing
* Malformed row detection
* Row counting

### Filtering

* Exact matching:

  ```bash
  --filter "category=Electronics"
  ```

* Multi-filter chaining:

  ```bash
  --filter "category=Electronics" --filter "supplier=Logitech"
  ```

### Substring search

* Contains matching:

  ```bash
  --contains "name=usb"
  ```

* Combined filters:

  ```bash
  --filter "category=Electronics" --contains "name=cable"
  ```

### Sorting

* Column-based sorting
* Numeric-aware sorting:

  ```bash
  --sort price
  ```

Automatically handles:

* floats
* integers
* strings

### Output

* Export filtered results:

  ```bash
  --output electronics.csv
  ```

### Preview

* Adjustable preview window:

  ```bash
  --preview 10
  ```

---

## CLI Usage

### Basic inspection

```bash
./csv_tool.py inventory.csv
```

### Column listing

```bash
./csv_tool.py inventory.csv --columns
```

### Exact filtering

```bash
./csv_tool.py inventory.csv --filter "category=Electronics"
```

### Multi-filter chaining

```bash
./csv_tool.py inventory.csv --filter "category=Electronics" --filter "supplier=Logitech"
```

### Substring filtering

```bash
./csv_tool.py inventory.csv --contains "name=usb"
```

### Combined filtering

```bash
./csv_tool.py inventory.csv --filter "category=Electronics" --contains "name=cable"
```

### Sorting

```bash
./csv_tool.py inventory.csv --sort price
```

### Filter + sort

```bash
./csv_tool.py inventory.csv --filter "category=Electronics" --sort price
```

### Export results

```bash
./csv_tool.py inventory.csv --filter "category=Electronics" --output electronics.csv
```

---

## Architecture Design

This tool follows a **pipeline model**:

```
CSV → Read → Validate → Filter → Transform → Sort → Preview → Export
```

Each stage is independent and composable:

* input
* validation
* filtering
* transformation
* sorting
* output

This mirrors real-world data engineering flows.

---

## Design Principles

* CLI-first design
* composable operations
* predictable outputs
* safe failure modes
* strong validation
* production-style patterns
* zero magic behavior
* transparent processing

---

## Real-World Use Cases

* inventory analysis
* log inspection
* vendor data validation
* report filtering
* data cleaning pipelines
* ETL preprocessing
* QA validation
* internal tooling

---

## Project Structure

```
csv_inspector/
│
├── csv_tool.py
├── inventory.csv
└── README.md
```

---

## Future Enhancements (Planned)

* Regex filtering
* Range filtering (`price>50`)
* Type inference
* Column projection (`--select name,price`)
* Aggregations (`sum`, `avg`, `count`)
* Group-by operations
* JSON export
* Pipe support (`stdin/stdout`)
* Streaming mode for large files
* Config presets

---

## Portfolio Value

This project demonstrates:

* backend engineering skills
* systems design
* data processing
* CLI tooling
* validation logic
* composable architectures
* production thinking
* real-world engineering patterns

This is not a demo script.
It is a **real tool**.

---

## License

MIT License

---

## Author

James Hill
Software Engineer (Backend / Systems / Tools)
