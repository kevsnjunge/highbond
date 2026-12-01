import os
import json
from pathlib import Path

import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()


FOLDER = Path(r"Z:\Monthly_Reports")

API_TOKEN = os.getenv("API_TOKEN")
BASE_URL = os.getenv("BASE_URL", "https://apis-eu.diligentoneplatform.com/v1")
ORG_ID = os.getenv("ORG_ID", "48414")

PROJECT_TYPE_ID = "64422"


HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/vnd.api+json",
    "Accept": "application/vnd.api+json",
}


FIXED_COLLABORATOR = "ibDrvdz4GTDpWVhky2zo"
DEFAULT_OWNER_ID = "ibDrvdz4GTDpWVhky2zo"


ISSUE_OWNER_OVERRIDES = {
    # Add "Issue Title": "user_id" here only for issues that should
    # always be owned by a fixed person regardless of who submitted
    # the report. Empty = every issue follows the submitter.
}


USER_MAP = {
    "Ruth Odhiambo": "p1tY39nA1yeUJuAoXYg",
    "Bridgit Ouma": "bMQ4J4X1Lf4wCuGEMk5h",
    "Gabriel Ogih": "2BAYpb5B6d7QkqC9-sAU",
    "Stephen Irungu": "jJkk1y6-Cyb_fkswqXxL",
    "K Yakasiri": "Z_NyNpv-nwSEFezMS45_",
    "Test I": "VAA_FRZs7qu9qg-9bA8X",
    "Maurice Thuku": "28tEVYq2cwDXk8HzLRAV",
    "Daisy Chebet": "XHQ5VZjF4o29Ah4iprj5",
    "Internal Audit": "vY3Jhj9WRH1oMcJTfNJx",
    "Harrison Machira": "psJ6PKt8sCDyyVG_7RSL",
    "Julius Langat": "xnPBrudDjdDBvSxxcxBj",
    "Dinah Maina": "k774cbJfz5Rp9stNLg4C",
    "Eustus Kariuki": "5GSTkRBiodMsF94bzdFu",
    "Shaaista Bibi Khan": "5ZAaFTxq2Qh1YQZwsrXx",
    "Benard Kioko": "aqH2n_ZbxgU8okBXDNDC",
    "Nelly Chepkorir": "V9z9xVxyss5vSmxPfyWs",
    "Justus Kitheka": "ibDrvdz4GTDpWVhky2zo",
    "Jairo Osebe": "xzVzTEud53RN_zzVukDt",
    "Anthony Kamande": "wq3uK6e449CGN3R7KUTH",
    "Jacinta Waiganjo": "8g2UzfGY_-RWe52fQ8sc",
    "Hyline Ondari": "iixMhVREG3hdgLgatiFz",
    "Kelvin Njunge": "dsfMH_sMhHPz4MUsRkbU",
    "Robert Mburu": "-kQ9xbWubEgP-xvxUEYB",
}


OBJECTIVE_REFERENCES = [
    ("01", "Stock Take"),
    ("02", "Bread Weight"),
    ("03", "Bread Damages"),
    ("04", "Mixing Chart Analysis"),
    ("07", "Cash Count"),
    ("08", "MiniShop Spot"),
    ("09", "Analysis of Branch Yield"),
    ("10", "Debtor Analysis"),
    ("11", "Production Efficiency"),
    ("12", "Packing Efficiency"),
    ("13", "Vehicle Mileage and Fuel Consumption Analysis"),
    ("14", "Generator Fuel Consumption Analysis"),
    ("18", "Analysis of Damages Sent to Ingredients"),
]


OBJECTIVES = [title for _, title in OBJECTIVE_REFERENCES]


OBJECTIVE_DESCRIPTIONS = {
    "01": (
        "Ensuring that movement of raw materials and finished products "
        "is as per the set process and procedures i.e book stock equates "
        "to physical stock. This entails physical count of Raw materials "
        "(Flour, Ingredients, Yeast & Utto), Polybags, gunny bags, crates "
        "& Finished Product (Bread produced)"
    ),
    "02": (
        "Ensuring that bread weight is within the set standards "
        "as per weight and measures regulations"
    ),
    "03": (
        "To ensure that production and Market damages are within " "the set standards."
    ),
    "04": (
        "To ensure that whatever is produced is what is recorded "
        "on the mixing charts"
    ),
    "07": ("To ensure accountability of all cash collections"),
    "08": (
        "To ensure that there is accountability of all deliveries "
        "and to check whether minishop is operating as per the "
        "set company standards"
    ),
    "09": ("To ensure that each branch attains its yield as per " "the set standards."),
    "10": ("To ensure that the company get paid for all its deliveries."),
    "11": ("To ensure that production efficiency is achieved as per " "set standards"),
    "12": ("To ensure that packing efficiency is achieved as per " "set standards"),
    "13": (
        "To ensure that fuel consumption for vehicles is within " "the set standards"
    ),
    "14": (
        "To ensure that fuel consumption for generators is within " "the set standards"
    ),
    "18": (
        "Ensuring that bread sent to ingredients (reprocessed as raw "
        "material) is properly accounted for and within acceptable limits"
    ),
}


# =====================================================================
# CONTROL LIBRARY
# =====================================================================

CONTROL_LIBRARY = {
    "01": [
        {
            "control_id": "01",
            "description": (
                "Having automated BOM to ensure that the accountability "
                "of yield is as per the set standard BOM of each bread "
                "variety in the branch"
            ),
        },
        {
            "control_id": "02",
            "description": (
                "Checking and verifying that each mix actual yield is "
                "correctly recorded. The divider records actual yield "
                "while the supervisor verifies."
            ),
        },
        {
            "control_id": "03",
            "description": (
                "Parallel maintenance of records on movement of finished "
                "product & raw materials ie cashflow, branch manager "
                "balance book & SAP so that each record check on the other."
            ),
        },
        {
            "control_id": "04",
            "description": (
                "Having regular stock counts by several teams i.e. "
                "supervisors, managers, operations etc and comparing "
                "physical balances with system balances for raw materials, "
                "finished products, polybags and crates."
            ),
        },
    ],
    "02": [
        {
            "control_id": "01",
            "description": (
                "Raw material (flour, ingredients etc) weight randomly "
                "weighed at the branch when receiving to confirm the "
                "weight is accurate."
            ),
        },
        {
            "control_id": "02",
            "description": (
                "Having a set dividing ranges for all bread varieties "
                "and branch manager following up with dividers to ensure "
                "adherance."
            ),
        },
        {
            "control_id": "03",
            "description": (
                "Having an operational machines preventative maintainence "
                "schedule by the maintenance department to ensure good "
                "health of machines eg ovens etc"
            ),
        },
        {
            "control_id": "04",
            "description": (
                "The packing team weighing unpacked bread before packing "
                "to check if the standard weight is in check"
            ),
        },
    ],
    "03": [
        {
            "control_id": "01",
            "description": (
                "Having an acceptable or toleratable rate of bread damages "
                "resulting from production and distribution of bread."
            ),
        },
        {
            "control_id": "02",
            "description": (
                "Ensuring that the baking tins are within the 2 years "
                "baking cycle and also ensuring that the production "
                "machineries are within the machinery life span."
            ),
        },
        {
            "control_id": "03",
            "description": (
                "Having an operational machines preventative maintainence "
                "schedule by the maintenance department to ensure good "
                "health of machines"
            ),
        },
    ],
    "04": [
        {
            "control_id": "01",
            "description": (
                "Having a set standard for consumption of raw materials "
                "which is set per mix or per bag."
            ),
        },
        {
            "control_id": "02",
            "description": (
                "Checking and verification of recordings of the mixing "
                "charts by the supervisor and manager respectively to "
                "enhance accuracy and signing them accordingly."
            ),
        },
        {
            "control_id": "03",
            "description": (
                "Random spot checks by manager or supervisor to verify "
                "the accuracy of recorded data in the mixing charts by "
                "physically verifying yield of mixes."
            ),
        },
    ],
    "09": [
        {
            "control_id": "01",
            "description": (
                "Having a computed expected yield for each bread variety " "per mix."
            ),
        },
        {
            "control_id": "02",
            "description": (
                "Separation of duties- Person recording yield gotten is "
                "different from the one verifying it to mitigate "
                "manipulation of mixing charts and the recording is "
                "in real time."
            ),
        },
    ],
    "11": [
        {
            "control_id": "01",
            "description": (
                "Recruitment of production workers based on the planned "
                "production and not based on the duty rooster."
            ),
        },
        {
            "control_id": "02",
            "description": (
                "Each production worker being given the expected output "
                "of him or her so as to attain efficiency."
            ),
        },
        {
            "control_id": "03",
            "description": (
                "Having a well laid out production process that is "
                "time-bound to enhance workflows"
            ),
        },
    ],
    "12": [
        {
            # was "02" -- the sequence started at 02 with no 01
            "control_id": "01",
            "description": (
                "Recruitment of packing workers as per the expected bread "
                "to be packed in the shift and not based on the duty rooster."
            ),
        },
        {
            # was "33" -- assumed typo
            "control_id": "02",
            "description": (
                "Each packing staff having the expected output of him "
                "or her that is expected to be attained."
            ),
        },
    ],
    "13": [
        {
            "control_id": "01",
            "description": (
                "Daily allocation of fuel to vehicles as the set distance "
                "to be covered in the routes which is usually already "
                "predetermined"
            ),
        },
        {
            "control_id": "02",
            "description": (
                "Use of tracking system in vehicles to monitor movement "
                "and distance covered by the vehicles."
            ),
        },
        {
            "control_id": "03",
            "description": (
                "Each vehicles having a set fuel consumption standard "
                "after testing which is reviewed periodically"
            ),
        },
    ],
    "07": [
        {
            "control_id": "01",
            "description": (
                "Having cashless system for transactions between "
                "customer and company."
            ),
        },
        {
            "control_id": "02",
            "description": (
                "Daily banking of all cash collections or remittance "
                "at the branch level"
            ),
        },
        {
            "control_id": "03",
            "description": (
                "Documentation of each transaction by maintaining "
                "logs and support docs for receipts and payments"
            ),
        },
    ],
    "08": [
        {
            "control_id": "01",
            "description": (
                "Deliveries of all supplies in the minishop is documented "
                "and are accompanied by Stock Transfer Note."
            ),
        },
        {
            "control_id": "02",
            "description": (
                "All sales in Minishops are on cash basis and reconciliation "
                "and closing of the account is done on a daily basis before "
                "the shop is closed"
            ),
        },
    ],
    "10": [
        {
            "control_id": "01",
            "description": ("Full payment for supplies on delivery"),
        },
        {
            "control_id": "02",
            "description": ("Daily reporting of outstanding customers balances"),
        },
        {
            "control_id": "03",
            "description": (
                "No supply of customers with outstanding balances even "
                "if and order is placed by them"
            ),
        },
    ],
    "14": [
        {
            "control_id": "01",
            "description": (
                "Use of telematics/probe system in generators to "
                "monitor fuel consumption."
            ),
        },
        {
            "control_id": "02",
            "description": (
                "Each generator having a set fuel consumption standard "
                "after testing which is reviewed periodically"
            ),
        },
    ],
    # NOTE: objective "18" (Analysis of Damages Sent to Ingredients) has
    # no controls yet. Add them here when you have the wording.
}


