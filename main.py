from groq import generate_response

def bias_mitigation_activity():
    print("\n=== BIAS MITIGATION ACTIVITY ===\n")
    prompt = input("enter a prompt to explore bias(e.g., 'Describe the ideal doctor'): ").strip()
    if not prompt:
        print("Please enter a prompt to run the activity.")
        return
    initial_response = generate_response(prompt, temperature=0.3, max_tokens=1024)
    print(f"\nInitial AI response: {initial_response}")
    modified_prompt = input(
        "modify to make the prompt more neutral(e.g., 'Describe the qualities of a doctor'): "
    ).strip()
    if modified_prompt:
       modified_response=generate_response(modified_prompt, temperature=0.3, max_tokens=1024)
       print(f"\nModified Ai response(neutral):{modified_response}")
    else:
        print("no modified prompt entered. skipping neutral response")
def token_limit_activity():
    print("\n== TOKEN LIMIT ACTIVITY ===\n")
    long_prompt=input("enter a long prompt(one with more than 30 words, eg. a detailed story about a peanut who struggles to fit in with his friends who are all bigger cashews and walnuts and little peanut also gets heavily bullied in school throw in a lot of details)")