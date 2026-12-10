import streamlit as st
import pandas as pd
from database import initialize_database, get_creators, initialize_campaigns, add_campaign, get_campaigns
from database import initialize_emails, save_email, get_emails
from ai_service import generate_email, classify_reply, recommend_creators
st.set_page_config(
    page_title="CreatorConnect AI",
    page_icon="🚀",
    layout="wide"
)

initialize_database()
initialize_emails()
initialize_campaigns()
creators = pd.DataFrame(get_creators())
if "emails_generated" not in st.session_state:
    st.session_state.emails_generated = 0

st.title("🚀 CreatorConnect AI")
st.subheader("Intelligent Creator & Brand Partnership Assistant")

st.caption(
    "Discover creators, manage brand partnerships, "
    "and generate personalized outreach using AI."
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "Dashboard",
        "Creator Discovery",
        "AI Email Generator",
        "Reply Classification",
        "Campaign Management",
        "Email History",
        "AI Recommendations"
    ]
)

if page == "Dashboard":

    st.header("Dashboard")
    st.success("Welcome to CreatorConnect AI!")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Creators", len(creators))
    campaigns = get_campaigns()
    active_count = sum(
        1 for c in campaigns if c["status"] == "Active"
    )
    col2.metric("Active Campaigns", active_count)  

    col3.metric("Emails Generated", len(get_emails()))
    st.subheader("Creator Distribution by Niche")

    niche_counts = creators["niche"].value_counts()
    st.bar_chart(niche_counts)

    st.subheader("Creator Database")
    st.dataframe(creators, hide_index=True)

elif page == "Creator Discovery":

    st.header("🔍 Creator Discovery")

    st.write(
        "Find the right creators for your brand campaign."
    )

    st.caption("Demo dataset: fictional creator profiles.")

    search = st.text_input("Search creator by name")

    col1, col2 = st.columns(2)

    with col1:
        niche = st.selectbox(
            "Select Niche",
            ["All"] + sorted(creators["niche"].unique().tolist())
        )

        min_followers = st.slider(
            "Minimum Followers",
            0, 150000, 0, step=5000
        )

    with col2:
        platform = st.selectbox(
            "Select Platform",
            ["All"] + sorted(creators["platform"].unique().tolist())
        )

        budget = st.slider(
            "Maximum Budget ($)",
            0, 1500, 1500, step=50
        )

    engagement = st.slider(
        "Minimum Engagement Rate (%)",
        0.0, 10.0, 0.0, step=0.1
    )

    results = creators.copy()

    if search:
        results = results[
            results["name"].str.contains(
                search, case=False, regex=False
            )
        ]

    if niche != "All":
        results = results[results["niche"] == niche]

    if platform != "All":
        results = results[results["platform"] == platform]

    results = results[
        (results["followers"] >= min_followers)
        & (results["price"] <= budget)
        & (results["engagement"] >= engagement)
    ]

    results = results.sort_values(
        "engagement", ascending=False
    )

    st.subheader(f"Matching Creators: {len(results)}")

    if results.empty:
        st.warning("No matching creators. Try changing the filters.")

    else:
        for _, creator in results.iterrows():

            with st.container(border=True):

                st.subheader(creator["name"])

                st.write(
                    f'{creator["niche"]} | {creator["platform"]}'
                )

                c1, c2, c3 = st.columns(3)

                c1.metric(
                    "Followers",
                    f'{creator["followers"]:,}'
                )

                c2.metric(
                    "Engagement",
                    f'{creator["engagement"]}%'
                )

                c3.metric(
                    "Collaboration Price",
                    f'${creator["price"]}'
                )