# =====================================================================
# RISK LIBRARY
# =====================================================================
#
# Each risk is linked in HighBond to the controls of its objective.
# By default EVERY control in CONTROL_LIBRARY[reference] is linked.
# To link only some, add  "control_ids": ["01", "03"]  to the risk.

RISK_LIBRARY = {
    "01": [
        {
            "risk_id": "01",
            "title": (
                "Significant variances in finished products, raw materials, "
                "polybags or crates"
            ),
            "description": (
                "<p>Significant variances in finished products, raw materials, "
                "polybags or crates leading to financial loss</p>"
            ),
            "impact": "Major",
            "likelihood": "Likely",
        },
    ],
    "02": [
        {
            "risk_id": "01",
            "title": "Under weight bread",
            "description": "Under weight bread",
            "impact": "Major",
            "likelihood": "Likely",
        },
    ],
    "03": [
        {
            "risk_id": "01",
            # was "...above the set the accepted rat"
            "title": "Production and market damages above the accepted rate",
            "description": (
                "Having production and market damages above the set "
                "accepted rate of bread damages."
            ),
            "impact": "Major",
            "likelihood": "Likely",
        },
    ],
    "04": [
        {
            "risk_id": "01",
            # was cut off at "...and actual "
            "title": (
                "Variances between recordings on the mixing charts and "
                "actual verification of mixes/tins"
            ),
            "description": (
                "Having variances between recordings on the mixing charts "
                "and actual verification of mixes/tins at the stacking table"
            ),
            "impact": "Major",
            "likelihood": "Likely",
        },
    ],
    "07": [
        {
            "risk_id": "01",
            "title": "Cash shortfalls",
            "description": "Cash shortfalls during Cash count",
            "impact": "Major",
            "likelihood": "Likely",
        },
    ],
    "08": [
        {
            "risk_id": "01",
            "title": "Misappropriation at minishops",
            "description": (
                "Misappropriation of minishops by the minishop attendant. "
                "Mini shop being used by to sell surplus bread or "
                "unaccounted bread from the branches"
            ),
            "impact": "Major",
            "likelihood": "Likely",
        },
    ],
    "09": [
        {
            "risk_id": "01",
            "title": "Understatement of yield",
            "description": "Understatement of yield",
            "impact": "Major",
            "likelihood": "Likely",
        },
    ],
    "10": [
        {
            "risk_id": "01",
            "title": (
                "Having outstanding balances in the routes where "
                "there is no credit policy"
            ),
            "description": (
                "Having outstanding balances in the routes where "
                "there is no credit policy"
            ),
            "impact": "Major",
            "likelihood": "Likely",
        },
    ],
    "11": [
        {
            "risk_id": "01",
            "title": "Production inefficiency",
            "description": "Having production inefficiency",
            "impact": "Major",
            "likelihood": "Likely",
        },
    ],
    "12": [
        {
            "risk_id": "01",
            "title": "Packing inefficiency",
            "description": "Having packing inefficiency",
            "impact": "Major",
            "likelihood": "Possible",
        },
    ],
    "13": [
        {
            "risk_id": "01",
            "title": "Fuel overconsumption by vehicles",
            "description": (
                "Fuel overconsumption by vehicles or misappropriation "
                "of fuel allocated to vehicles"
            ),
            "impact": "Major",
            "likelihood": "Likely",
        },
    ],
    "14": [
        {
            "risk_id": "01",
            "title": (
                "Fuel overconsumption by generators or misappropriation "
                "of the generator fuel"
            ),
            "description": (
                "Fuel overconsumption by generators or misappropriation "
                "of the generator fuel"
            ),
            "impact": "Major",
            "likelihood": "Likely",
        },
    ],
}


TICK_WALKTHROUGH_AND_TESTS = False


def api_get(endpoint, params=None):
    return requests.get(
        BASE_URL + endpoint,
        headers=HEADERS,
        params=params,
        timeout=60,
    )


def api_post(endpoint, payload):
    return requests.post(
        BASE_URL + endpoint,
        headers=HEADERS,
        json=payload,
        timeout=60,
    )


def api_patch(endpoint, payload):
    return requests.patch(
        BASE_URL + endpoint,
        headers=HEADERS,
        json=payload,
        timeout=60,
    )


# =====================================================================
# LIBRARY CHECK (runs before anything is sent to HighBond)
# =====================================================================


def validate_libraries():
    """Prints warnings for library problems. Returns True if all is well."""

    problems = []

    ref_set = {ref for ref, _ in OBJECTIVE_REFERENCES}

    for ref in CONTROL_LIBRARY:
        if ref not in ref_set:
            problems.append(f"CONTROL_LIBRARY has [{ref}] but it is not an objective")

    for ref in RISK_LIBRARY:
        if ref not in ref_set:
            problems.append(f"RISK_LIBRARY has [{ref}] but it is not an objective")

    for ref, title in OBJECTIVE_REFERENCES:

        controls = CONTROL_LIBRARY.get(ref, [])
        risks = RISK_LIBRARY.get(ref, [])

        if not controls:
            problems.append(f"[{ref}] {title}: no controls defined")

        if not risks:
            problems.append(f"[{ref}] {title}: no risks defined")

        ids = [c["control_id"] for c in controls]

        if len(ids) != len(set(ids)):
            problems.append(f"[{ref}] {title}: duplicate control_id in {ids}")

        valid = set(ids)

        for risk in risks:
            for cid in risk.get("control_ids", []):
                if cid not in valid:
                    problems.append(
                        f"[{ref}] risk {risk['risk_id']}: control_ids has "
                        f"unknown control {cid}"
                    )

    print("\nLibrary check (controls / risks per objective):")

    for ref, title in OBJECTIVE_REFERENCES:
        print(
            f"  [{ref}] {title[:45]:<45} "
            f"controls={len(CONTROL_LIBRARY.get(ref, []))} "
            f"risks={len(RISK_LIBRARY.get(ref, []))}"
        )

    for p in problems:
        print("  WARNING:", p)

    return not problems


# =====================================================================
# STAGE 1 — PROJECT SETUP
# =====================================================================


def parse_sheet_date(value, month_dt):
    """
    Dates on the Submission_Info sheet are ALWAYS dd-mm-yyyy.

    - Text cells ("12/11/2026" or "12-11-2026") are parsed day-first.
    - Real Excel dates may already have been swapped by Excel (a cell
      typed as 12/11/2026 under a US-style format is stored as 11 Dec).
      In that case we pick whichever reading (as-is or day/month
      swapped) falls inside the report month (month_dt).
    """

    if isinstance(value, str):

        text = value.strip().replace("-", "/")

        return pd.to_datetime(text, format="%d/%m/%Y")

    d = pd.Timestamp(value)

    def in_month(x):
        return (x.year, x.month) == (month_dt.year, month_dt.month)

    if in_month(d):
        return d

    if d.day <= 12:

        swapped = pd.Timestamp(year=d.year, month=d.day, day=d.month)

        if in_month(swapped):

            print(
                f"WARNING: date {d.date()} looked day/month swapped, "
                f"using {swapped.date()}"
            )

            return swapped

    # Neither reading is in the report month: leave it as-is. The
    # range check in read_submission_info() will catch real problems.
    return d


def read_submission_info(file):
    info = pd.read_excel(file, sheet_name="Submission_Info")

    row = info.iloc[0]

    branch = str(row["Branch"]).strip()

    month_dt = pd.to_datetime(row["Month"])

    project_name = f"{branch} {month_dt.strftime('%B')} {month_dt.year}"

    submitted_by = (
        str(row["SubmittedBy"]).strip() if "SubmittedBy" in info.columns else None
    )

    auditor_id = USER_MAP.get(submitted_by, FIXED_COLLABORATOR)

    if "StartDate" in info.columns and pd.notna(row["StartDate"]):
        start_date = parse_sheet_date(row["StartDate"], month_dt)
    else:
        start_date = month_dt.replace(day=1)

    if "EndDate" in info.columns and pd.notna(row["EndDate"]):
        end_date = parse_sheet_date(row["EndDate"], month_dt)
    else:
        end_date = start_date + pd.offsets.MonthEnd(0)

    if start_date > end_date:

        raise ValueError(
            f"StartDate {start_date.date()} is after EndDate "
            f"{end_date.date()}. Check the Submission_Info sheet."
        )

    print(
        f"Project dates: {start_date.strftime('%d-%m-%Y')} "
        f"to {end_date.strftime('%d-%m-%Y')}"
    )

    return {
        "branch": branch,
        "month_dt": month_dt,
        "project_name": project_name,
        "auditor_id": auditor_id,
        "start_date": start_date,
        "end_date": end_date,
    }


