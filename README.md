# UK Sanctions Screening Dataset Preparation

## Objective

The aim of this project is to prepare and clean the UK Sanctions List into a structured dataset suitable for customer screening by a fictitious bank.

The final output is a CSV file generated for screening purposes:

`screening_dataset.csv`

---


## Data Quality Assessment and Design Decisions

An initial analysis of the original UK Sanctions List dataset revealed several important characteristics that influenced the final structure of the screening dataset.

### Source Data Overview

The UK sanctions dataset contains 58 fields, and covers:
- Individuals
- Entities
- Ships
### Data Characteristics
- The dataset includes Structured fields and Unstructured fields.
- The unstructured fields contain valuable but non-standardised information.

### Important Assumptions

- "Unique ID" is treated as the primary UK Sanctions List record identifier.
- "OFSI Group" is not used as the primary identifier because it is a legacy field.
- Repeated "Unique ID" values may occur because one sanctions listing can contain multiple aliases, addresses or identifiers.
- Partial dates of birth are preserved rather than discarded.
- Aliases and linked UN references are retained because they support screening and investigative analysis.
- The "Other Information" field may contain useful sanctions relationships and linked UN reference numbers.

### Shared Schema Structure

The UK Sanctions List uses a single shared schema for individuals, entities and ships. This is as some fields are only applicable to relevant designation types, hence many fields appear empty.

For example:
- passport and date of birth fields are irrelevant for ships,
- IMO number fields are irrelevant for individuals,
- business registration fields are irrelevant for most individuals.

That being said, there are still a lot of missing data for key fields such as passport number and national identifier number with a population percentage of 40% and 26% respectively. However, they still prove beneficial as they’re key elements for screening.

### Data Summary

Following are three data summaries, each corresponding to the set of attributes relevant to a specific designation type:

### Individual
<img width="520" height="350" alt="image" src="https://github.com/user-attachments/assets/a8e05881-9461-4601-b4f4-bb2f95c8573b" />

### Entity
<img width="527" height="350" alt="image" src="https://github.com/user-attachments/assets/400c23a3-0ffa-444d-8fb3-6d388e481c73" />

### Ship
<img width="698" height="342" alt="image" src="https://github.com/user-attachments/assets/07df855c-bee2-4943-ba71-d818708ba701" />


---

### Semi-Structured and Unstructured Data

Several columns contained semi-structured or partially unstructured information.

Some fields contained clearly structured identifiers, while others combined multiple pieces of information into free text descriptions.

For example:

- Passport additional information
- National Identifier additional information
- Other Information

For example, passport additional information frequently included:

- issuing countries,
- issue and expiry dates,
- aliases,
- revoked or expired documents,
- diplomatic status,
- investigative notes,
- linked sanctions references.

Although challenging to standardise fully, these fields contain valuable intelligence and screening context.

---

### Linked Sanctions Relationships

The ‘Other Information’ field was found to contain references linking:

- individuals to other individuals,
- individuals to entities,
- entities to ships.

These relationships were identified through embedded UN reference numbers contained within text descriptions.

As a result, additional engineered attributes were created in the final screening dataset:

- `Associated Individual UN Reference Numbers`
- `Associated Entity UN Reference Numbers`

These attributes preserve potentially valuable relationship information for investigative and screening purposes.

---

### Screening Attribute Selection

The dataset was ultimately designed for sanctions screening within a banking context.

Based on the analysis, fields were selected according to:

- relevance to customer identification,
- screening usefulness,
- identifier quality,
- and designation type applicability.

Individuals and entities were prioritised because they are the most likely designation types to directly correspond to bank customers.
Ship-related attributes were also retained because ships may be linked to sanctioned entities or organisations that could interact with financial institutions.
The final screening CSV file therefore focuses on attributes most useful for identifying and comparing:
- individuals,
- organisations,
- and related vessels.
The fields kept for screening purposes as well as the ones engineered are in the "screening_dataset.csv" file.

---

## Script & Execution
The script performs the following Transformation steps.

### Transformation Steps
1. Loads the raw UK Sanctions List CSV dataset.
2. Removes duplicate rows.
3. Standardises names by:
   - converting text to lowercase,
   - removing punctuation,
   - trimming whitespace,
   - collapsing duplicate spaces.
4. Standardises selected categorical fields such as:
   - gender,
   - name types,
   - entity types.
5. Creates a "Full Name" field using Name 1 to Name 6.
6. Extracts associated UN reference numbers for linked individuals and entities from the "Other Information" field.
7. Combines address fields into a single "Full Address" field.
8. Standardises selected country inconsistencies such as:
   - "DPRK" to "North Korea"
   - historical USSR references → current country names.
9. Cleans:
   - passport numbers,
   - national identifier numbers,
   - phone numbers,
   - business registration numbers.
10. Formats ship IMO numbers.
11. Selects fields relevant for sanctions screening.
12. Exports the cleaned dataset into CSV format.

---

### Data Source

Input file:

`UK-Sanctions-List.csv`

The data is sourced from the UK Sanctions List published on GOV.UK.

Data link:

https://www.gov.uk/government/publications/the-uk-sanctions-list

---

### Project Structure

```text
project/
├── data_wrangling.py
├── script.py
├── utils.py
├── UK-Sanctions-List.csv
├── README.md
├── dw_requirements.txt
└── s_requirements.txt
```

---

### Prerequisites

- Python 3.12.2
- pip

---

### How to Run

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS / Linux

```bash
source venv/bin/activate
```

### 3. Install dependencies

#### Script dependencies
To run the script:

```bash
pip install -r s_requirements.txt
```

#### Data wrangling notebook dependencies
To run the data wrangling notebook:

```bash
pip install -r dw_requirements.txt
```

### 4. Place the sanctions dataset in the project directory

File name:

```text
UK-Sanctions-List.csv
```

### 5. Run the script

```bash
python script.py
```

### 6. Output

The cleaned screening dataset will be generated as:

```text
screening_dataset.csv
```

---

### Dependencies

### Script

- pandas

### Data Wrangling

- jupyter
- pandas

---