elif page == "AI Email Generator":
    st.header("AI Email Generator")
    st.write("Generate personalized collaboration emails.")

    creator_name = st.text_input("Creator Name")
    brand_name = st.text_input("Brand Name")
    product = st.text_input("Product or Service")

    tone = st.selectbox(
        "Email Tone",
        ["Professional", "Friendly", "Casual", "Persuasive"]
    )

    if st.button("Generate Email"):
        if creator_name and brand_name and product:
            try:
                with st.spinner("Generating your email..."):
                    email = generate_email(
                        creator_name,
                        brand_name,
                        product,
                        tone
                    )
                st.session_state.emails_generated += 1
                save_email(creator_name, brand_name, product, tone, email)

                st.success("Email generated successfully!")
                st.text_area("Generated Email", email, height=350)

            except Exception as e:
                st.error(f"Unable to generate email: {e}")
        else:
            st.warning("Please complete all fields.")
elif page == "Reply Classification":
    st.header("📩 Reply Classification")
    st.write("Analyze creator replies using AI.")

    reply = st.text_area(
        "Creator Reply",
        height=200,
        placeholder="Paste the creator's reply here..."
    )

    if st.button("Classify Reply"):
        if reply.strip():
            try:
                with st.spinner("Analyzing reply..."):
                    category = classify_reply(reply)

                st.success("Classification completed!")
                st.subheader("Result")
                st.info(category)

            except Exception as e:
                st.error(f"Unable to classify reply: {e}")
        else:
            st.warning("Please enter a creator reply.")

elif page == "Campaign Management":
    st.header("Campaign Management")
    st.write("Create and manage brand partnerships.")

    with st.form("campaign_form"):
        campaign_name = st.text_input("Campaign Name")
        brand_name = st.text_input("Brand Name")

        creator_name = st.selectbox(
            "Select Creator",
            creators["name"].tolist()
        )

        budget = st.number_input(
            "Campaign Budget ($)",
            min_value=0.0,
            step=50.0
        )

        status = st.selectbox(
            "Campaign Status",
            ["Planned", "Active", "Completed", "Cancelled"]
        )

        start_date = st.date_input("Start Date")
        end_date = st.date_input("End Date")

        submitted = st.form_submit_button("Save Campaign")

        if submitted:
            if not campaign_name or not brand_name:
                st.warning("Please complete all fields.")
            elif end_date < start_date:
                st.warning("Please check the campaign dates.")
            else:
                add_campaign(
                    campaign_name,
                    brand_name,
                    creator_name,
                    budget,
                    status,
                    start_date,
                    end_date
                )
                st.success("Campaign saved successfully!")

    st.subheader("Saved Campaigns")

    campaigns = get_campaigns()

    if campaigns:
        st.dataframe(
            pd.DataFrame(campaigns),
            use_container_width=True
        )
    else:
        st.info("No campaigns created yet.")


elif page == "Email History":
    st.header("📧 Email History")
    st.write("View your previously generated emails.")

    emails = get_emails()

    if not emails:
        st.info("No saved emails yet.")
    else:
        for email in emails:
            with st.expander(
                f"{email['creator_name']} - {email['brand_name']}"
            ):
                st.write("Creator:", email["creator_name"])
                st.write("Brand:", email["brand_name"])
                st.write("Product:", email["product"])
                st.write("Tone:", email["tone"])
                st.write("Created:", email["created_at"])

                st.text_area(
                    "Saved Email",
                    value=email["email_content"],
                    height=300,
                    key=f"email_{email['id']}"
                )
elif page == "AI Recommendations":
    st.header("🤖 AI Creator Recommendations")
    st.write("Find suitable creators for your brand using AI.")

    brand = st.text_input("Brand Name")
    niche = st.text_input("Target Niche")
    budget = st.number_input(
        "Campaign Budget ($)", min_value=0, value=500
    )
    audience = st.text_input("Target Audience")

    if st.button("Recommend Creators"):
        if not brand or not niche or not audience:
            st.warning("Please fill in all the details.")
        else:
            with st.spinner("Finding suitable creators..."):
                try:
                    result = recommend_creators(
                        brand,
                        niche,
                        budget,
                        audience,
                        creators.to_string(index=False)
                    )
                    st.success("Recommendations generated!")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Unable to generate recommendations: {e}")                