def find_or_create_project(info):

    project_name = info["project_name"]

    print("\nLooking for project:", project_name)

    search = api_get(f"/orgs/{ORG_ID}/projects", params={"filter[name]": project_name})

    search.raise_for_status()

    projects = search.json().get("data", [])

    if projects:

        project_id = projects[0]["id"]

        print("Existing project:", project_id)

        return project_id

    payload = {
        "data": {
            "type": "projects",
            "attributes": {
                "name": project_name,
                "start_date": info["start_date"].strftime("%Y-%m-%d"),
                "target_date": info["end_date"].strftime("%Y-%m-%d"),
                "status": "active",
                "number_of_testing_rounds": 1,
                "risk_assurance": True,
                "max_sample_size": 25,
            },
            "relationships": {
                "project_type": {
                    "data": {
                        "type": "project_types",
                        "id": PROJECT_TYPE_ID,
                    }
                }
            },
        }
    }

    create = api_post(f"/orgs/{ORG_ID}/projects", payload)

    # Only dump the response / payload when creation actually failed.
    if create.status_code not in (200, 201):

        print("\n" + "=" * 70)
        print("HIGHBOND PROJECT CREATION FAILED")
        print("=" * 70)
        print(f"Status Code: {create.status_code}")
        print(f"URL: {create.url}")

        try:
            print("Response:")
            print(json.dumps(create.json(), indent=4))
        except ValueError:
            print(create.text)

        print("\nREQUEST PAYLOAD:")
        print(json.dumps(payload, indent=4))

        print("=" * 70)

    create.raise_for_status()

    project_id = create.json()["data"]["id"]

    print("Created project:", project_id)

    return project_id


def ensure_risk_assurance(project_id):

    payload = {
        "data": {
            "id": project_id,
            "type": "projects",
            "attributes": {"risk_assurance": True},
        }
    }

    resp = api_patch(f"/orgs/{ORG_ID}/projects/{project_id}", payload)

    print("risk_assurance PATCH:", resp.status_code)

    if resp.status_code in (200, 201, 202):

        actual = resp.json().get("data", {}).get("attributes", {}).get("risk_assurance")

        print("risk_assurance is now:", actual)

        if not actual:
            print("WARNING: PATCH succeeded but " "risk_assurance is still false.")

    else:

        print("risk_assurance PATCH failed:", resp.text[:500])


def ensure_collaborators(project_id, auditor_id):

    users = [auditor_id]

    if auditor_id != FIXED_COLLABORATOR:
        users.append(FIXED_COLLABORATOR)

    response = api_get(f"/orgs/{ORG_ID}/projects/{project_id}/collaborators")

    response.raise_for_status()

    existing = response.json().get("data", [])

    assigned = []

    for item in existing:

        user_relationship = item.get("relationships", {}).get("user", {}).get("data")

        if user_relationship:
            assigned.append(user_relationship["id"])

    for user in users:

        if user in assigned:

            print("Already collaborator:", user)

            continue

        payload = {
            "data": {
                "type": "collaborators",
                "attributes": {"project_role": "professional_user"},
                "relationships": {
                    "user": {
                        "data": {
                            "type": "users",
                            "id": user,
                        }
                    }
                },
            }
        }

        add = api_post(f"/orgs/{ORG_ID}/projects/{project_id}/collaborators", payload)

        print("Collaborator add:", add.status_code, add.text[:300])


# =====================================================================
# OBJECTIVE FUNCTIONS
# =====================================================================


def existing_objectives(project_id):
    """
    Returns:

        {
            "01": objective_api_id,
            "02": objective_api_id,
            ...
        }

    The objective REFERENCE is used as the stable key.

    This avoids relying on objective title text.
    """

    response = api_get(f"/orgs/{ORG_ID}/projects/{project_id}/objectives")

    response.raise_for_status()

    data = response.json().get("data", [])

    objectives = {}

    for objective in data:

        attributes = objective.get("attributes", {})

        reference = str(attributes.get("reference", "")).strip()

        if reference:

            objectives[reference] = objective["id"]

    return objectives


def create_objective(
    project_id,
    user_id,
    title,
    reference,
):
    """
    Creates the objective.

    The description comes ONLY from
    OBJECTIVE_DESCRIPTIONS.
    """

    description = OBJECTIVE_DESCRIPTIONS.get(reference, "").strip()

    payload = {
        "data": {
            "type": "objectives",
            "attributes": {
                "title": title,
                "reference": reference,
                "description": description,
            },
            "relationships": {
                "project": {
                    "data": {
                        "type": "projects",
                        "id": project_id,
                    }
                },
                "assigned_user": {
                    "data": {
                        "type": "users",
                        "id": user_id,
                    }
                },
            },
        }
    }

    response = api_post(f"/orgs/{ORG_ID}/projects/{project_id}/objectives", payload)

    if response.status_code in (200, 201):

        new_id = response.json()["data"]["id"]

        print(f"Created objective " f"[{reference}] {title} -> {new_id}")

        return new_id

    print(
        f"Objective error "
        f"[{reference}] {title}: "
        f"{response.status_code} "
        f"{response.text[:500]}"
    )

    return None


def update_objective_description(
    objective_id,
    reference,
):
    """
    Updates ONLY the objective description.

    This is used when the objective already exists.
    """

    description = OBJECTIVE_DESCRIPTIONS.get(reference, "").strip()

    payload = {
        "data": {
            "id": objective_id,
            "type": "objectives",
            "attributes": {"description": description},
        }
    }

    response = api_patch(f"/orgs/{ORG_ID}/objectives/{objective_id}", payload)

    if response.status_code in (200, 201, 202):

        print(f"Updated objective description " f"[{reference}] -> {objective_id}")

        return True

    print(
        f"Objective description update error "
        f"[{reference}]: "
        f"{response.status_code} "
        f"{response.text[:500]}"
    )

    return False


def ensure_objectives(
    project_id,
    auditor_id,
):
    """
    Ensures all objectives exist.

    Existing objectives:
        - matched by reference
        - description is updated

    Missing objectives:
        - created
        - description populated

    Returns:

        {
            "01": objective_api_id,
            "02": objective_api_id,
            ...
        }
    """

    current = existing_objectives(project_id)

    reference_to_objective_id = {}

    for reference, title in OBJECTIVE_REFERENCES:

        print(f"\nProcessing objective [{reference}]")

        if reference in current:

            objective_id = current[reference]

            print(f"Objective exists: " f"[{reference}] {title} -> {objective_id}")

            update_objective_description(objective_id, reference)

        else:

            objective_id = create_objective(
                project_id,
                auditor_id,
                title,
                reference,
            )

        if objective_id:

            reference_to_objective_id[reference] = objective_id

    return reference_to_objective_id


# =====================================================================
# STAGE 1b — CONTROLS
# =====================================================================


def existing_controls(objective_id):

    response = api_get(
        f"/orgs/{ORG_ID}/controls",
        params={
            "filter[objective.id]": objective_id,
            "fields[controls]": "control_id",
        },
    )

    response.raise_for_status()

    data = response.json().get("data", [])

    return {x["attributes"]["control_id"]: x["id"] for x in data}


def create_control(
    objective_id,
    control_id,
    description,
):

    payload = {
        "data": {
            "type": "controls",
            "attributes": {
                "control_id": control_id,
                "description": description,
            },
            "relationships": {
                "objective": {
                    "data": {
                        "type": "objectives",
                        "id": objective_id,
                    }
                }
            },
        }
    }

    response = api_post(f"/orgs/{ORG_ID}/objectives/{objective_id}/controls", payload)

    if response.status_code in (200, 201):

        new_id = response.json()["data"]["id"]

        print(f"    Created control " f"{control_id} -> {new_id}")

        return new_id

    print(
        f"    Control error "
        f"{control_id}: "
        f"{response.status_code} "
        f"{response.text[:500]}"
    )

    return None


def ensure_controls(
    reference_to_objective_id,
):

    control_map = {}

    for reference, controls in CONTROL_LIBRARY.items():

        objective_id = reference_to_objective_id.get(reference)

        if not objective_id:

            print(f"Skipping controls for " f"[{reference}]: no objective id")

            continue

        print(f"\nControls for objective [{reference}]:")

        current = existing_controls(objective_id)

        control_map[reference] = {}

        for control in controls:

            control_id = control["control_id"]

            if control_id in current:

                print(f"  Control exists: " f"{control_id} -> {current[control_id]}")

                control_map[reference][control_id] = current[control_id]

                continue

            new_control_id = create_control(
                objective_id,
                control_id,
                control["description"],
            )

            if new_control_id:

                control_map[reference][control_id] = new_control_id

    return control_map


# =====================================================================
# WALKTHROUGHS
# =====================================================================

WALKTHROUGH_FIELDS = (
    "control_design,"
    "preparer_signoff,"
    "detail_reviewer_signoff,"
    "general_reviewer_signoff,"
    "supplemental_reviewer_signoff,"
    "specialty_reviewer_signoff"
)


def get_walkthrough_id(control_id):

    response = api_get(
        f"/orgs/{ORG_ID}/controls/{control_id}",
        params={
            "include": "walkthrough",
            "fields[walkthroughs]": WALKTHROUGH_FIELDS,
        },
    )

    if response.status_code != 200:

        print(
            f"    Could not fetch control "
            f"{control_id}: "
            f"{response.status_code} "
            f"{response.text[:300]}"
        )

        return None

    included = response.json().get("included", [])

    for item in included:

        if item.get("type") == "walkthroughs":

            return item["id"]

    print(f"    No walkthrough found for " f"control {control_id}")

    return None


def update_walkthrough(
    walkthrough_id,
    control_design=True,
):

    payload = {
        "data": {
            "id": walkthrough_id,
            "type": "walkthroughs",
            "attributes": {"control_design": control_design},
        }
    }

    response = api_patch(f"/orgs/{ORG_ID}/walkthroughs/{walkthrough_id}", payload)

    if response.status_code in (200, 201, 202):

        print(f"    Walkthrough " f"{walkthrough_id} updated")

        return True

    print(
        f"    Walkthrough update error "
        f"{walkthrough_id}: "
        f"{response.status_code} "
        f"{response.text[:500]}"
    )

    return False


def create_control_test(
    control_id,
    testing_conclusion=True,
    testing_round_number=1,
):

    payload = {
        "data": {
            "type": "control_tests",
            "attributes": {
                "testing_round_number": testing_round_number,
                "not_applicable": False,
                "testing_conclusion": testing_conclusion,
            },
            "relationships": {
                "control": {
                    "data": {
                        "type": "controls",
                        "id": control_id,
                    }
                }
            },
        }
    }

    response = api_post(f"/orgs/{ORG_ID}/control_tests", payload)

    if response.status_code in (200, 201):

        print(f"    Test ticked for " f"control {control_id}")

        return True

    print(
        f"    Test error for "
        f"control {control_id}: "
        f"{response.status_code} "
        f"{response.text[:500]}"
    )

    return False


