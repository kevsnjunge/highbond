# HighBond Monthly Audit Report Automation

Python automation for creating and maintaining monthly branch audit
projects in HighBond (Diligent One). It reads a selected Excel audit
workbook, creates or reuses the matching project, ensures configured
objectives, controls and risks exist, links risks to controls, and
creates or updates issues containing formatted HTML audit reports.

## Contents

- [HighBond Monthly Audit Report Automation](#highbond-monthly-audit-report-automation)
  - [Contents](#contents)
  - [Overview](#overview)
  - [Technology and dependencies](#technology-and-dependencies)
  - [Project configuration](#project-configuration)
    - [Environment variables](#environment-variables)
  - [Installation and setup](#installation-and-setup)
  - [Input workbook](#input-workbook)
    - [Workbook selection](#workbook-selection)
    - [`Submission_Info` worksheet](#submission_info-worksheet)
    - [Auditor mapping](#auditor-mapping)
  - [Date handling](#date-handling)
  - [What the script does](#what-the-script-does)
    - [1. Library check](#1-library-check)
    - [2. Project setup](#2-project-setup)
    - [3. Objectives](#3-objectives)
    - [4. Controls and risks](#4-controls-and-risks)
    - [5. Risk and control links](#5-risk-and-control-links)
    - [6. Walkthroughs and tests](#6-walkthroughs-and-tests)
    - [7. Report issues](#7-report-issues)
  - [Reports processed](#reports-processed)
    - [Report-specific processing](#report-specific-processing)
  - [Operational behaviour and safeguards](#operational-behaviour-and-safeguards)
  - [Run the automation](#run-the-automation)
  - [Repeat runs and issue ownership](#repeat-runs-and-issue-ownership)
  - [Troubleshooting](#troubleshooting)
    - [Authentication or permission errors](#authentication-or-permission-errors)
    - [No workbooks found](#no-workbooks-found)
    - [`Submission_Info` errors](#submission_info-errors)
    - [Wrong dates on an existing project](#wrong-dates-on-an-existing-project)
    - [A report is skipped or missing](#a-report-is-skipped-or-missing)
    - [Risks show no controls](#risks-show-no-controls)
    - [Duplicate or incorrectly owned issues](#duplicate-or-incorrectly-owned-issues)
    - [Project, objective, control or risk not created](#project-objective-control-or-risk-not-created)
  - [Deployment checklist](#deployment-checklist)
  - [Maintenance notes](#maintenance-notes)
  - [Version](#version)

## Overview

The script currently:

1.  Checks the configured control and risk libraries and prints a
    summary (controls and risks per objective, plus any warnings).
2.  Lists Excel workbooks in `Z:\Monthly_Reports` and prompts the user
    to select one.
3.  Reads the first record in the workbook's `Submission_Info`
    worksheet, parses the start and end dates (see
    [Date handling](#date-handling)) and prints the resulting project
    dates.
4.  Builds the project name using the branch and month, for example
    `DANDORA 4 August 2026`.
5.  Finds an existing project with that name or creates one using
    project type `64422`.
6.  Enables risk assurance and ensures the submitter/auditor and fixed
    collaborator are assigned.
7.  Creates missing audit objectives and updates descriptions for
    objectives matched by reference.
8.  Creates missing controls and risks from the configured libraries.
9.  Links each risk to its controls (HighBond "mitigations"), which fills
    the Control count column.
10. Optionally updates walkthroughs and creates control tests when
    enabled.
11. Extracts report data from workbook worksheets, formats it as HTML,
    and creates or updates the associated HighBond issues.
12. Prints progress and errors in the terminal.

## Technology and dependencies

-   Python 3.13 or later
-   HighBond / Diligent One API (JSON:API)
-   `requests`
-   `pandas`
-   `openpyxl` (Excel `.xlsx` support)
-   `python-dotenv`

Install dependencies:

``` bash
python -m pip install requests pandas openpyxl python-dotenv
```

## Project configuration

  Setting                        Current value / behaviour
  ------------------------------ -------------------------------------------------
  `FOLDER`                       `Z:\Monthly_Reports` (configured in the script)
  `BASE_URL`                     Defaults to `https://apis-eu.diligentoneplatform.com/v1`
  `ORG_ID`                       Defaults to `48414`
  `PROJECT_TYPE_ID`              `64422` (configured in the script)
  `TICK_WALKTHROUGH_AND_TESTS`   `False` by default
  `DEFAULT_MITIGATION_WEIGHT`    `100` (how much of a risk each linked control mitigates)
  `MITIGATION_CACHE`             `mitigations_done.json`, stored next to the script
  `FIXED_COLLABORATOR`           Configured HighBond user ID in the script
  `DEFAULT_OWNER_ID`             Configured HighBond user ID in the script
  `ISSUE_OWNER_OVERRIDES`        Empty by default; per-title overrides take precedence over the submitter
  `USER_MAP`                     Maps `SubmittedBy` names to HighBond user IDs

The workbook folder (`Z:\\Monthly_Reports`) and project type (`64422`) are hard-coded. `BASE_URL` and `ORG_ID` can be overridden through `.env`. Change the constants in the script if the workbook folder or project type changes.

### Environment variables

Create a `.env` file in the directory from which you run the script:

``` env
API_TOKEN=your_highbond_api_token
BASE_URL=https://apis-eu.diligentoneplatform.com/v1
ORG_ID=48414
```

`API_TOKEN` is required. `BASE_URL` and `ORG_ID` are optional if the
defaults are correct.

Do not commit `.env` or expose the API token in source control,
screenshots, logs or shared documentation.

Recommended `.gitignore`:

``` gitignore
.env
mitigations_done.json
__pycache__/
*.py[cod]
*.log
.vscode/
```

## Installation and setup

1.  Install Python 3.13 or later.
2.  Open the project folder in VS Code.
3.  Install the required packages using the command above.
4.  Create and populate `.env`.
5.  Confirm that `Z:\Monthly_Reports` is accessible and contains the
    intended Excel workbook.
6.  Check the workbook's `Submission_Info` worksheet and report
    worksheets before running.
7.  Test with one workbook first and confirm the result in HighBond.

## Input workbook

### Workbook selection

At startup the script lists `.xlsx` and `.xls` files directly inside
`Z:\Monthly_Reports`, excluding temporary Excel files whose names start
with `~$`. Select the workbook by entering its displayed number. Subfolders
are not scanned.

### `Submission_Info` worksheet

The script reads the first data row.

  Field           Required / behaviour
  --------------- --------------------------------------------------------------
  `Branch`        Required; used in the project name
  `Month`         Required; parsed as a date, used in the project name and as the
                  reference month for date checks
  `SubmittedBy`   Optional; mapped to a HighBond user ID. Unknown or missing
                  names fall back to the fixed collaborator
  `StartDate`     Optional; always dd-mm-yyyy. Defaults to the first day of the month
  `EndDate`       Optional; always dd-mm-yyyy. Defaults to the last day of the month

Example:

  Branch      Month        SubmittedBy     StartDate    EndDate
  ----------- ------------ --------------- ------------ ------------
  DANDORA 4   2026-08-01   Kelvin Njunge   01/08/2026   31/08/2026

The resulting project name is `DANDORA 4 August 2026`. The project
lookup uses this generated name, so confirm branch and month before
running.

### Auditor mapping

The `SubmittedBy` text is looked up in `USER_MAP`. The name must match a
configured key; otherwise the script falls back to `FIXED_COLLABORATOR`.
The fixed collaborator is also added to the project when it differs from
the mapped auditor. To add or update a mapping, edit `USER_MAP` in the
script with valid HighBond user IDs.

## Date handling

`StartDate` and `EndDate` are always dd-mm-yyyy. Both `12/11/2026` and
`12-11-2026` are accepted when stored as text. The parsing is done by
`parse_sheet_date()`:

-   **Text cells** are parsed day-first.
-   **Real Excel dates** may already have been swapped by Excel (a cell
    typed as 12/11/2026 under a US-style format is stored as 11 Dec).
    The script keeps the date if it falls in the report month (the
    `Month` column). If not, and the day is 12 or less, it swaps day and
    month and uses that reading when it lands in the report month. A
    warning is printed whenever a swap is applied.
-   If neither reading falls in the report month, the date is left as
    read and only the range check applies.
-   If `StartDate` is after `EndDate`, the script stops with an error
    before anything is sent to HighBond.
-   The final dates are printed (for example
    `Project dates: 12-11-2026 to 16-11-2026`) so they can be checked
    before the project is created.

To avoid the problem at the source, format the `StartDate` and `EndDate`
cells in the submission template as dd/mm/yyyy dates, or as text, so
every submitter produces the same cell type.

Dates are only sent when a project is **created**. An existing project
with the same name is reused and its dates are not updated, so correct
them in HighBond if a project was created with wrong dates.

## What the script does

### 1. Library check

`validate_libraries()` runs first and prints the number of controls and
risks per objective. It warns about objectives without controls or
risks, duplicate control IDs, libraries referencing unknown objectives,
and risks referencing unknown control IDs. Warnings do not stop the run.
Objective `18` currently has no controls or risks defined.

### 2. Project setup

-   Searches for a project matching the generated project name.
-   Reuses the first match; otherwise creates a project.
-   New projects use project type `64422`, active status, risk assurance
    enabled, one testing round and a maximum sample size of 25.
-   Attempts to set `risk_assurance=True` on the project.
-   Ensures the mapped auditor and fixed collaborator are collaborators.

### 3. Objectives

Objectives are matched by reference code, not title. Existing objectives
have their descriptions updated; missing objectives are created and
assigned to the mapped auditor.

  Reference   Objective
  ----------- -----------------------------------------------
  `01`        Stock Take
  `02`        Bread Weight
  `03`        Bread Damages
  `04`        Mixing Chart Analysis
  `07`        Cash Count
  `08`        MiniShop Spot
  `09`        Analysis of Branch Yield
  `10`        Debtor Analysis
  `11`        Production Efficiency
  `12`        Packing Efficiency
  `13`        Vehicle Mileage and Fuel Consumption Analysis
  `14`        Generator Fuel Consumption Analysis
  `18`        Analysis of Damages Sent to Ingredients

Descriptions are maintained in `OBJECTIVE_DESCRIPTIONS`. When changing
an objective, update the reference, title and description consistently.

### 4. Controls and risks

Controls are defined in `CONTROL_LIBRARY` and risks in `RISK_LIBRARY`.
Existing controls (matched by control ID) and risks (matched by risk ID)
are reused; missing ones are created. Objective `18` has no entries yet:
add them to both libraries when the wording is available.

### 5. Risk and control links

After controls and risks exist, each risk is linked to controls through
the HighBond `mitigations` endpoint, which fills the Control count
column.

-   By default every control of the risk's objective is linked. To link
    only some, add `"control_ids": ["01", "03"]` to the risk entry.
-   The API has no call to list existing links, so links already made are
    stored in `mitigations_done.json` next to the script. This prevents
    duplicates on repeat runs.
-   If you delete the project or links in HighBond, delete or edit
    `mitigations_done.json` too, otherwise the script will think the
    links still exist.

### 6. Walkthroughs and tests

``` python
TICK_WALKTHROUGH_AND_TESTS = False
```

When `False`, walkthrough updates and control tests are skipped so the
auditor can complete them. When `True`, the script sets the walkthrough
control design and creates a control test for each control. Enable only
after confirming the workflow in a test project.

### 7. Report issues

Each report function returns an issue title and an HTML string. The
issue upsert matches existing issues by title (case-insensitive) and
updates them, or creates a new issue. If a report function raises an
exception, it is logged as `Skipped <function_name>` and the script
continues with the next report.

## Reports processed

  Report / issue title                  Source worksheet
  ------------------------------------- ---------------------------------------------
  Physical Stock Verification           `Stock verification`
  Cash Verification                     `Cash Count` (matched case/space-insensitively)
  Bread Weight Analysis                 `Bread Weight Analysis`
  Mixing Chart Analysis                 `Mixing Chart Analysis`
  Bread Damage Analysis                 `Bread Damages Analysis`
  Analysis of Damages Sent to           `Bread Damages Analysis`
  Ingredients
  Generator Fuel Consumption Analysis   `Generator Fuel Consumption Anal`
  Packing Efficiency                    `Production Efficiency` (the "TABLE 2" section)
  Production Efficiency                 `Production Efficiency` (before "TABLE 2")
  Vehicles' fuel consumption            `Vehicle Mileage and Fuel Analys`
  Debtor Balance Analysis               `Debtors Analysis`

All tables use one Excel-style layout: a banner title row, a blue header
row, thin grey borders and light zebra striping.

### Report-specific processing

-   **Stock verification:** finds the `Item Number` header and processes
    the bread stock, Supa products, polybags and raw materials blocks.
    Produces a summary table and a Supa products variance table (only
    non-zero variances).
-   **Cash verification:** reads the header and reconciliation rows from
    the `Cash Count` sheet (Cash B/F, Voucher, IOU, Total cash out, Cash
    balance, Cash at hand) and shows the difference, with shortages in
    brackets.
-   **Bread weight:** locates the header row containing `variety` and
    `avg. weight`, drops the total row and formats percentages.
-   **Mixing chart:** locates the `summary` / `no.` header and formats
    percentage rows (production target achievement, Utto consumption).
-   **Bread damages:** locates the three sections (ingredients,
    production, market) and builds the production and market tables.
    Opening Balance dates are folded into the row label.
-   **Damages sent to ingredients:** the ingredients section of the same
    sheet.
-   **Generator fuel:** detects tables with Details, Managers Book,
    Tracker and Difference columns, skips empty tables and labels the
    difference as Variance.
-   **Packing efficiency:** reads the table under "TABLE 2" up to the
    Cost/(Savings) Implication row.
-   **Production efficiency:** reads the Details/Totals table before
    "TABLE 2" and formats the efficiency percentage.
-   **Vehicle fuel:** reads Veh No, Route, Distance Covered, Fuel
    Consumed, Actual Efficiency, KPI and Fuel Saving straight from the
    sheet with no recalculation. Performance is read from the sheet, or
    derived from the saving text ("Saved" = Efficient, "Loss" =
    Inefficient) when the column is missing.
-   **Debtors:** normalises `CustomerGroup` to `Customer Group` and
    `Total Security` to `Security Deposit`; shows Customer Name,
    Customer Group, Outstanding Debt, Security Deposit, Days Since Last
    Payment and Payment Terms.

Refer to the report functions in the script for exact field requirements.

## Operational behaviour and safeguards

- The script loads `.env` with `python-dotenv` before reading `API_TOKEN`,
  `BASE_URL` and `ORG_ID`. The API token is sent as a Bearer token.
- Workbook discovery is non-recursive: only `.xlsx` and `.xls` files
  directly inside `Z:\\Monthly_Reports` are listed. Temporary Excel files
  beginning with `~$` are ignored.
- The report registry currently contains **11 report functions**. The
  script processes them in the order shown in [Reports processed](#reports-processed).
- A report-level exception is caught independently. The remaining report
  functions continue, and the failed function is printed as
  `Skipped <function_name>`.
- Existing issues are found within the selected project by a
  case-insensitive title comparison. A match is updated; otherwise a new
  issue is created. The issue description is the generated HTML report.
- The mitigation cache is stored beside the Python script, not in the
  workbook folder. Back it up with the script when moving the automation
  to another machine. Review it if project links are manually deleted or
  recreated in HighBond.

## Run the automation

From the VS Code terminal, change to the directory containing the script
and `.env`:

``` bash
cd "path\to\your\project"
python highbond_audit_setup.py
```

Or with the Python launcher:

``` bash
py -3.13 highbond_audit_setup.py
```

Replace `highbond_audit_setup.py` with the actual Python script filename
if it differs. Run the command from the directory containing the script
and `.env`. Select the workbook from the numbered list. Review the printed
project dates, then verify the project, objectives, controls, risks,
mitigations and report issues in HighBond.

## Repeat runs and issue ownership

The script reuses existing projects and objectives, and checks for
existing controls, risks and risk-control links before creating them.
Issues are matched by title, so report titles must stay stable between
runs.

Issue ownership is decided in this order:

1.  `ISSUE_OWNER_OVERRIDES` for that issue title, if set.
2.  The auditor resolved from `SubmittedBy` through `USER_MAP`.
3.  `DEFAULT_OWNER_ID` only if no submitter/auditor ID was resolved.

The current `ISSUE_OWNER_OVERRIDES` dictionary is empty, so issues normally follow the mapped submitter. The current `DEFAULT_OWNER_ID` and `FIXED_COLLABORATOR` are configured in the script; do not copy user IDs into shared documentation.

`ISSUE_OWNER_OVERRIDES` is empty by default. Confirm ownership in
HighBond after changing it.

## Troubleshooting

### Authentication or permission errors

-   Confirm `API_TOKEN` is present and valid.
-   Confirm `BASE_URL` and `ORG_ID` point to the correct environment.
-   Confirm the API user can read and create/update the resources.
-   Check the HTTP status and response text printed by the script.

### No workbooks found

-   Confirm `Z:\Monthly_Reports` is accessible from the current session.
-   Ensure the workbook is directly in that folder.
-   Confirm the extension is `.xlsx` or `.xls` and it is not a `~$` temp file.

### `Submission_Info` errors

-   Confirm the worksheet is named exactly `Submission_Info`.
-   Confirm the first data row has a valid `Branch` and `Month`.
-   Dates must be dd-mm-yyyy. An error "StartDate is after EndDate" means
    the dates are wrong or swapped beyond what the script can correct;
    fix them in the sheet.
-   A "looked day/month swapped" warning means Excel stored the date the
    other way round. The script corrected it, but fix the cell format in
    the template.
-   Confirm `SubmittedBy` matches a key in `USER_MAP` if a specific
    auditor should be assigned.

### Wrong dates on an existing project

-   The script does not update dates on an existing project. Correct
    `start_date` and `target_date` in HighBond, or delete the project
    (and `mitigations_done.json`) and run again.

### A report is skipped or missing

-   Check the terminal for `Skipped <function_name>`.
-   Confirm the worksheet exists and its name matches the script.
-   Confirm header labels and layout have not changed.
-   Check for merged cells, renamed columns, blank sections or changed
    date/number formats.
-   Test against one known-good workbook before processing more branches.

### Risks show no controls

-   Check the terminal output for `Mitigation error` lines.
-   Confirm the objective has controls and risks in the libraries.
-   If links were made in an earlier run and later removed in HighBond,
    edit or delete `mitigations_done.json` so the script recreates them.

### Duplicate or incorrectly owned issues

-   Confirm the report title is stable across runs (issues match by title).
-   Check `DEFAULT_OWNER_ID`, `ISSUE_OWNER_OVERRIDES` and `USER_MAP`.
-   Verify the issue in HighBond after a test run.

### Project, objective, control or risk not created

-   Confirm the API token has sufficient permissions.
-   Review the API response printed by the script.
-   Check the objective reference and the library entries.
-   A completed run does not guarantee every report succeeded, because
    report-level exceptions are caught and logged.

## Deployment checklist

Before running against multiple monthly workbooks:

-   [ ] Confirm `.env` values and protect the API token.
-   [ ] Confirm the correct workbook and month are selected.
-   [ ] Validate `Submission_Info`, especially dd-mm-yyyy dates.
-   [ ] Check the printed project dates before continuing.
-   [ ] Confirm project name, project type and risk assurance.
-   [ ] Confirm auditor and fixed collaborator assignment.
-   [ ] Review the library check output for warnings.
-   [ ] Verify objectives, controls, risks and Control count.
-   [ ] Keep walkthroughs/tests disabled unless intentionally required.
-   [ ] Check each expected report and its source worksheet.
-   [ ] Confirm generated HTML tables are readable in HighBond.
-   [ ] Verify issue ownership and upsert behaviour.
-   [ ] Review terminal output for skipped reports or API errors.
-   [ ] Test changes on one branch before wider deployment.

## Maintenance notes

Update this README whenever the production script changes, especially
when modifying:

-   API environment, organisation, project type or folder path
-   User mappings, default owner or issue-owner overrides
-   Objective references, descriptions, control library or risk library
-   `Submission_Info` fields or date handling
-   Risk-control linking or `mitigations_done.json` behaviour
-   Worksheet names, column headers or table layouts
-   Report functions or the active `REPORT_FUNCTIONS` registry
-   Issue matching/upsert logic
-   Walkthrough/test behaviour
-   Dependencies or run instructions

The Python script is the operational source of truth. Before deploying
changes to Excel templates, test one workbook and verify the resulting
HighBond project and issues.

## Version

Documentation updated: November 2026. Confirm this README against the deployed script whenever the configuration or report registry changes.
