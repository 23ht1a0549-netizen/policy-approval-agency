import json
import streamlit as st
import pandas as pd

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="Policy Approval Agent",
    page_icon="✅",
    layout="wide"
)


# -------------------------------------------------
# Load Data
# -------------------------------------------------

def load_rules():
    with open("rules.json", "r") as file:
        return json.load(file)["rules"]


def load_claims():
    with open("claims.json", "r") as file:
        return json.load(file)["claims"]


# -------------------------------------------------
# Rule Evaluation Engine
# -------------------------------------------------

def evaluate_claim(department, amount, rules):

    for rule in rules:

        if "department" in rule:

            if (
                department == rule["department"]
                and amount < rule["max_amount"]
            ):
                return (
                    rule["decision"],
                    rule["reason"],
                    rule["id"],
                    rule["name"]
                )

        else:

            if amount > rule["max_amount"]:

                return (
                    rule["decision"],
                    rule["reason"],
                    rule["id"],
                    rule["name"]
                )

    return (
        "REVIEW",
        "This expense does not match an automatic approval rule.",
        "NONE",
        "Manual Review"
    )


# -------------------------------------------------
# Session Audit Log
# -------------------------------------------------

if "audit_log" not in st.session_state:
    st.session_state.audit_log = []


# -------------------------------------------------
# Header
# -------------------------------------------------

st.title("✅ Policy-Driven Approval Agent")

st.caption(
    "Configurable business rules • Explainable decisions • Audit trail"
)

st.divider()


# -------------------------------------------------
# Dashboard Metrics
# -------------------------------------------------

claims = load_claims()
rules = load_rules()

batch_results = []

for claim in claims:

    decision, reason, rule_id, rule_name = evaluate_claim(
        claim["department"],
        claim["amount"],
        rules
    )

    batch_results.append(
        {
            "Employee": claim["employee"],
            "Department": claim["department"],
            "Amount ($)": claim["amount"],
            "Decision": decision,
            "Rule ID": rule_id,
            "Rule Name": rule_name,
            "Reason": reason
        }
    )

batch_df = pd.DataFrame(batch_results)

approved = len(batch_df[batch_df["Decision"] == "APPROVED"])
escalated = len(batch_df[batch_df["Decision"] == "ESCALATED"])
review = len(batch_df[batch_df["Decision"] == "REVIEW"])


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Claims", len(batch_df))

with col2:
    st.metric("Approved", approved)

with col3:
    st.metric("Escalated", escalated)

with col4:
    st.metric("Review Required", review)


st.divider()


# -------------------------------------------------
# Single Claim Processing
# -------------------------------------------------

st.header("Submit Expense Claim")

col1, col2 = st.columns(2)

with col1:

    employee = st.text_input(
        "Employee Name",
        placeholder="Enter employee name"
    )

    department = st.selectbox(
        "Department",
        [
            "Sales",
            "Engineering",
            "HR",
            "Finance"
        ]
    )

with col2:

    amount = st.number_input(
        "Expense Amount ($)",
        min_value=0.0,
        step=100.0
    )

    st.write("")


if st.button(
    "Process Claim",
    type="primary",
    use_container_width=True
):

    decision, reason, rule_id, rule_name = evaluate_claim(
        department,
        amount,
        rules
    )

    st.session_state.audit_log.append(
        {
            "Employee": employee,
            "Department": department,
            "Amount ($)": amount,
            "Decision": decision,
            "Rule ID": rule_id,
            "Rule Name": rule_name,
            "Reason": reason
        }
    )

    st.subheader("Decision")

    if decision == "APPROVED":
        st.success("✅ APPROVED")

    elif decision == "ESCALATED":
        st.warning("⚠️ ESCALATED")

    else:
        st.info("🔍 REVIEW REQUIRED")

    result_col1, result_col2, result_col3 = st.columns(3)

    with result_col1:
        st.write("**Employee**")
        st.write(employee)

    with result_col2:
        st.write("**Department**")
        st.write(department)

    with result_col3:
        st.write("**Amount**")
        st.write(f"${amount:,.2f}")

    st.write("### Decision Reason")
    st.info(reason)

    st.write(
        f"**Applied Rule:** {rule_id} — {rule_name}"
    )


st.divider()


# -------------------------------------------------
# Batch Evaluation
# -------------------------------------------------

st.header("Batch Expense Evaluation")

st.dataframe(
    batch_df,
    use_container_width=True,
    hide_index=True
)


st.divider()


# -------------------------------------------------
# Audit Trail
# -------------------------------------------------

st.header("Audit Trail")

if st.session_state.audit_log:

    audit_df = pd.DataFrame(
        st.session_state.audit_log
    )

    st.dataframe(
        audit_df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "No claims processed yet. "
        "Submit a claim above to create an audit record."
    )


st.divider()


# -------------------------------------------------
# Business Rules
# -------------------------------------------------

st.header("Configured Business Rules")

for rule in rules:

    with st.expander(
        f"{rule['id']} — {rule['name']}"
    ):

        st.write(
            rule["reason"]
        )

        st.write(
            f"**Decision:** {rule['decision']}"
        )

        if "department" in rule:
            st.write(
                f"**Department:** {rule['department']}"
            )

        st.write(
            f"**Threshold:** ${rule['max_amount']:,.2f}"
        )