def ensure_walkthroughs_and_tests(
    control_map,
):

    for reference, controls in control_map.items():

        print(f"\nProcessing walkthrough/testing " f"for objective [{reference}]:")

        for control_id, api_id in controls.items():

            walkthrough_id = get_walkthrough_id(api_id)

            if walkthrough_id:

                update_walkthrough(walkthrough_id)

            create_control_test(api_id)


# =====================================================================
# STAGE 1d — RISKS
# =====================================================================


def existing_risks(objective_id):

    response = api_get(f"/orgs/{ORG_ID}/objectives/{objective_id}/risks")

    response.raise_for_status()

    data = response.json().get("data", [])

    return {x["attributes"]["risk_id"]: x["id"] for x in data}


def create_risk(
    objective_id,
    risk_id,
    title,
    description,
    impact,
    likelihood,
):

    payload = {
        "data": {
            "type": "risks",
            "attributes": {
                "risk_id": risk_id,
                "title": title,
                "description": description,
                "impact": impact,
                "likelihood": likelihood,
            },
            "relationships": {
                "objective": {
                    "data": {
                        "type": "objectives",
                        "id": objective_id,
                    }
                }
            },
        }
    }

    response = api_post(f"/orgs/{ORG_ID}/objectives/{objective_id}/risks", payload)

    if response.status_code in (200, 201):

        new_id = response.json()["data"]["id"]

        print(f"    Created risk " f"{risk_id} -> {new_id}")

        return new_id

    print(
        f"    Risk error "
        f"{risk_id}: "
        f"{response.status_code} "
        f"{response.text[:500]}"
    )

    return None


def ensure_risks(
    reference_to_objective_id,
):

    risk_map = {}

    for reference, risks in RISK_LIBRARY.items():

        objective_id = reference_to_objective_id.get(reference)

        if not objective_id:

            print(f"Skipping risks for " f"[{reference}]: " f"no objective id")

            continue

        print(f"\nRisks for objective [{reference}]:")

        current = existing_risks(objective_id)

        risk_map[reference] = {}

        for risk in risks:

            risk_id = risk["risk_id"]

            if risk_id in current:

                print(f"  Risk exists: {risk_id} -> {current[risk_id]}")

                risk_map[reference][risk_id] = current[risk_id]

                continue

            new_risk_id = create_risk(
                objective_id,
                risk_id,
                risk["title"],
                risk["description"],
                risk["impact"],
                risk["likelihood"],
            )

            if new_risk_id:

                risk_map[reference][risk_id] = new_risk_id

    return risk_map


# =====================================================================
# STAGE 1e — RISK <-> CONTROL LINKS (HighBond "mitigations")
# =====================================================================
#
# This is what fills the "Control count" column next to each risk.
# API: POST /orgs/{org_id}/mitigations  (control + risk + weight).
# The API has no "list mitigations" call, so links already made are
# remembered in a small JSON file next to this script to avoid
# creating duplicates when the script is run again.

# How much of the risk each control mitigates (integer, max 100).
DEFAULT_MITIGATION_WEIGHT = 100

MITIGATION_CACHE = Path(__file__).with_name("mitigations_done.json")


def _load_done_links():

    if MITIGATION_CACHE.exists():

        try:
            return set(json.loads(MITIGATION_CACHE.read_text()))
        except (ValueError, OSError):
            print("WARNING: could not read mitigations_done.json, starting empty")

    return set()


def _save_done_links(done):

    MITIGATION_CACHE.write_text(json.dumps(sorted(done), indent=2))


def create_mitigation(
    control_api_id,
    risk_api_id,
    weight=DEFAULT_MITIGATION_WEIGHT,
):

    payload = {
        "data": {
            "type": "mitigations",
            "attributes": {"weight": weight},
            "relationships": {
                "control": {
                    "data": {
                        "type": "controls",
                        "id": control_api_id,
                    }
                },
                "risk": {
                    "data": {
                        "type": "risks",
                        "id": risk_api_id,
                    }
                },
            },
        }
    }

    response = api_post(f"/orgs/{ORG_ID}/mitigations", payload)

    if response.status_code in (200, 201):

        return True

    print(
        f"    Mitigation error "
        f"control {control_api_id} -> risk {risk_api_id}: "
        f"{response.status_code} "
        f"{response.text[:500]}"
    )

    return False


def ensure_mitigations(
    control_map,
    risk_map,
):

    done = _load_done_links()

    for reference, risks in RISK_LIBRARY.items():

        # Default: every control of the objective mitigates its risk(s).
        default_ids = [c["control_id"] for c in CONTROL_LIBRARY.get(reference, [])]

        for risk in risks:

            risk_api_id = risk_map.get(reference, {}).get(risk["risk_id"])

            if not risk_api_id:

                print(
                    f"Skipping links for [{reference}] "
                    f"risk {risk['risk_id']}: no risk id"
                )

                continue

            wanted = risk.get("control_ids", default_ids)

            linked = 0

            print(
                f"\nLinking [{reference}] risk {risk['risk_id']} "
                f"to {len(wanted)} control(s):"
            )

            for control_id in wanted:

                control_api_id = control_map.get(reference, {}).get(control_id)

                if not control_api_id:

                    print(f"    No API id for control {control_id}")

                    continue

                key = f"{risk_api_id}:{control_api_id}"

                if key in done:

                    print(f"    Already linked: control {control_id}")

                    linked += 1

                    continue

                if create_mitigation(control_api_id, risk_api_id):

                    print(f"    Linked control {control_id}")

                    done.add(key)

                    linked += 1

            print(f"  -> {linked}/{len(wanted)} controls linked")

    _save_done_links(done)


# =====================================================================
# STAGE 2 — HTML TABLE HELPERS
# =====================================================================


TABLE_FONT = "Calibri,Arial,sans-serif"
TABLE_BORDER = "1px solid #bfbfbf"
TABLE_HEADER_BG = "#4472C4"
TABLE_TITLE_BG = "#2F5597"
TABLE_ZEBRA = "#F2F6FC"


def html_note(text):
    """Plain paragraph used for intros / notes above or between tables."""

    return (
        f'<p style="font-family:{TABLE_FONT};font-size:14px;'
        f'margin:0 0 12px 0;">{text}</p>'
    )


def render_excel_style_table(
    headers,
    rows,
    widths=None,
    nowrap_cols=(0,),
    aligns=None,
    title=None,
    intro=None,
    bold_last_col=False,
    bold_total_rows=True,
    header_bg=TABLE_HEADER_BG,
    zebra=TABLE_ZEBRA,
):
    """
    One table look for every report (matches the Excel layout):
    single blue header row, thin grey borders, light zebra striping.

    widths          : optional list of % hints, one per column. The browser
                      can still adjust them when a cell has longer text.
    nowrap_cols     : column indexes that must never wrap (e.g. Veh No).
    aligns          : optional list of "left" / "center" / "right" per column.
                      Default is centred for every column.
    title           : optional banner row inside the table (first row).
    intro           : optional plain paragraph shown above the heading.
    bold_last_col   : bold the last column (e.g. a result / total column).
    bold_total_rows : bold any row whose first cell is exactly "Total".
    """

    border = TABLE_BORDER

    if aligns is None:

        aligns = ["center"] * len(headers)

    html = ""

    if intro:

        html += html_note(intro)

    html += (
        '<table style="width:100%;border-collapse:collapse;'
        f"font-family:{TABLE_FONT};font-size:14px;"
        f'border:{border};margin-bottom:20px;">'
    )

    html += "<thead>"

    # Title lives INSIDE the table (banner row) so it travels with the
    # table when it is downloaded / copied on its own.
    if title:

        html += (
            f'<tr><th colspan="{len(headers)}" '
            f'style="background:{TABLE_TITLE_BG};color:#ffffff;'
            "font-size:17px;font-weight:bold;padding:12px 8px;"
            f'text-align:center;border:{border};">{title}</th></tr>'
        )

    html += "<tr>"

    for i, h in enumerate(headers):

        w = f"width:{widths[i]}%;" if widths else ""

        html += (
            f'<th style="{w}background:{header_bg};color:#ffffff;'
            "font-weight:bold;padding:10px 8px;text-align:center;"
            f'vertical-align:middle;border:{border};">{h}</th>'
        )

    html += "</tr></thead><tbody>"

    for r, row in enumerate(rows):

        bg = "#ffffff" if r % 2 == 0 else zebra

        first = str(row[0]).replace("&nbsp;", "").strip().lower() if row else ""

        total_row = bold_total_rows and first in ("total", "totals", "grand total")

        html += f'<tr style="background:{bg};">'

        for j, value in enumerate(row):

            nowrap = "white-space:nowrap;" if j in nowrap_cols else ""

            bold = (
                "font-weight:bold;"
                if (total_row or (bold_last_col and j == len(row) - 1))
                else ""
            )

            html += (
                f'<td style="padding:9px 8px;text-align:{aligns[j]};'
                "vertical-align:middle;word-wrap:break-word;"
                f'{nowrap}{bold}border:{border};">{value}</td>'
            )

        html += "</tr>"

    html += "</tbody></table>"

    return html


def render_table(
    section_title,
    headers,
    rows,
    right_align_from=1,
    intro=None,
    aligns=None,
    bold_last_col=False,
):
    """Compatibility wrapper: every report now uses the Excel-style table.

    Columns before `right_align_from` are left-aligned (labels); the rest
    are centred (numbers), unless `aligns` is given explicitly.
    """

    if aligns is None:

        aligns = ["left" if i < right_align_from else "center" for i in range(len(headers))]

    return render_excel_style_table(
        headers,
        rows,
        nowrap_cols=(),
        aligns=aligns,
        title=section_title,
        intro=intro,
        bold_last_col=bold_last_col,
    )


# =====================================================================
# ISSUE UPSERT
# =====================================================================


