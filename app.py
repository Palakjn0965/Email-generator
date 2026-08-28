import gradio as gr
from chain import generate_cold_emails

def generate(company_name, what_they_do, what_you_offer, sender_name):
    if not all([company_name, what_they_do, what_you_offer, sender_name]):
        return "Please fill in all fields.", "", ""

    emails = generate_cold_emails(company_name, what_they_do, what_you_offer, sender_name)

    # Pad to 3 if fewer returned
    while len(emails) < 3:
        emails.append(emails[-1])

    return emails[0], emails[1], emails[2]

with gr.Blocks(title="ColdCraft — AI Email Generator") as app:
    gr.Markdown("# ColdCraft — AI Cold Email Generator")
    gr.Markdown("Fill in the details and generate 3 cold email variations instantly.")

    with gr.Row():
        with gr.Column(scale=1):
            company_name   = gr.Textbox(label="Target Company Name")
            what_they_do   = gr.Textbox(label="What They Do", lines=3)
            what_you_offer = gr.Textbox(label="What You're Offering", lines=3)
            sender_name    = gr.Textbox(label="Your Name")
            btn            = gr.Button("Generate Emails", variant="primary")

        with gr.Column(scale=2):
            email1 = gr.Textbox(label="Version 1 — Direct", lines=12)
            email2 = gr.Textbox(label="Version 2 — Story-Driven", lines=12)
            email3 = gr.Textbox(label="Version 3 — Value-Led", lines=12)

    btn.click(
        fn=generate,
        inputs=[company_name, what_they_do, what_you_offer, sender_name],
        outputs=[email1, email2, email3]
    )

app.launch()