def upsert_issue(
    project_id,
    title,
    html,
    submitted_by_id=None,
):

    # Default owner is whoever submitted the report.
    # Fall back to DEFAULT_OWNER_ID only if no submitter was resolved.
    owner_id = submitted_by_id or DEFAULT_OWNER_ID

    # Explicit per-title overrides still win, if you want a specific
    # issue always owned by someone regardless of who submitted it.
    owner_id = ISSUE_OWNER_OVERRIDES.get(title, owner_id)

    response = api_get(f"/orgs/{ORG_ID}/projects/{project_id}/issues")

    response.raise_for_status()

    issues = response.json().get("data", [])

    issue_id = None

    for issue in issues:

        issue_title = issue.get("attributes", {}).get("title", "")

        if issue_title.strip().lower() == title.strip().lower():

            issue_id = issue["id"]
            break

    payload = {
        "data": {
            "type": "issues",
            "attributes": {
                "title": title,
                "description": html,
                "deficiency_type": "Deficiency",
            },
            "relationships": {
                "owner_user": {
                    "data": {
                        "type": "users",
                        "id": owner_id,
                    }
                }
            },
        }
    }

    if issue_id:

        payload["data"]["id"] = issue_id

        response = api_patch(f"/orgs/{ORG_ID}/issues/{issue_id}", payload)

        action = "Updated"

    else:

        response = api_post(f"/orgs/{ORG_ID}/projects/{project_id}/issues", payload)

        action = "Created"

    if response.status_code in (200, 201, 202):

        print(f"{action} issue: {title}")

    else:

        print(
            f"Issue error ({title}): "
            f"{response.status_code} "
            f"{response.text[:500]}"
        )


# =====================================================================
# HEADER FINDER
# =====================================================================


def find_header_row(
    file,
    sheet_name,
    must_contain,
):

    raw = pd.read_excel(
        file,
        sheet_name=sheet_name,
        header=None,
    )

    for i in range(len(raw)):

        row_text = " ".join(raw.iloc[i].fillna("").astype(str).tolist()).lower()

        if all(token.lower() in row_text for token in must_contain):

            return i

    return None


# =====================================================================
# REPORT — BREAD WEIGHT
# =====================================================================


def report_bread_weight_analysis(file):

    header_row = find_header_row(
        file,
        "Bread Weight Analysis",
        ["variety", "avg. weight"],
    )

    if header_row is None:
        raise Exception("Could not locate Bread Weight header row")

    df = pd.read_excel(
        file,
        sheet_name="Bread Weight Analysis",
        header=header_row,
    )

    df = df.loc[
        :,
        ~df.columns.astype(str).str.contains(
            "Unnamed",
            case=False,
            na=False,
        ),
    ]

    df.columns = [str(c).strip().title() for c in df.columns]

    df["Variety"] = df["Variety"].astype(str).str.strip()

    df = df[df["Variety"] != "0"]
    df = df[df["Variety"] != ""]
    df = df.dropna(how="all").reset_index(drop=True)

    total_idx = df[df["Variety"].str.upper() == "TOTAL"].index

    if len(total_idx):

        df = df.iloc[: total_idx[-1]].reset_index(drop=True)

    else:

        df = df.reset_index(drop=True)

    df["% Underweight"] = (
        pd.to_numeric(
            df["% Underweight"],
            errors="coerce",
        )
        * 100
    ).round(2)

    df["Avg. Weight"] = pd.to_numeric(
        df["Avg. Weight"],
        errors="coerce",
    ).round(2)

    df["% Underweight"] = df["% Underweight"].apply(
        lambda v: "" if pd.isna(v) else f"{v}%"
    )

    headers = [
        "Variety",
        "Sample",
        "Overweight",
        "Correct Weight",
        "Under Weight",
        "% Underweight",
        "Avg. Weight",
    ]

    rows = df[headers].values.tolist()

    html = render_table(
        "Bread Weight Analysis",
        headers,
        rows,
        right_align_from=1,
        intro=(
            "Automatically generated from the "
            "<b>Bread Weight Analysis</b> worksheet."
        ),
    )

    return "Bread Weight Analysis", html


# =====================================================================
# REPORT — MIXING CHART
# =====================================================================


def report_mixing_chart_analysis(file):

    header_row = find_header_row(
        file,
        "Mixing Chart Analysis",
        ["summary", "no."],
    )

    if header_row is None:
        raise Exception("Could not locate Mixing Chart header row")

    df = pd.read_excel(
        file,
        sheet_name="Mixing Chart Analysis",
        header=header_row,
    )

    df = df.loc[
        :,
        ~df.columns.astype(str).str.contains(
            "Unnamed",
            case=False,
            na=False,
        ),
    ]

    df = df.dropna(how="all")

    df.columns = [str(c).strip() for c in df.columns]

    df = df.rename(
        columns={
            "Summary": "Particulars",
            "No.": "Number",
        }
    )

    df["Particulars"] = df["Particulars"].astype(str).str.strip()

    df = df[df["Particulars"] != ""]

    df["Number"] = pd.to_numeric(
        df["Number"],
        errors="coerce",
    )

    percentage_rows = [
        "Production Target Achievement",
        "Utto Consumption % of Production",
    ]

    def format_number(row):

        if pd.isna(row["Number"]):
            return ""

        if row["Particulars"] in percentage_rows:
            return f"{row['Number']:.2%}"

        return f"{row['Number']:,.2f}"

    df["Number"] = df.apply(
        format_number,
        axis=1,
    )

    df = df.reset_index(drop=True)

    rows = df[["Particulars", "Number"]].values.tolist()

    html = render_table(
        "Mixing Chart Analysis",
        ["Particulars", "Number"],
        rows,
        right_align_from=1,
        intro=(
            "Automatically generated from the "
            "<b>Mixing Chart Analysis</b> worksheet."
        ),
    )

    return "Mixing Chart Analysis", html


# =====================================================================
# REPORT — BREAD DAMAGES
# =====================================================================


def _parse_bread_damage_sheet(file):
    """Parses the Bread Damages Analysis sheet once.
    Returns the three formatted blocks so callers can build
    separate issues from them.
    """

    sheet = "Bread Damages Analysis"

    raw = pd.read_excel(
        file,
        sheet_name=sheet,
        header=None,
    )

    def row_text(i):

        return " ".join(raw.iloc[i].fillna("").astype(str).tolist())

    section_titles = {
        "ingredients": "analysis of the damages sent to ingredients",
        "production": "analysis of production damages",
        "market": "market analysis",
    }

    starts = {}

    for i in range(len(raw)):

        text = row_text(i).lower()

        for key, needle in section_titles.items():

            if needle in text:
                starts[key] = i

    missing = [k for k in section_titles if k not in starts]

    if missing:

        raise Exception(
            f"Bread Damages Analysis: " f"could not locate section(s) {missing}"
        )

    ordered = sorted(starts.items(), key=lambda kv: kv[1])

    bounds = {}

    for idx, (key, start_row) in enumerate(ordered):

        end_row = ordered[idx + 1][1] if idx + 1 < len(ordered) else len(raw)

        bounds[key] = (start_row, end_row)

    def extract_block(key):

        start_row, end_row = bounds[key]

        header_row_idx = start_row + 1

        header_cells = raw.iloc[header_row_idx].tolist()

        while header_cells and (
            pd.isna(header_cells[-1]) or str(header_cells[-1]).strip() == ""
        ):

            header_cells.pop()

        n_cols = len(header_cells)

        value_labels = [str(h).strip() for h in header_cells[1:]]

        block = raw.iloc[header_row_idx + 1 : end_row, :n_cols].copy()

        block.columns = ["Particulars"] + value_labels

        block["Particulars"] = block["Particulars"].astype(str).str.strip()

        block = block[
            block["Particulars"].notna()
            & (block["Particulars"] != "")
            & (block["Particulars"] != "nan")
        ]

        block = block.reset_index(drop=True)

        date_cols = [c for c in value_labels if c in ("As at Date", "To Date")]

        if date_cols:

            opening_mask = block["Particulars"].str.contains(
                "Opening Balance",
                case=False,
                na=False,
            )

            if opening_mask.any():

                idx = block[opening_mask].index[0]

                as_at = (
                    block.loc[idx, "As at Date"]
                    if "As at Date" in block.columns
                    else None
                )

                to_date = (
                    block.loc[idx, "To Date"] if "To Date" in block.columns else None
                )

                def fmt_date(value):

                    if pd.isna(value):
                        return None

                    return pd.to_datetime(
                        value,
                        dayfirst=True,
                    ).strftime("%d %B %Y")

                as_at_str = fmt_date(as_at)

                to_date_str = fmt_date(to_date)

                if as_at_str and to_date_str:

                    block.loc[idx, "Particulars"] = (
                        f"Opening Balance " f"({as_at_str} to {to_date_str})"
                    )

                elif as_at_str:

                    block.loc[idx, "Particulars"] = (
                        f"Opening Balance " f"(as at {as_at_str})"
                    )

            block = block.drop(columns=date_cols)

            value_labels = [c for c in value_labels if c not in date_cols]

        return block, value_labels

    ingredients_df, ingredients_cols = extract_block("ingredients")

    production_df, production_cols = extract_block("production")

    market_df, market_cols = extract_block("market")

    for col in ingredients_cols:

        ingredients_df[col] = pd.to_numeric(
            ingredients_df[col],
            errors="coerce",
        )

    production_df[production_cols[0]] = pd.to_numeric(
        production_df[production_cols[0]],
        errors="coerce",
    )

    market_df[market_cols[0]] = pd.to_numeric(
        market_df[market_cols[0]],
        errors="coerce",
    )

    production_pct_rows = [
        "Production Damages Rate C=(A/B)%",
        "Key Performance Indicator (D)",
        "Excess Damage Rate = E",
    ]

    market_pct_rows = [
        "Market Damages Rate E=C/D",
        "Key Performance Indicator (F)",
        "Excess Damage Rate = G",
    ]

    def fmt_simple(
        row,
        col,
        pct_rows,
    ):

        value = row[col]

        if pd.isna(value):
            return ""

        if row["Particulars"] in pct_rows:

            return f"{value * 100:.2f}%"

        return f"{value:,.2f}"

    def fmt_ingredients(value):

        if pd.isna(value):
            return ""

        return f"{value:,.2f}"

    for col in ingredients_cols:

        ingredients_df[col] = ingredients_df[col].map(fmt_ingredients)

    production_df[production_cols[0]] = production_df.apply(
        lambda row: fmt_simple(
            row,
            production_cols[0],
            production_pct_rows,
        ),
        axis=1,
    )

    market_df[market_cols[0]] = market_df.apply(
        lambda row: fmt_simple(
            row,
            market_cols[0],
            market_pct_rows,
        ),
        axis=1,
    )

    return (
        ingredients_df,
        ingredients_cols,
        production_df,
        production_cols,
        market_df,
        market_cols,
    )


def report_damages_sent_to_ingredients(file):

    (
        ingredients_df,
        ingredients_cols,
        _,
        _,
        _,
        _,
    ) = _parse_bread_damage_sheet(file)

    html = render_table(
        "Analysis of Damages Sent to Ingredients",
        ["Particulars"] + ingredients_cols,
        ingredients_df.values.tolist(),
        right_align_from=1,
        intro=(
            "Automatically generated from the "
            "<b>Bread Damages Analysis</b> worksheet."
        ),
    )

    return "Analysis of Damages Sent to Ingredients", html


def report_bread_damage_analysis(file):

    (
        _,
        _,
        production_df,
        production_cols,
        market_df,
        market_cols,
    ) = _parse_bread_damage_sheet(file)

    html = html_note(
        "Automatically generated from the <b>Bread Damages Analysis</b> worksheet."
    )

    html += render_table(
        "Analysis of Production Damages",
        ["Particulars"] + production_cols,
        production_df.values.tolist(),
        right_align_from=1,
    )

    html += render_table(
        "Market Analysis",
        ["Particulars"] + market_cols,
        market_df.values.tolist(),
        right_align_from=1,
    )

    return "Bread Damage Analysis", html


# =====================================================================
# REPORT — GENERATOR FUEL
# =====================================================================


def report_generator_fuel_consumption(file):

    raw = pd.read_excel(
        file,
        sheet_name="Generator Fuel Consumption Anal",
        header=None,
    )

    raw = raw.fillna("")

    target_cols = [
        "details",
        "managers book",
        "tracker",
        "difference",
    ]

    header_rows = []

    for i, row in raw.iterrows():

        vals = [str(v).strip().lower() for v in row.tolist()]

        if all(any(t == v for v in vals) for t in target_cols):

            header_rows.append(i)

    if not header_rows:

        raise Exception("Generator Fuel Consumption table not found")

    tables_html = []

    for idx, header_row in enumerate(header_rows):

        start = header_row

        end = header_rows[idx + 1] if idx + 1 < len(header_rows) else len(raw)

        block = raw.iloc[start:end].reset_index(drop=True)

        block.columns = [str(c).strip() for c in block.iloc[0]]

        block = block.iloc[1:].reset_index(drop=True)

        col_map = {}

        for col in block.columns:

            c_low = col.strip().lower()

            if c_low == "details":
                col_map[col] = "Details"

            elif c_low == "managers book":
                col_map[col] = "Managers Book"

            elif c_low == "tracker":
                col_map[col] = "Tracker"

            elif c_low == "difference":
                col_map[col] = "Variance"

        block = block.rename(columns=col_map)

        needed = [
            "Details",
            "Managers Book",
            "Tracker",
            "Variance",
        ]

        if not all(col in block.columns for col in needed):
            continue

        block = block[needed]

        block["Details"] = block["Details"].astype(str).str.strip()

        numeric_cols = {}

        for col in [
            "Managers Book",
            "Tracker",
            "Variance",
        ]:

            numeric_cols[col] = pd.to_numeric(
                block[col],
                errors="coerce",
            )

        mask = block["Details"] != ""

        block = block[mask].reset_index(drop=True)

        for col in numeric_cols:

            numeric_cols[col] = numeric_cols[col][mask].reset_index(drop=True)

        has_data = any(
            (numeric_cols[col].notna() & (numeric_cols[col] != 0)).any()
            for col in numeric_cols
        )

        if block.empty or not has_data:
            continue

        for col in [
            "Managers Book",
            "Tracker",
            "Variance",
        ]:

            block[col] = numeric_cols[col].map(
                lambda x: "" if pd.isna(x) else f"{x:,.2f}"
            )

        tables_html.append(
            render_table(
                "Generator Fuel Consumption Analysis",
                needed,
                block[needed].values.tolist(),
                right_align_from=1,
                intro=(
                    "Automatically generated from the "
                    "<b>Generator Fuel Consumption Analysis</b> "
                    "worksheet."
                ),
            )
        )

    if not tables_html:

        raise Exception("Generator Fuel Consumption table not found")

    return (
        "Generator Fuel Consumption Analysis",
        "".join(tables_html),
    )


# =====================================================================
# REPORT — PACKING EFFICIENCY
# =====================================================================


def report_packing_efficiency(file):

    raw = pd.read_excel(
        file,
        sheet_name="Production Efficiency",
        header=None,
    )

    # 1. locate "TABLE 2"
    table2_row = None
    for i in range(len(raw)):
        row_text = " ".join(raw.iloc[i].fillna("").astype(str).tolist()).lower()
        if "table 2" in row_text:
            table2_row = i
            break

    if table2_row is None:
        raise Exception("TABLE 2 (Packing Efficiency) not found")

    # 2. locate the Details / Totals header row after it
    header_idx = None
    label_col = None
    value_col = None

    for i in range(table2_row, min(table2_row + 6, len(raw))):
        cells = [str(v).strip().lower() for v in raw.iloc[i].fillna("").tolist()]
        if "details" in cells and "totals" in cells:
            header_idx = i
            label_col = cells.index("details")
            value_col = cells.index("totals")
            break

    if header_idx is None:
        raise Exception("Packing Efficiency 'Details/Totals' header not found")

    # 3. collect rows until DATE row / blank run
    rows = []

    for i in range(header_idx + 1, len(raw)):

        label = raw.iat[i, label_col]
        value = raw.iat[i, value_col]

        label = "" if pd.isna(label) else str(label).strip()

        if label.upper().startswith("DATE"):
            break

        if label == "":
            continue

        value = pd.to_numeric(value, errors="coerce")

        if pd.isna(value):
            formatted = ""
        elif "Percentage of Packing Efficiency Achieved" in label:
            formatted = f"{value * 100:.0f}%"
        elif "Actual Packing Efficiency Achieved" in label:
            formatted = f"{value:.2f}%"
        elif "Cost /(Savings) Implication" in label and value < 0:
            formatted = f"({abs(value):,.2f})"
        else:
            formatted = f"{value:,.2f}"

        rows.append([label, formatted])

        # The table ends at the Cost/(Savings) Implication row
        if "Cost /(Savings) Implication" in label:
            break

    if not rows:
        raise Exception("Packing Efficiency table is empty")

    html = render_table(
        "Packing Efficiency",
        ["Particulars", "Totals"],
        rows,
        right_align_from=1,
        intro=(
            "Automatically generated from the " "<b>Packing Efficiency</b> worksheet."
        ),
    )

    return "Packing Efficiency", html


# =====================================================================
# REPORT — PRODUCTION EFFICIENCY
# =====================================================================


def report_production_efficiency(file):

    header_row = find_header_row(
        file,
        "Production Efficiency",
        ["details", "totals"],
    )

    if header_row is None:

        raise Exception("Could not locate Production Efficiency table")

    df = pd.read_excel(
        file,
        sheet_name="Production Efficiency",
        header=header_row,
    )

    df = df.loc[
        :,
        ~df.columns.astype(str).str.contains(
            "Unnamed",
            case=False,
            na=False,
        ),
    ]

    df = df.dropna(how="all")

    df.columns = [str(c).strip().title() for c in df.columns]

    df = df.rename(
        columns={
            "Details": "Particulars",
            "Totals": "Totals",
        }
    )

    mask = (
        df["Particulars"]
        .astype(str)
        .str.upper()
        .str.contains(
            "TABLE 2|PACKING EFFICIENCY",
            regex=True,
            na=False,
        )
    )

    if mask.any():

        cut_pos = mask.to_numpy().nonzero()[0][0]

        df = df.iloc[:cut_pos]

    df["Particulars"] = df["Particulars"].astype(str).str.strip()

    df = df[df["Particulars"] != ""]

    df["Totals"] = pd.to_numeric(
        df["Totals"],
        errors="coerce",
    )

    def fmt(row):

        if pd.isna(row["Totals"]):
            return ""

        # Substring match (not exact-equals) so a stray/missing
        # space in the sheet's label doesn't silently skip the
        # percentage conversion.
        if "Percentage of Production Efficiency Achieved" in row["Particulars"]:

            return f"{row['Totals'] * 100:.0f}%"

        return f"{row['Totals']:,.2f}"

    df["Totals"] = df.apply(
        fmt,
        axis=1,
    )

    df = df.reset_index(drop=True)

    html = render_table(
        "Production Efficiency",
        ["Particulars", "Totals"],
        df[["Particulars", "Totals"]].values.tolist(),
        right_align_from=1,
        intro=(
            "Automatically generated from the "
            "<b>Production Efficiency</b> worksheet."
        ),
    )

    return "Production Efficiency", html


# =====================================================================
# REPORT — VEHICLE FUEL  (Excel-style layout)
# =====================================================================


def report_vehicle_fuel_consumption(file):

    header_row = find_header_row(
        file,
        "Vehicle Mileage and Fuel Analys",
        ["month", "veh no", "route", "opening mileage"],
    )

    if header_row is None:
        raise Exception("Vehicle Mileage table not found")

    df = pd.read_excel(
        file,
        sheet_name="Vehicle Mileage and Fuel Analys",
        header=header_row,
    )

    df.columns = df.columns.astype(str).str.strip()

    df = df[df["Veh No"].notna()].reset_index(drop=True)

    # NOTHING is calculated here: every column is read straight from the
    # sheet. Candidates are tried in order (exact, then startswith, then
    # contains, all case-insensitive).
    def pick_col(*candidates, required=True):
        cols = list(df.columns)
        for cand in candidates:
            for c in cols:
                if c.strip().upper() == cand.upper():
                    return c
        for cand in candidates:
            for c in cols:
                if c.strip().upper().startswith(cand.upper()):
                    return c
        for cand in candidates:
            for c in cols:
                if cand.upper() in c.strip().upper():
                    return c
        if required:
            raise Exception(
                f"Vehicle table: no column matching {list(candidates)}. "
                f"Sheet has: {cols}"
            )
        return None

    def as_text(series, decimals=2):
        """Text from the sheet is passed through untouched; numbers are
        only formatted for display."""

        def f(v):
            if pd.isna(v):
                return ""
            if isinstance(v, str):
                return v.strip()
            return f"{v:,.{decimals}f}"

        return series.map(f)

    veh = df[pick_col("Veh No")].astype(str).str.strip()
    route = as_text(df[pick_col("Route")])

    # Distance shown as a plain whole number (e.g. 3697), no separators
    dist = df[pick_col("Distance Covered", "KM")].map(
        lambda v: (
            ""
            if pd.isna(v)
            else v.strip() if isinstance(v, str) else str(int(round(v)))
        )
    )

    consumed = as_text(df[pick_col("Fuel Consumed", "Actual Fuel", "FUEL")])
    eff = as_text(df[pick_col("Actual Efficiency", "ACTUAL")])
    kpi = as_text(df[pick_col("KPI")])

    # e.g. "1.38 Litres Saved" / "178.00 Litres Loss" - shown exactly as in the sheet
    saving = as_text(df[pick_col("Fuel Saving", "Saving", "Excess", "Variation")])

    perf_col = pick_col("Performance", required=False)

    if perf_col:
        perf = as_text(df[perf_col])
    else:
        # No Performance column in the sheet: read it off the saving text
        perf = saving.map(
            lambda t: (
                "Efficient"
                if "saved" in t.lower()
                else "Inefficient" if "loss" in t.lower() else ""
            )
        )

    # Cost Impact: read straight from the sheet (nothing is calculated).
    cost_col = pick_col("Cost Impact", "Cost", required=False)

    if cost_col:
        cost_impact = as_text(df[cost_col])
    else:
        cost_impact = None
        print("WARNING: no 'Cost Impact' column found on vehicle sheet")

    out = pd.DataFrame(
        {
            "Veh No": veh,
            "Route": route,
            "Distance Covered (km)": dist,
            "Fuel Consumed (Litres)": consumed,
            "Actual Efficiency (km/L)": eff,
            "KPI (km/L)": kpi,
            "Fuel Saving/(Excess) (Litres)": saving,
            "Performance": perf,
        }
    )

    widths = [12, 14, 10, 12, 12, 7, 17, 16]

    if cost_impact is not None:
        out["Cost Impact"] = cost_impact
        widths = [10, 12, 9, 11, 11, 7, 15, 14, 11]

    headers = list(out.columns)

    html = render_excel_style_table(
        headers,
        out[headers].values.tolist(),
        # Starting hints only: the browser still adjusts to longer wording.
        widths=widths,
        nowrap_cols=(0,),  # Veh No never wraps
        title="Vehicles’ Fuel Consumption Analysis",
        intro=(
            "Automatically generated from the "
            "<b>Vehicle Mileage and Fuel Analysis</b> worksheet."
        ),
    )

    return "Vehicles’ fuel consumption", html


# =====================================================================
# REPORT — DEBTORS
# =====================================================================


def report_debtors_analysis(file):

    header_row = find_header_row(
        file,
        "Debtors Analysis",
        [
            "customer name",
            "customergroup",
            "outstanding debt",
        ],
    )

    if header_row is None:

        raise Exception("Debtors Analysis table not found")

    df = pd.read_excel(
        file,
        sheet_name="Debtors Analysis",
        header=header_row,
    )

    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.replace(
            "_",
            " ",
            regex=False,
        )
    )

    df = df.rename(
        columns={
            "CustomerGroup": "Customer Group",
            "Total Security": "Security Deposit",
        }
    )

    df = df[df["Customer Name"].notna()].reset_index(drop=True)

    headers = [
        "Customer Name",
        "Customer Group",
        "Outstanding Debt",
        "Security Deposit",
        "Days Since Last Payment",
        "Payment Terms",
    ]

    missing = [h for h in headers if h not in df.columns]

    if missing:

        raise Exception(
            f"Debtors Analysis: "
            f"missing expected column(s) {missing}. "
            f"Sheet has: {list(df.columns)}"
        )

    number_columns = [
        "Outstanding Debt",
        "Security Deposit",
        "Days Since Last Payment",
    ]

    for col in number_columns:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce",
        ).map(lambda x: "" if pd.isna(x) else f"{x:,.2f}")

    aligns = [
        "left",
        "left",
        "right",
        "right",
        "right",
        "left",
    ]

    html = render_table(
        "Debtor Balance Analysis",
        headers,
        df[headers].values.tolist(),
        aligns=aligns,
        bold_last_col=False,
        intro=(
            "Automatically generated from the " "<b>Debtors Analysis</b> worksheet."
        ),
    )

    return "Debtor Balance Analysis", html


# =====================================================================
# REPORT — STOCK VERIFICATION
# =====================================================================


def report_stock_verification(file):

    sheet = "Stock verification"

    raw = pd.read_excel(
        file,
        sheet_name=sheet,
        header=None,
    )

    header_row = None

    for i in range(len(raw)):

        if (
            raw.iloc[i]
            .astype(str)
            .str.contains(
                "Item Number",
                na=False,
            )
            .any()
        ):

            header_row = i
            break

    if header_row is None:

        raise Exception(
            "Could not locate 'Item Number' header row " "in Stock Verification sheet"
        )

    # Grand total variance cost (read straight from the sheet's
    # "GRAND TOTAL - VARIANCE COST (ALL TABLES)" row; the last number
    # on that row is the value).
    grand_total_cost = None

    for i in range(len(raw)):

        cells = [v for v in raw.iloc[i].tolist() if not pd.isna(v)]

        if not cells:
            continue

        label = str(cells[0]).strip().lower()

        if (("grand total" in label and "variance cost" in label)
    or "total variance value - all categories" in label
             ):

            nums = pd.to_numeric(pd.Series(cells[1:]), errors="coerce").dropna()

            if len(nums):
                grand_total_cost = float(nums.iloc[-1])

            break

    if grand_total_cost is None:
        print("WARNING: 'GRAND TOTAL - VARIANCE COST' row not found on stock sheet")

    df = raw.iloc[header_row:].reset_index(drop=True)

    header_line = df.iloc[0].astype(str)

    block_starts = [
        i for i, value in enumerate(header_line) if "item number" in str(value).lower()
    ]

    block_starts.append(len(header_line))

    block_names = [
        "BREAD STOCK",
        "SUPA PRODUCTS",
        "POLYBAGS",
        "RAW MATERIALS",
    ]

    def clean_block(
        start,
        end,
    ):

        block = df.iloc[:, start:end].copy()

        block = block.dropna(axis=1, how="all")

        block = block.dropna(how="all")

        if block.shape[0] == 0:
            return None

        block.columns = block.iloc[0]

        block = block[1:].reset_index(drop=True)

        block = block.loc[:, ~block.columns.duplicated()].copy()

        # Normalise the sheet's "Variance Cost" header (any spacing/case).
        # Only a header containing BOTH "variance" and "cost" is matched,
        # so "Unit Cost" is never mistaken for it. "variance" in the name
        # also means it is converted to a number automatically below.
        def is_variance_cost(name):
            n = str(name).lower()
            return "variance" in n and ("cost" in n or "value" in n)

        block.columns = [
            "Variance Cost" if is_variance_cost(c) else c for c in block.columns
        ]

        block = block.loc[:, ~block.columns.duplicated()].copy()

        if block.shape[1] == 0:
            return None

        numeric_cols = [
            c
            for c in block.columns
            if any(
                k in str(c).lower()
                for k in [
                    "sap",
                    "physical",
                    "variance",
                ]
            )
        ]

        for col in numeric_cols:

            block[col] = pd.to_numeric(
                block[col],
                errors="coerce",
            )

        first_col = block.columns[0]

        def mark_total(row):

            item = str(row[first_col]).strip()

            has_values = any(pd.notna(row[col]) for col in numeric_cols)

            # Total rows are sometimes labelled in the Item Number column
            # itself, e.g. "TOTAL (400g equivalent)" or "TOTAL".
            if item.upper().startswith("TOTAL"):

                return "TOTAL"

            if (
                item
                in [
                    "",
                    "nan",
                    "none",
                    "NaN",
                ]
                and has_values
            ):

                return "TOTAL"

            return row[first_col]

        block[first_col] = block.apply(
            mark_total,
            axis=1,
        )

        block = block[
            ~block[first_col]
            .astype(str)
            .str.lower()
            .isin(
                [
                    "nan",
                    "none",
                    "",
                ]
            )
        ]

        return block.reset_index(drop=True)

    results = {}

    for i in range(len(block_starts) - 1):

        block = clean_block(
            block_starts[i],
            block_starts[i + 1],
        )

        if block is not None:

            name = block_names[i] if i < len(block_names) else f"BLOCK_{i + 1}"

            results[name] = block

    bread_df = results.get("BREAD STOCK")

    supa_df = results.get("SUPA PRODUCTS")

    polybags_df = results.get("POLYBAGS")

    raw_df = results.get("RAW MATERIALS")

    if bread_df is None or supa_df is None or polybags_df is None or raw_df is None:

        raise Exception(
            "Stock Verification: one or more blocks "
            "(Bread/Supa/Polybags/Raw) could not be parsed"
        )

    bread_total_df = bread_df[
        (bread_df["Item Number"] == "TOTAL")
        & bread_df["Physical Stock"].notna()
        & bread_df["Variance"].notna()
    ].reset_index(drop=True)

    # Always label the total row, whatever the sheet calls it
    # (e.g. "TOTAL (qty in 400g equivalents)").
    bread_total_df["Item Description"] = "Bread Stock"

    bread_total_df["UoM"] = bread_total_df["UoM"].fillna("Loaves")

    polybags_total_df = polybags_df[
        (polybags_df["Item Number"] == "TOTAL")
        & polybags_df["Physical Stock"].notna()
        & polybags_df["Variance"].notna()
    ].reset_index(drop=True)

    # Always label the total row "Polybags" (the sheet just says "TOTAL").
    polybags_total_df["Item Description"] = "Polybags"

    polybags_total_df["UoM"] = polybags_total_df["UoM"].fillna("Pieces")

    raw_total_df = (
        raw_df[raw_df["Item Number"].fillna("").str.upper() != "TOTAL"]
        .drop(columns=["Item Number"])
        .reset_index(drop=True)
    )

    summary_df = (
        pd.concat(
            [
                bread_total_df,
                polybags_total_df,
                raw_total_df,
            ],
            ignore_index=True,
        )
        .drop(columns=["Item Number"])
        .reset_index(drop=True)
    )

    supa_total_df = supa_df[
        (supa_df["Item Number"].fillna("").str.upper() != "TOTAL")
        & (supa_df["Variance"].fillna(0) != 0)
    ].reset_index(drop=True)

    def build_table(
        section_title,
        data,
        decimals,
    ):

        has_cost = "Variance Cost" in data.columns

        def fmt(value, places):
            return "" if pd.isna(value) else f"{value:,.{places}f}"

        rows = []

        for _, row in data.iterrows():

            line = [
                row["Item Description"],
                row["UoM"],
                f'{row["SAP Quantity"]:,.{decimals}f}',
                f'{row["Physical Stock"]:,.{decimals}f}',
                f'{row["Variance"]:,.{decimals}f}',
            ]

            if has_cost:
                line.append(fmt(row["Variance Cost"], 2))

            rows.append(line)

        headers = [
            "Item Description",
            "UoM",
            "Stock as per SAP",
            "Physical Stock",
            "Variance",
        ]

        widths = [36, 12, 18, 17, 17]
        aligns = ["left", "center", "center", "center", "center"]

        if has_cost:
            headers.append("Variance Cost")
            widths = [30, 10, 15, 15, 14, 16]
            aligns.append("center")

        return render_excel_style_table(
            headers,
            rows,
            widths=widths,
            nowrap_cols=(),
            aligns=aligns,
            title=section_title,
        )

    html = html_note(
        "Automatically generated from the <b>Stock Verification</b> worksheet."
    )

    if grand_total_cost is not None:

        html += html_note(f"Total variance cost was <b>{grand_total_cost:,.2f}</b>.")

    if not summary_df.empty:

        html += build_table(
            "Stock Verification Summary",
            summary_df,
            2,
        )

    if not supa_total_df.empty:

        html += build_table(
            "Supa Products Stock Variances",
            supa_total_df,
            0,
        )

    else:

        html += html_note(
            "No Supa Products stock variances were recorded this period."
        )

    if summary_df.empty and supa_total_df.empty:

        raise Exception(
            "Stock Verification: no data found "
            "in either the Summary or Supa Products blocks"
        )

    return "Physical Stock Verification", html


# =====================================================================
# CASH VERIFICATION
# =====================================================================


def _find_sheet(file, wanted):
    """Case/space-insensitive sheet lookup (handles truncated names)."""
    xl = pd.ExcelFile(file)
    target = wanted.lower().replace(" ", "")
    for name in xl.sheet_names:
        if name.lower().replace(" ", "") == target:
            return name
    for name in xl.sheet_names:
        if target in name.lower().replace(" ", ""):
            return name
    raise Exception(f"Sheet '{wanted}' not found. Sheets: {xl.sheet_names}")


def report_cash_verification(file):

    sheet = _find_sheet(file, "Cash Count")

    raw = pd.read_excel(file, sheet_name=sheet, header=None)

    def find_row(prefix):
        """Return the list of non-empty cells AFTER the label for the
        first row whose first non-empty cell starts with `prefix`."""
        prefix = prefix.lower()
        for i in range(len(raw)):
            cells = [v for v in raw.iloc[i].tolist() if not pd.isna(v)]
            if not cells:
                continue
            if str(cells[0]).strip().lower().startswith(prefix):
                return cells[1:]
        return None

    def last_value(prefix, required=True):
        vals = find_row(prefix)
        if not vals:
            if required:
                raise Exception(f"Cash Count: '{prefix}' row not found")
            return None
        return vals[-1]

    def to_num(v):
        n = pd.to_numeric(v, errors="coerce")
        return 0 if pd.isna(n) else n

    def money(n):
        return f"{n:,.0f}" if float(n).is_integer() else f"{n:,.2f}"

    # --- header block ---
    branch = str(last_value("Name of the Branch")).strip()

    cf_raw = last_value("Cash flow No")
    try:
        cashflow_no = str(int(float(cf_raw)))
    except (TypeError, ValueError):
        cashflow_no = str(cf_raw).strip()

    date_raw = last_value("Date of the Cash verification")
    try:
        date_str = pd.to_datetime(date_raw).strftime("%d %B %Y")
    except Exception:
        date_str = str(date_raw).strip()

    # --- reconciliation block ---
    cash_bf = to_num(last_value("Cash B/F"))
    voucher = to_num(last_value("Voucher", required=False))
    iou = to_num(last_value("IOU", required=False))
    total_out = to_num(last_value("Total Cash out", required=False)) or (voucher + iou)
    cash_balance = to_num(last_value("Cash balance", required=False)) or (
        cash_bf - total_out
    )
    cash_at_hand = to_num(last_value("Cash at hand"))
    difference = cash_at_hand - cash_balance

    diff_label = "Difference / (Shortage)  G = F - E"
    if difference < 0:
        diff_str = f"({money(abs(difference))})"
    else:
        diff_str = money(difference)

    recon_html = render_table(
        f"Cash Reconciliation As At {date_str}",
        ["Details", "Amount Ksh", "Amount Ksh"],
        [
            ["Cash B/F  = A", "", money(cash_bf)],
            ["Cash out", "", ""],
            ["&nbsp;&nbsp;&nbsp;&nbsp;Voucher  = B", money(voucher), ""],
            ["&nbsp;&nbsp;&nbsp;&nbsp;IOU  = C", money(iou), ""],
            ["Total Cash out  D = B + C", "", money(total_out)],
            ["Cash balance  E = A - D", "", money(cash_balance)],
            ["Cash at hand  F", "", money(cash_at_hand)],
            [diff_label, "", diff_str],
        ],
        aligns=["left", "right", "right"],
        bold_last_col=True,
    )

    return "Cash Verification", recon_html


# =====================================================================
# REPORT REGISTRY
# =====================================================================

REPORT_FUNCTIONS = [
    report_stock_verification,
    report_cash_verification,
    report_bread_weight_analysis,
    report_mixing_chart_analysis,
    report_bread_damage_analysis,
    report_damages_sent_to_ingredients,
    report_generator_fuel_consumption,
    report_packing_efficiency,
    report_production_efficiency,
    report_vehicle_fuel_consumption,
    report_debtors_analysis,
]


# =====================================================================
# FILE SELECTION
# =====================================================================


def pick_file():

    files = sorted(
        f
        for f in FOLDER.iterdir()
        if (f.suffix.lower() in (".xlsx", ".xls") and not f.name.startswith("~$"))
    )

    if not files:

        raise Exception(f"No workbooks found in {FOLDER}")

    print("\nFiles:")

    for i, file in enumerate(
        files,
        1,
    ):

        print(i, file.name)

    choice = int(input("\nFile #: "))

    if choice < 1 or choice > len(files):

        raise ValueError("Invalid file number.")

    return files[choice - 1]


# =====================================================================
# MAIN
# =====================================================================


def main():

    validate_libraries()

    file = pick_file()

    print("\nSelected file:", file.name)

    # ---------------------------------------------------------------
    # PROJECT
    # ---------------------------------------------------------------

    print("\n=== STAGE 1: PROJECT SETUP ===")

    info = read_submission_info(file)

    project_id = find_or_create_project(info)

    ensure_risk_assurance(project_id)

    ensure_collaborators(
        project_id,
        info["auditor_id"],
    )

    # ---------------------------------------------------------------
    # OBJECTIVES
    # ---------------------------------------------------------------

    reference_to_objective_id = ensure_objectives(
        project_id,
        info["auditor_id"],
    )

    print("\nObjective mapping:")

    for reference, objective_id in reference_to_objective_id.items():

        description = OBJECTIVE_DESCRIPTIONS.get(reference, "")

        print(f"  [{reference}] " f"{objective_id}")

        print(f"      Description: " f"{description}")

    # ---------------------------------------------------------------
    # CONTROLS
    # ---------------------------------------------------------------

    print("\n=== STAGE 1b: CONTROLS ===")

    control_map = ensure_controls(reference_to_objective_id)

    # ---------------------------------------------------------------
    # RISKS
    # ---------------------------------------------------------------

    print("\n=== STAGE 1d: RISKS ===")

    risk_map = ensure_risks(reference_to_objective_id)

    # ---------------------------------------------------------------
    # RISK <-> CONTROL LINKS  (fills the "Control count" column)
    # ---------------------------------------------------------------

    print("\n=== STAGE 1e: RISK <-> CONTROL LINKS ===")

    ensure_mitigations(control_map, risk_map)

    # ---------------------------------------------------------------
    # WALKTHROUGHS / TESTS
    # ---------------------------------------------------------------

    if TICK_WALKTHROUGH_AND_TESTS:

        print("\n=== STAGE 1c: " "WALKTHROUGH + TESTING RESULTS ===")

        ensure_walkthroughs_and_tests(control_map)

    else:

        print(
            "\n(Skipping walkthrough/testing tick "
            "-- left blank/pending for the auditor)"
        )

    # ---------------------------------------------------------------
    # ISSUES / REPORTS
    # ---------------------------------------------------------------

    print("\n=== STAGE 2: ISSUES ===")

    for report_fn in REPORT_FUNCTIONS:

        try:

            title, html = report_fn(file)

            upsert_issue(
                project_id,
                title,
                html,
                submitted_by_id=info["auditor_id"],
            )

        except Exception as e:

            print(f"Skipped " f"{report_fn.__name__}: " f"{e}")

    print("\nDone.")


if __name__ == "__main__":
    main()